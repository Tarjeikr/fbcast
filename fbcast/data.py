"""Data access: JAO Core publication tool (public, no key) and day-ahead prices (SMARD), from the energy-charts.info API
or, when that API fails or is behind, from SMARD's own chart data.

Everything is cached as one JSON file per dataset and day under DATA_DIR so re-runs are cheap and the
information set of a forecast can be reconstructed later. The long history used by the fundamentals model is
cached per dataset and two-day window (JAO serves at most two days per request) and per zone and year for prices.
"""
import json, os, time
import pandas as pd, requests

JAO = "https://publicationtool.jao.eu/core/api/data/"
PRICES = "https://api.energy-charts.info/price"
SMARD = "https://www.smard.de/app/chart_data"     # the Bundesnetzagentur's own platform, where the API above has these prices from
SMARD_SERIES = {"DE-LU": 4169, "FR": 254}          # SMARD's numbers for the day-ahead price of Germany/Luxembourg and of France
DATA_DIR = os.environ.get("FBCAST_DATA", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"))
FC_KEEP = ["dateTimeUtc", "tso", "cneName", "contName", "direction", "elementType", "presolved", "ram", "minRamFactor", "fmax", "frm",
           "fref", "fcore", "fall", "fuaf", "amr", "ptdf_DE", "ptdf_FR", "ptdf_NL", "ptdf_BE", "ptdf_AT"]
_S = requests.Session()


def _get(ds, f, t, extra=None, take=4000, retries=5, single=False, timeout=180):
    rows, skip, last_mod = [], 0, None
    while True:
        p = {"FromUtc": f.strftime("%Y-%m-%dT%H:%M:%S.000Z"), "ToUtc": t.strftime("%Y-%m-%dT%H:%M:%S.000Z"), "Skip": skip, "Take": take}
        if extra:
            p.update(extra)
        for a in range(retries):
            try:
                r = _S.get(JAO + ds, params=p, timeout=timeout)
                r.raise_for_status()
                j = r.json()
                break
            except Exception:
                if a == retries - 1:
                    raise
                time.sleep(10 * (a + 1))
        data = j.get("data", [])
        last_mod = j.get("lastModifiedOn") or last_mod
        rows.extend(data)
        total = j.get("totalRowsWithFilter")
        if single or total is None or skip + take >= total or len(data) < take:
            break
        skip += take
    return rows, last_mod


def day_bounds(day):
    """UTC bounds of a CET calendar day: 23 hours apart on the day summer time starts, 25 on the day it ends."""
    d0 = pd.Timestamp(day, tz="Europe/Berlin")
    d1 = (pd.Timestamp(day) + pd.Timedelta(days=1)).tz_localize("Europe/Berlin")
    return d0.tz_convert("UTC"), d1.tz_convert("UTC")


def fetch_day(ds, day, force=False):
    """Fetch one dataset for one CET day; returns (rows, lastModifiedOn). Cached unless force."""
    os.makedirs(DATA_DIR, exist_ok=True)
    fn = os.path.join(DATA_DIR, f"{ds}_{day}.json")
    if os.path.exists(fn) and not force:
        j = json.load(open(fn))
        return j["rows"], j.get("lastModifiedOn")
    f, t = day_bounds(day)
    extra = {"Filter": json.dumps({"Presolved": True})} if ds == "finalComputation" else None
    rows, last_mod = _get(ds, f, t, extra)
    if ds == "finalComputation":
        rows = [{k: r.get(k) for k in FC_KEEP} for r in rows]
    if rows:  # never cache an empty answer: the data may simply not be published yet
        json.dump({"rows": rows, "lastModifiedOn": last_mod}, open(fn, "w"))
    return rows, last_mod


def load_days(ds, days, workers=4):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=workers) as ex:
        fetched = list(ex.map(lambda d: fetch_day(ds, d)[0], days))
    frames = [pd.DataFrame(rows) for rows in fetched if rows]
    if not frames:
        return pd.DataFrame()
    df = pd.concat(frames, ignore_index=True)
    df["t"] = pd.to_datetime(df.dateTimeUtc, utc=True)
    return df


