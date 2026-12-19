# Scorecard: German and French day-ahead prices, base and peak

Forecasts of the German (DE-LU) and French day-ahead base and peak prices and of the DE−FR spread, issued every morning before the 12:00 CET auction and scored the next day against the prices that cleared. Base is all hours of the day; peak is Monday to Friday, 08:00 to 20:00 CET.

Last scoring run: 2026-12-19 20:27 UTC.

## Forecast for Sunday 20 December 2026

Issued 19 Dec at 09:55 CET, before the auction closed. €/MWh: the P50, with the P10 to P90 band in brackets.

| | Base | Peak |
| --- | --- | --- |
| DE | 159 (142 to 193) | – |
| FR | 61 (42 to 121) | – |
| DE−FR | +93 (+36 to +141) | – |

There is no peak product on a Sunday.

## Record since Wednesday 25 November 2026: 25 days counted

| | Days | Error, €/MWh | Error of yesterday's price | In band |
| --- | --- | --- | --- | --- |
| DE base | 25 | 34.3 | 57.7 | 16 of 25 |
| DE peak | 17 | 56.3 | 87.1 | 13 of 17 |
| FR base | 25 | 25.7 | 39.8 | 19 of 25 |
| FR peak | 17 | 36.4 | 44.9 | 16 of 17 |
| DE−FR base | 25 | 19.8 | 28.1 | 22 of 25 |
| DE−FR peak | 17 | 35.4 | 52.5 | 13 of 17 |

Error is the average absolute difference between the P50 and the price that cleared. The benchmark is the same error for a forecast that repeats the product's last delivered price: yesterday's for base, the previous weekday's for peak. In band counts the days on which the outcome fell inside the P10 to P90 band, which should be about four in five.

A forecast counts only if it was issued before the results were published; 25 of the 25 were issued before the auction closed. Not counted, because issued late: Wed 25 Nov.

## Day by day: forecast → price that cleared, €/MWh

| Day | DE base | DE peak | FR base | FR peak | DE−FR base | DE−FR peak |
| --- | --- | --- | --- | --- | --- | --- |
| Sun 20 Dec | 159 → 182 | – | 61 → 93 | – | +93 → +89 | – |
| Sat 19 Dec | 121 → 132 | – | 117 → 58 * | – | +15 → +74 * | – |
| Fri 18 Dec | 171 → 162 | 184 → 175 | 168 → 164 | 185 → 178 | +12 → −2 | +5 → −3 |
| Thu 17 Dec | 178 → 173 | 205 → 199 | 168 → 176 | 188 → 201 | +20 → −3 | +28 → −2 |
| Wed 16 Dec | 157 → 151 | 170 → 168 | 152 → 158 | 161 → 172 | −3 → −8 | −3 → −5 |
| Tue 15 Dec | 182 → 164 * | 197 → 182 | 185 → 170 | 200 → 185 | −9 → −6 | −10 → −3 |
| Mon 14 Dec | 247 → 200 * | 283 → 227 | 227 → 191 | 262 → 209 | +29 → +10 | +40 → +18 |
| Sun 13 Dec | 160 → 146 * | – | 156 → 157 | – | −4 → −10 | – |
| Sat 12 Dec | 196 → 188 | – | 180 → 190 | – | −0 → −2 | – |
| Fri 11 Dec | 177 → 177 | 195 → 191 | 193 → 182 | 216 → 195 | −18 → −6 * | −17 → −5 * |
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

The live record above is the test that counts. This is what to expect from it: a walk-forward backtest from Mon 1 Dec 2025 to Thu 17 Dec 2026, refitted every month, in which every forecast comes from a model that had seen nothing from its own month.

| | Days | Average price | Error, €/MWh | Error of yesterday's price | In band |
| --- | --- | --- | --- | --- | --- |
| DE base | 382 | 128 | 14.7 | 28.9 | 78% |
| DE peak | 274 | 132 | 20.8 | 36.4 | 78% |
| FR base | 382 | 104 | 16.3 | 24.0 | 80% |
| FR peak | 274 | 105 | 21.4 | 28.6 | 76% |
| DE−FR base | 382 | +24 | 12.1 | 18.5 | 79% |
| DE−FR peak | 274 | +27 | 16.2 | 27.5 | 78% |

## Where things are

How the forecast is made: `README.md`. Each forecast as issued, hour by hour: `forecasts/`. Each day's score: `scorecard/`. Forecasts issued before Wed 25 Nov 2026 came from the first, grid-only version of this project; they remain in the same folders and are not part of this record.
