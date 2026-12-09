# Scorecard: German and French day-ahead prices, base and peak

Forecasts of the German (DE-LU) and French day-ahead base and peak prices and of the DE−FR spread, issued every morning before the 12:00 CET auction and scored the next day against the prices that cleared. Base is all hours of the day; peak is Monday to Friday, 08:00 to 20:00 CET.

Last scoring run: 2026-12-09 22:45 UTC.

## Forecast for Thursday 10 December 2026

Issued 9 Dec at 09:56 CET, before the auction closed. €/MWh: the P50, with the P10 to P90 band in brackets.

| | Base | Peak |
| --- | --- | --- |
| DE | 212 (195 to 267) | 251 (230 to 332) |
| FR | 212 (169 to 252) | 239 (174 to 285) |
| DE−FR | −15 (−34 to +25) | +2 (−20 to +62) |

## Record since Wednesday 25 November 2026: 15 days counted

| | Days | Error, €/MWh | Error of yesterday's price | In band |
| --- | --- | --- | --- | --- |
| DE base | 15 | 47.7 | 77.9 | 9 of 15 |
| DE peak | 11 | 78.7 | 120.5 | 7 of 11 |
| FR base | 15 | 30.8 | 47.7 | 10 of 15 |
| FR peak | 11 | 45.2 | 60.1 | 10 of 11 |
| DE−FR base | 15 | 23.3 | 36.9 | 14 of 15 |
| DE−FR peak | 11 | 47.3 | 76.4 | 8 of 11 |

Error is the average absolute difference between the P50 and the price that cleared. The benchmark is the same error for a forecast that repeats the product's last delivered price: yesterday's for base, the previous weekday's for peak. In band counts the days on which the outcome fell inside the P10 to P90 band, which should be about four in five.

A forecast counts only if it was issued before the results were published; 15 of the 15 were issued before the auction closed. Not counted, because issued late: Wed 25 Nov.

## Day by day: forecast → price that cleared, €/MWh

| Day | DE base | DE peak | FR base | FR peak | DE−FR base | DE−FR peak |
| --- | --- | --- | --- | --- | --- | --- |
| Thu 10 Dec | 212 → 181 * | 251 → 195 * | 212 → 184 | 239 → 195 | −15 → −3 | +2 → +0 |
| Wed 9 Dec | 222 → 196 * | 246 → 208 * | 240 → 214 | 266 → 232 | −8 → −18 | −8 → −24 |
| Tue 8 Dec | 297 → 263 | 359 → 319 | 312 → 280 * | 366 → 322 | −22 → −18 | −6 → −3 |
| Mon 7 Dec | 299 → 353 | 328 → 424 | 293 → 317 | 320 → 375 | +48 → +35 | +70 → +49 |
| Sun 6 Dec | 250 → 259 | – | 246 → 246 | – | +25 → +13 | – |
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