FR_FROM_JAO = set()   # CET days whose French price was rebuilt from JAO's price spread by this process; the scorer records it


def fill_fr_from_jao(df, max_days=40):
    """Where the price feed has the DE-LU price but not the French one, rebuild the French price from JAO's published price
    spread: `border_FR_DE` in the priceSpread dataset is the DE price minus the FR price, to the cent (checked on every
    quarter-hour of 18 to 20 Nov 2026). The French series went missing from the feed for delivery day 21 Nov 2026 while the
    German one was there. Only the `max_days` most recent days with a gap are filled; older gaps stay gaps."""
    if df is None or df.empty or "FR" not in df or "DE" not in df:
        return df
    miss = df[df.DE.notna() & df.FR.isna()]
    if miss.empty:
        return df
    days = sorted(set(miss.t.dt.tz_convert("Europe/Berlin").dt.strftime("%Y-%m-%d")))[-max_days:]
    rows = []
    for day in days:
        try:
            rows += fetch_day("priceSpread", day)[0]
        except Exception as e:
            print(f"JAO price spread for {day} not available ({type(e).__name__}); the French price for that day stays missing", flush=True)
    rows = [r for r in rows if r.get("border_FR_DE") is not None]
    if not rows:
        return df
    J = pd.DataFrame(rows)
    J = pd.DataFrame({"t": pd.to_datetime(J.dateTimeUtc, utc=True), "de_minus_fr": pd.to_numeric(J.border_FR_DE, errors="coerce")}).drop_duplicates("t")
    df = df.merge(J, on="t", how="left")
    fill = df.FR.isna() & df.DE.notna() & df.de_minus_fr.notna()
    if fill.any():
        df.loc[fill, "FR"] = (df.DE - df.de_minus_fr)[fill].round(2)
        filled = sorted(set(df.t[fill].dt.tz_convert("Europe/Berlin").dt.strftime("%Y-%m-%d")))
        FR_FROM_JAO.update(filled)
        print(f"French prices for {', '.join(filled)} taken from JAO's price spread ({int(fill.sum())} values): the price feed did not have them", flush=True)
    return df.drop(columns="de_minus_fr")


# ---------------------------------------------------------------------------------------------------------------------
# Day-ahead prices: the energy-charts API, and SMARD itself when that API fails or is behind
# ---------------------------------------------------------------------------------------------------------------------
class FeedDown(Exception):
    """The energy-charts API did not deliver: an error status, no answer, or an answer that is not the expected JSON."""


_FEED_DOWN_UNTIL = 0.0   # epoch seconds. Once the API has failed it is not asked again for half an hour: an outage costs a run seconds, not minutes


def _feed(bzn, start, end):
    """One zone from the energy-charts API, as {"unix_seconds": [...], "price": [...]} in native resolution.
    The API rate-limits shared addresses (HTTP 429): Retry-After is honoured, up to a minute at a time. A request is tried three
    times in all; then FeedDown is raised and SMARD takes over. HTTP 404 means the API has nothing for the zone in this range."""
    global _FEED_DOWN_UNTIL
    if time.time() < _FEED_DOWN_UNTIL:
        raise FeedDown("it failed earlier in this run")
    why = "no answer"
    for a in range(3):
        wait = 5 * 3 ** a
        try:
            r = _S.get(PRICES, params={"bzn": bzn, "start": start, "end": end}, timeout=(20, 60))
            if r.status_code == 200:
                j = r.json()
                return {"unix_seconds": list(j["unix_seconds"]), "price": list(j["price"])}
            why = f"HTTP {r.status_code}"
            if r.status_code == 429:
                try:
                    wait = min(60, int(r.headers.get("Retry-After") or 0) or 20 * (a + 1))
                except ValueError:
                    wait = 20 * (a + 1)
        except Exception as e:
            why = type(e).__name__
        if why == "HTTP 404":
            raise FeedDown(why)
        if a < 2:
            time.sleep(wait)
    _FEED_DOWN_UNTIL = time.time() + 1800
    raise FeedDown(why)


