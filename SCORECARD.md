# Scorecard: German and French day-ahead prices, base and peak

Forecasts of the German (DE-LU) and French day-ahead base and peak prices and of the DE−FR spread, issued every morning before the 12:00 CET auction and scored the next day against the prices that cleared. Base is all hours of the day; peak is Monday to Friday, 08:00 to 20:00 CET.

Last scoring run: 2026-11-29 21:24 UTC.

## Forecast for Monday 30 November 2026

Issued 29 Nov at 10:27 CET, before the auction closed. €/MWh: the P50, with the P10 to P90 band in brackets.

| | Base | Peak |
| --- | --- | --- |
| DE | 266 (229 to 345) | 294 (247 to 423) |
| FR | 256 (213 to 331) | 278 (210 to 388) |
| DE−FR | +1 (−12 to +22) | +1 (−7 to +27) |

## Record since Wednesday 25 November 2026: 5 days counted

| | Days | Error, €/MWh | Error of yesterday's price | In band |
| --- | --- | --- | --- | --- |
| DE base | 5 | 17.5 | 45.9 | 4 of 5 |
| DE peak | 3 | 20.4 | 44.3 | 3 of 3 |
| FR base | 5 | 20.7 | 36.4 | 4 of 5 |
| FR peak | 3 | 29.2 | 43.9 | 3 of 3 |
| DE−FR base | 5 | 5.9 | 10.6 | 5 of 5 |
| DE−FR peak | 3 | 11.6 | 16.0 | 2 of 3 |

Error is the average absolute difference between the P50 and the price that cleared. The benchmark is the same error for a forecast that repeats the product's last delivered price: yesterday's for base, the previous weekday's for peak. In band counts the days on which the outcome fell inside the P10 to P90 band, which should be about four in five.

A forecast counts only if it was issued before the results were published; 5 of the 5 were issued before the auction closed. Not counted, because issued late: Wed 25 Nov.

## Day by day: forecast → price that cleared, €/MWh

| Day | DE base | DE peak | FR base | FR peak | DE−FR base | DE−FR peak |
| --- | --- | --- | --- | --- | --- | --- |
| Mon 30 Nov | 266 → 252 | 294 → 293 | 256 → 241 | 278 → 272 | +1 → +11 | +1 → +20 |
| Sun 29 Nov | 198 → 190 | – | 200 → 204 | – | −6 → −14 | – |
| Sat 28 Nov | 230 → 192 * | – | 236 → 201 * | – | −3 → −9 | – |
| Fri 27 Nov | 302 → 302 | 341 → 348 | 286 → 299 | 323 → 346 | +7 → +3 | +11 → +2 |
| Thu 26 Nov | 264 → 292 | 290 → 343 | 252 → 289 | 276 → 337 | −0 → +2 | +0 → +7 * |

\* The price cleared outside the P10 to P90 band.

## Backtest of the model

The live record above is the test that counts. This is what to expect from it: a walk-forward backtest from Sat 1 Nov 2025 to Fri 27 Nov 2026, refitted every month, in which every forecast comes from a model that had seen nothing from its own month.

| | Days | Average price | Error, €/MWh | Error of yesterday's price | In band |
| --- | --- | --- | --- | --- | --- |
| DE base | 392 | 120 | 13.2 | 26.5 | 80% |
| DE peak | 280 | 122 | 18.7 | 32.8 | 79% |
| FR base | 392 | 94 | 15.3 | 22.3 | 78% |
| FR peak | 280 | 94 | 20.0 | 26.9 | 75% |
| DE−FR base | 392 | +26 | 12.1 | 18.3 | 79% |
| DE−FR peak | 280 | +29 | 16.0 | 26.5 | 77% |

## Where things are

How the forecast is made: `README.md`. Each forecast as issued, hour by hour: `forecasts/`. Each day's score: `scorecard/`. Forecasts issued before Wed 25 Nov 2026 came from the first, grid-only version of this project; they remain in the same folders and are not part of this record.
