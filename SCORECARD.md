# Scorecard: German and French day-ahead prices, base and peak

Forecasts of the German (DE-LU) and French day-ahead base and peak prices and of the DE−FR spread, issued every morning before the 12:00 CET auction and scored the next day against the prices that cleared. Base is all hours of the day; peak is Monday to Friday, 08:00 to 20:00 CET.

Last scoring run: 2026-12-05 00:04 UTC.

## Forecast for Saturday 5 December 2026

Issued 4 Dec at 11:25 CET, before the auction closed. €/MWh: the P50, with the P10 to P90 band in brackets.

| | Base | Peak |
| --- | --- | --- |
| DE | 407 (360 to 485) | – |
| FR | 353 (321 to 399) | – |
| DE−FR | +43 (−3 to +91) | – |

There is no peak product on a Saturday.

## Record since Wednesday 25 November 2026: 10 days counted

| | Days | Error, €/MWh | Error of yesterday's price | In band |
| --- | --- | --- | --- | --- |
| DE base | 10 | 56.1 | 89.0 | 6 of 10 |
| DE peak | 7 | 90.9 | 124.9 | 5 of 7 |
| FR base | 10 | 35.3 | 49.4 | 6 of 10 |
| FR peak | 7 | 45.8 | 54.1 | 6 of 7 |
| DE−FR base | 10 | 29.7 | 46.0 | 9 of 10 |
| DE−FR peak | 7 | 68.5 | 89.1 | 4 of 7 |

Error is the average absolute difference between the P50 and the price that cleared. The benchmark is the same error for a forecast that repeats the product's last delivered price: yesterday's for base, the previous weekday's for peak. In band counts the days on which the outcome fell inside the P10 to P90 band, which should be about four in five.

A forecast counts only if it was issued before the results were published; 10 of the 10 were issued before the auction closed. Not counted, because issued late: Wed 25 Nov.

## Day by day: forecast → price that cleared, €/MWh

| Day | DE base | DE peak | FR base | FR peak | DE−FR base | DE−FR peak |
| --- | --- | --- | --- | --- | --- | --- |
| Sat 5 Dec | 407 → 272 * | – | 353 → 263 * | – | +43 → +10 | – |
| Fri 4 Dec | 465 → 491 | 602 → 647 | 368 → 397 | 427 → 478 | +18 → +94 | +25 → +169 * |
| Thu 3 Dec | 300 → 558 * | 328 → 787 * | 280 → 368 * | 308 → 439 * | +40 → +190 * | +58 → +347 * |
| Wed 2 Dec | 184 → 238 * | 196 → 260 * | 209 → 251 * | 228 → 275 | −12 → −13 | −12 → −15 |
| Tue 1 Dec | 218 → 218 | 246 → 239 | 229 → 230 | 255 → 252 | −5 → −12 | −3 → −12 |
| Mon 30 Nov | 266 → 252 | 294 → 293 | 256 → 241 | 278 → 272 | +1 → +11 | +1 → +20 |
| Sun 29 Nov | 198 → 190 | – | 200 → 204 | – | −6 → −14 | – |
| Sat 28 Nov | 230 → 192 * | – | 236 → 201 * | – | −3 → −9 | – |
| Fri 27 Nov | 302 → 302 | 341 → 348 | 286 → 299 | 323 → 346 | +7 → +3 | +11 → +2 |
| Thu 26 Nov | 264 → 292 | 290 → 343 | 252 → 289 | 276 → 337 | −0 → +2 | +0 → +7 * |

\* The price cleared outside the P10 to P90 band.

## Backtest of the model

The live record above is the test that counts. This is what to expect from it: a walk-forward backtest from Mon 1 Dec 2025 to Thu 3 Dec 2026, refitted every month, in which every forecast comes from a model that had seen nothing from its own month.

| | Days | Average price | Error, €/MWh | Error of yesterday's price | In band |
| --- | --- | --- | --- | --- | --- |
| DE base | 368 | 124 | 14.2 | 27.9 | 78% |
| DE peak | 264 | 126 | 20.4 | 35.0 | 78% |
| FR base | 368 | 100 | 16.2 | 23.6 | 80% |
| FR peak | 264 | 99 | 21.1 | 28.2 | 75% |
| DE−FR base | 368 | +24 | 12.0 | 18.3 | 79% |
| DE−FR peak | 264 | +27 | 16.0 | 26.9 | 77% |

## Where things are

How the forecast is made: `README.md`. Each forecast as issued, hour by hour: `forecasts/`. Each day's score: `scorecard/`. Forecasts issued before Wed 25 Nov 2026 came from the first, grid-only version of this project; they remain in the same folders and are not part of this record.