def _smard_json(path):
    """One file of SMARD's chart data, tried four times."""
    for a in range(4):
        try:
            r = _S.get(f"{SMARD}/{path}", timeout=(20, 90), headers={"User-Agent": "fbcast (github.com/Tarjeikr/fbcast)"})
            r.raise_for_status()
            return r.json()
        except Exception:
            if a == 3:
                raise
            time.sleep(3 * 3 ** a)


def _smard(bzn, start, end):
    """One zone from SMARD for the CET days start to end (both included), in the same shape as _feed.
    SMARD keeps each series in weekly files of 15-minute values; before October 2025, when the auction moved to 15-minute
    products, they hold the hourly price four times over, so an hourly average comes out the same from either source.
    Checked on 26 Dec 2026: rescored with prices from SMARD alone, the 30 scorecards of the record (25 Nov to 24 Dec 2026),
    whose prices had come from the API, came out the same in every value, and `python -m fbcast.score --verify` passed on
    all 49 scorecards."""
    n = SMARD_SERIES[bzn]
    lo, hi = int(day_bounds(start)[0].timestamp()) * 1000, int(day_bounds(end)[1].timestamp()) * 1000
    weeks = sorted(_smard_json(f"{n}/DE/index_quarterhour.json")["timestamps"])   # start of each weekly file, epoch milliseconds
    secs, price = [], []
    for i, w in enumerate(weeks):
        nxt = weeks[i + 1] if i + 1 < len(weeks) else w + 8 * 86400000
        if w >= hi or nxt <= lo:
            continue
        for ms, v in _smard_json(f"{n}/DE/{n}_DE_quarterhour_{w}.json")["series"]:
            if v is not None and lo <= ms < hi:
                secs.append(int(ms) // 1000); price.append(float(v))
        time.sleep(0.1)
    if not secs:
        raise RuntimeError(f"SMARD has no prices for {bzn} {start}..{end}")
    return {"unix_seconds": secs, "price": price}


def _last_day(j):
    """The CET day of the last price in a download, or "" if it holds none."""
    secs = [s for s, p in zip(j["unix_seconds"], j["price"]) if p is not None]
    return pd.Timestamp(max(secs), unit="s", tz="UTC").tz_convert("Europe/Berlin").strftime("%Y-%m-%d") if secs else ""


def _auctioned():
    """The last CET day whose prices should be published by now: tomorrow from 14:30 CET (the auction clears at about 13:00), today before."""
    now = pd.Timestamp.now(tz="Europe/Berlin")
    return (now + pd.Timedelta(days=1 if (now.hour, now.minute) >= (14, 30) else 0)).strftime("%Y-%m-%d")


def _zone(bzn, start, end):
    """Day-ahead prices of one zone for the dates start to end, as {"unix_seconds": [...], "price": [...]}: from the
    energy-charts API, or from SMARD when the API does not deliver or its series stops short of the last day that should be
    there. Of two series the one that reaches further is taken. The last day that should be there is the day before `end`,
    or the latest day already auctioned if that is earlier.
    Until 26 Dec 2026 nothing stood behind the API. From 24 Dec 2026 it answered every request with HTTP 503 for days: the
    forecasts for 25, 26 and 27 Dec went out from the grid model alone, nothing could be scored and every retrain failed."""
    need = min((pd.Timestamp(end) - pd.Timedelta(days=1)).strftime("%Y-%m-%d"), _auctioned())
    feed = None
    try:
        feed = _feed(bzn, start, end)
        if _last_day(feed) >= need:
            return feed
        why = "the energy-charts series " + (f"stops on {_last_day(feed)}" if _last_day(feed) else "is empty")
    except FeedDown as e:
        why = f"the energy-charts API did not deliver ({e})"
    try:
        smard = _smard(bzn, start, end)
    except Exception as e:
        if feed is not None and _last_day(feed):
            return feed   # shorter than it should be, and still the best there is
        raise RuntimeError(f"no day-ahead prices for {bzn} {start}..{end}: {why}, and SMARD failed ({type(e).__name__}: {str(e)[:80]})") from e
    if feed is not None and _last_day(feed) >= _last_day(smard):
        return feed
    print(f"day-ahead prices for {bzn}, {start} to {end}, taken from SMARD: {why}", flush=True)
    return smard


def fetch_prices(start, end, zones=("DE-LU", "FR")):
    """Day-ahead prices, native resolution, as a DataFrame with columns t, DE, FR: each zone from the energy-charts API, or
    from SMARD when the API fails or is behind (see _zone). Without a German price the call fails. A French price that
    neither source has comes back empty, and French gaps are filled from the German price and JAO's price spread."""
    out = None
    for bzn in zones:
        col = "DE" if bzn == "DE-LU" else bzn
        try:
            j = _zone(bzn, start, end)
            d = pd.DataFrame({"t": pd.to_datetime(j["unix_seconds"], unit="s", utc=True), col: j["price"]})
        except Exception as e:
            if col == "DE":
                raise
            print(f"no {bzn} prices from the API or SMARD ({type(e).__name__}: {str(e)[:120]}); trying JAO's price spread", flush=True)
            d = pd.DataFrame({"t": pd.Series([], dtype="datetime64[ns, UTC]"), col: pd.Series([], dtype=float)})
        out = d if out is None else out.merge(d, on="t", how="outer")
        time.sleep(5)
    return fill_fr_from_jao(out).sort_values("t").dropna().reset_index(drop=True)


def results_published(day):
    """True if the day-ahead results (shadow prices) for CET day `day` are on JAO, with their publication time."""
    f, t = day_bounds(day)
    rows, last_mod = _get("shadowPrices", f, t, take=1, single=True, retries=2, timeout=60)
    return len(rows) > 0, last_mod


def domain_published(day):
    f, t = day_bounds(day)
    rows, last_mod = _get("finalComputation", f, f + pd.Timedelta(minutes=60), {"Filter": json.dumps({"Presolved": True})}, take=1, single=True, retries=2, timeout=60)
    return len(rows) > 0, last_mod


def day_complete(day, force=True):
    """True when JAO has published the final domain and max net positions for every hour of the CET day.
    Publication arrives over several minutes; a forecast issued on a partial day has NaN hours, so wait for the full set."""
    f, t = day_bounds(day)
    hours_expected = int((t - f) / pd.Timedelta(hours=1))
    fc_rows, _ = fetch_day("finalComputation", day, force=force)
    mx_rows, _ = fetch_day("maxNetPos", day, force=force)
    if not fc_rows or not mx_rows:
        return False
    fc_hours = {r["dateTimeUtc"][:13] for r in fc_rows}
    mx_hours = {r["dateTimeUtc"][:13] for r in mx_rows}
    return len(fc_hours) >= hours_expected and len(mx_hours) >= hours_expected


# ---------------------------------------------------------------------------------------------------------------------
# Long history for the fundamentals model
# ---------------------------------------------------------------------------------------------------------------------
EPOCH = pd.Timestamp("2022-06-08", tz="UTC")   # Core flow-based market coupling went live for delivery day 9 June 2022


def fetch_window(ds, k, keep=None):
    """Rows of dataset `ds` for the k-th two-day UTC window since EPOCH. Cached once the window is more than two days old."""
    os.makedirs(DATA_DIR, exist_ok=True)
    f = EPOCH + pd.Timedelta(days=2 * k); t = f + pd.Timedelta(days=2)
    fn = os.path.join(DATA_DIR, f"w2_{ds}_{f.strftime('%Y%m%d')}.json")
    if os.path.exists(fn):
        return json.load(open(fn))
    rows, _ = _get(ds, f, t, take=100000, single=True, retries=6, timeout=120)
    if keep:
        rows = [{c: r.get(c) for c in keep} for r in rows]
    if rows and t < pd.Timestamp.now("UTC") - pd.Timedelta(days=2):
        tmp = fn + ".tmp"
        json.dump(rows, open(tmp, "w"))
        os.replace(tmp, fn)
    return rows


def load_windows(ds, start, end, keep=None, workers=6):
    """All rows of `ds` between CET days start and end (inclusive), as a DataFrame with a UTC timestamp column t."""
    from concurrent.futures import ThreadPoolExecutor
    f, _ = day_bounds(start); _, t = day_bounds(end)
    k0 = int((f - EPOCH) / pd.Timedelta(days=2)); k1 = int((t - EPOCH) / pd.Timedelta(days=2))
    ks = list(range(max(k0, 0), k1 + 1))

    def safe(k):
        try:
            return fetch_window(ds, k, keep)
        except Exception:
            return None

    with ThreadPoolExecutor(max_workers=workers) as ex:
        parts = dict(zip(ks, ex.map(safe, ks)))
    failed = [k for k in ks if parts[k] is None]
    for k in failed:  # second pass, one at a time: JAO sometimes times out under parallel load
        time.sleep(2)
        parts[k] = safe(k)
    failed = [k for k in ks if parts[k] is None]
    if len(failed) > max(2, 0.02 * len(ks)):
        raise RuntimeError(f"JAO did not return {len(failed)} of {len(ks)} windows of {ds}")
    if failed:  # a few missing windows leave gaps that the models tolerate; they are downloaded again next time
        print(f"{ds}: {len(failed)} of {len(ks)} windows missing this run", flush=True)
    rows = [r for k in ks if parts[k] for r in parts[k]]
    if not rows:
        return pd.DataFrame()
    df = pd.DataFrame(rows)
    df["t"] = pd.to_datetime(df.dateTimeUtc, utc=True)
    return df[(df.t >= f) & (df.t < t)].drop_duplicates("t").sort_values("t").reset_index(drop=True)


def _price_request(bzn, start, end):
    """One zone and one stretch of the long history: from the energy-charts API, or from SMARD when the API fails or is behind."""
    return _zone(bzn, start, end)


def load_prices_long(start, end, zones=("DE-LU", "FR")):
    """Day-ahead prices between two dates, native resolution, columns t, DE, FR. One request per zone and calendar year,
    spaced out because the API rate-limits; closed years are cached, the current year is downloaded each time.
    A closed year is cached only if the download reaches its last days: a year cut short by an outage must not be kept."""
    os.makedirs(DATA_DIR, exist_ok=True)
    this_year = pd.Timestamp.now("UTC").year
    out = None
    for bzn in zones:
        col = "DE" if bzn == "DE-LU" else bzn
        frames = []
        for year in range(pd.Timestamp(start).year, pd.Timestamp(end).year + 1):
            fn = os.path.join(DATA_DIR, f"px_{bzn}_{year}.json")
            if year < this_year and os.path.exists(fn):
                j = json.load(open(fn))
            else:
                j = _price_request(bzn, f"{year}-01-01", f"{year}-12-31" if year < this_year else end)
                if year < this_year and _last_day(j) >= f"{year}-12-30":
                    json.dump(j, open(fn, "w"))
                time.sleep(6)
            frames.append(pd.DataFrame({"t": pd.to_datetime(j["unix_seconds"], unit="s", utc=True), col: j["price"]}))
        d = pd.concat(frames).drop_duplicates("t")
        out = d if out is None else out.merge(d, on="t", how="outer")
    lo, _ = day_bounds(start); _, hi = day_bounds(end)
    out = fill_fr_from_jao(out[(out.t >= lo) & (out.t < hi)])
    return out.sort_values("t").dropna().reset_index(drop=True)
