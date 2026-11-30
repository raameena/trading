# Rolling 2-, 3-, and 5-month technology-bot research

**Historical research only. This is not a forecast or a live trade.**

Data: adjusted prices from 2020-01-02 to 2026-11-27. Tested monthly-spaced start dates (every 21 trading sessions), plus the latest possible start.

Each independent scenario starts with **$1,100** and receives **$250** every 10 trading sessions (roughly biweekly).
Portfolio amounts are hypothetical and are **not pooled** across bots.

**Definitions:** profit = final balance minus all contributions; gain over deposits = profit / contributions; time-weighted return measures growth after approximately removing external cash-flow effects. All three measures answer different questions.

## Results by horizon

### 2M — $2,100 contributed per scenario

| Bot | Median final | Median profit | Worst profit | Historical loss frequency | Worst drawdown | 20%+ profit frequency | 40%+ profit frequency |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tech3_C | $2,170 | $70 | $-302 | 32.9% | -19.9% | 0.0% | 0.0% |
| Tech3_B | $2,169 | $69 | $-316 | 30.5% | -32.3% | 0.0% | 0.0% |
| Tech3_A | $2,160 | $60 | $-273 | 28.0% | -30.9% | 0.0% | 0.0% |
| Tech1_B | $2,160 | $60 | $-297 | 31.7% | -31.2% | 0.0% | 0.0% |
| Tech1_C | $2,160 | $60 | $-286 | 30.5% | -20.5% | 0.0% | 0.0% |
| Tech1_A | $2,150 | $50 | $-255 | 29.3% | -29.1% | 0.0% | 0.0% |
| Tech2_B | $2,147 | $47 | $-341 | 25.6% | -30.4% | 0.0% | 0.0% |
| Tech2_C | $2,145 | $45 | $-332 | 26.8% | -22.0% | 0.0% | 0.0% |
| Tech2_A | $2,141 | $41 | $-295 | 26.8% | -28.4% | 0.0% | 0.0% |
| Core_C | $2,138 | $38 | $-267 | 28.0% | -20.3% | 0.0% | 0.0% |
| Core_B | $2,138 | $38 | $-356 | 29.3% | -31.6% | 0.0% | 0.0% |
| Core_A | $2,132 | $32 | $-309 | 25.6% | -29.4% | 0.0% | 0.0% |

**Highest median dollar profit:** Tech3_C ($70 across 82 windows).

### 3M — $2,600 contributed per scenario

| Bot | Median final | Median profit | Worst profit | Historical loss frequency | Worst drawdown | 20%+ profit frequency | 40%+ profit frequency |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tech3_B | $2,721 | $121 | $-403 | 25.9% | -32.6% | 1.2% | 0.0% |
| Tech1_B | $2,720 | $120 | $-378 | 28.4% | -31.2% | 1.2% | 0.0% |
| Tech1_C | $2,716 | $116 | $-366 | 29.6% | -23.1% | 0.0% | 0.0% |
| Tech2_B | $2,699 | $99 | $-458 | 28.4% | -30.4% | 1.2% | 0.0% |
| Tech3_A | $2,698 | $98 | $-303 | 24.7% | -30.9% | 0.0% | 0.0% |
| Tech2_C | $2,696 | $96 | $-407 | 28.4% | -23.4% | 1.2% | 0.0% |
| Tech3_C | $2,695 | $95 | $-385 | 30.9% | -23.5% | 1.2% | 0.0% |
| Core_C | $2,691 | $91 | $-335 | 25.9% | -20.3% | 0.0% | 0.0% |
| Tech1_A | $2,690 | $90 | $-340 | 25.9% | -29.1% | 0.0% | 0.0% |
| Core_B | $2,689 | $89 | $-462 | 24.7% | -31.6% | 0.0% | 0.0% |
| Tech2_A | $2,681 | $81 | $-419 | 25.9% | -28.4% | 0.0% | 0.0% |
| Core_A | $2,668 | $68 | $-418 | 24.7% | -29.4% | 0.0% | 0.0% |

**Highest median dollar profit:** Tech3_B ($121 across 81 windows).

### 5M — $3,600 contributed per scenario

| Bot | Median final | Median profit | Worst profit | Historical loss frequency | Worst drawdown | 20%+ profit frequency | 40%+ profit frequency |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tech3_B | $3,868 | $268 | $-490 | 20.3% | -32.6% | 3.8% | 0.0% |
| Tech1_B | $3,867 | $267 | $-535 | 24.1% | -31.2% | 2.5% | 0.0% |
| Tech3_C | $3,831 | $231 | $-454 | 22.8% | -23.6% | 6.3% | 0.0% |
| Tech2_B | $3,828 | $228 | $-566 | 24.1% | -30.4% | 2.5% | 0.0% |
| Tech1_C | $3,822 | $222 | $-509 | 25.3% | -23.3% | 6.3% | 0.0% |
| Tech3_A | $3,820 | $220 | $-368 | 16.5% | -30.9% | 0.0% | 0.0% |
| Tech1_A | $3,810 | $210 | $-459 | 20.3% | -29.1% | 0.0% | 0.0% |
| Tech2_C | $3,809 | $209 | $-588 | 24.1% | -24.3% | 3.8% | 0.0% |
| Core_B | $3,803 | $203 | $-456 | 22.8% | -31.6% | 1.3% | 0.0% |
| Core_C | $3,803 | $203 | $-470 | 22.8% | -21.5% | 1.3% | 0.0% |
| Tech2_A | $3,777 | $177 | $-494 | 19.0% | -28.4% | 0.0% | 0.0% |
| Core_A | $3,731 | $131 | $-376 | 16.5% | -29.4% | 0.0% | 0.0% |

**Highest median dollar profit:** Tech3_B ($268 across 79 windows).

## Higher-return target frequencies

These targets are **profits relative to all deposited money**, not asset price returns. For separate time-weighted-return target frequencies, open `rolling_summary.csv` and inspect columns beginning with `frequency_twr_`.

| Horizon | Bot | +10% | +20% | +40% | +60% | +100% |
|---|---|---:|---:|---:|---:|---:|
| 2m | Core_A | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Core_B | 3.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Core_C | 3.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech1_A | 2.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech1_B | 8.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech1_C | 8.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech2_A | 4.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech2_B | 8.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech2_C | 8.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech3_A | 3.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech3_B | 4.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| 2m | Tech3_C | 4.9% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Core_A | 2.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Core_B | 6.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Core_C | 7.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Tech1_A | 6.2% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Tech1_B | 17.3% | 1.2% | 0.0% | 0.0% | 0.0% |
| 3m | Tech1_C | 16.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Tech2_A | 7.4% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Tech2_B | 16.0% | 1.2% | 0.0% | 0.0% | 0.0% |
| 3m | Tech2_C | 16.0% | 1.2% | 0.0% | 0.0% | 0.0% |
| 3m | Tech3_A | 11.1% | 0.0% | 0.0% | 0.0% | 0.0% |
| 3m | Tech3_B | 19.8% | 1.2% | 0.0% | 0.0% | 0.0% |
| 3m | Tech3_C | 16.0% | 1.2% | 0.0% | 0.0% | 0.0% |
| 5m | Core_A | 3.8% | 0.0% | 0.0% | 0.0% | 0.0% |
| 5m | Core_B | 15.2% | 1.3% | 0.0% | 0.0% | 0.0% |
| 5m | Core_C | 17.7% | 1.3% | 0.0% | 0.0% | 0.0% |
| 5m | Tech1_A | 16.5% | 0.0% | 0.0% | 0.0% | 0.0% |
| 5m | Tech1_B | 36.7% | 2.5% | 0.0% | 0.0% | 0.0% |
| 5m | Tech1_C | 32.9% | 6.3% | 0.0% | 0.0% | 0.0% |
| 5m | Tech2_A | 12.7% | 0.0% | 0.0% | 0.0% | 0.0% |
| 5m | Tech2_B | 32.9% | 2.5% | 0.0% | 0.0% | 0.0% |
| 5m | Tech2_C | 30.4% | 3.8% | 0.0% | 0.0% | 0.0% |
| 5m | Tech3_A | 25.3% | 0.0% | 0.0% | 0.0% | 0.0% |
| 5m | Tech3_B | 41.8% | 3.8% | 0.0% | 0.0% | 0.0% |
| 5m | Tech3_C | 29.1% | 6.3% | 0.0% | 0.0% | 0.0% |

## Latest-window balances (historical replay, not upcoming months)

| Horizon | Bot | Start | End | Deposits | Final | Profit |
|---|---|---|---|---:|---:|---:|
| 2m | Core_A | 2026-09-30 | 2026-11-27 | $2,100 | $2,013 | $-87 |
| 2m | Core_B | 2026-09-30 | 2026-11-27 | $2,100 | $1,974 | $-126 |
| 2m | Core_C | 2026-09-30 | 2026-11-27 | $2,100 | $1,948 | $-152 |
| 2m | Tech1_A | 2026-09-30 | 2026-11-27 | $2,100 | $1,964 | $-136 |
| 2m | Tech1_B | 2026-09-30 | 2026-11-27 | $2,100 | $1,924 | $-176 |
| 2m | Tech1_C | 2026-09-30 | 2026-11-27 | $2,100 | $1,952 | $-148 |
| 2m | Tech2_A | 2026-09-30 | 2026-11-27 | $2,100 | $1,933 | $-167 |
| 2m | Tech2_B | 2026-09-30 | 2026-11-27 | $2,100 | $1,902 | $-198 |
| 2m | Tech2_C | 2026-09-30 | 2026-11-27 | $2,100 | $1,858 | $-242 |
| 2m | Tech3_A | 2026-09-30 | 2026-11-27 | $2,100 | $1,978 | $-122 |
| 2m | Tech3_B | 2026-09-30 | 2026-11-27 | $2,100 | $1,944 | $-156 |
| 2m | Tech3_C | 2026-09-30 | 2026-11-27 | $2,100 | $1,912 | $-188 |
| 3m | Core_A | 2026-08-31 | 2026-11-27 | $2,600 | $2,526 | $-74 |
| 3m | Core_B | 2026-08-31 | 2026-11-27 | $2,600 | $2,441 | $-159 |
| 3m | Core_C | 2026-08-31 | 2026-11-27 | $2,600 | $2,408 | $-192 |
| 3m | Tech1_A | 2026-08-31 | 2026-11-27 | $2,600 | $2,459 | $-141 |
| 3m | Tech1_B | 2026-08-31 | 2026-11-27 | $2,600 | $2,380 | $-220 |
| 3m | Tech1_C | 2026-08-31 | 2026-11-27 | $2,600 | $2,417 | $-183 |
| 3m | Tech2_A | 2026-08-31 | 2026-11-27 | $2,600 | $2,440 | $-160 |
| 3m | Tech2_B | 2026-08-31 | 2026-11-27 | $2,600 | $2,373 | $-227 |
| 3m | Tech2_C | 2026-08-31 | 2026-11-27 | $2,600 | $2,312 | $-288 |
| 3m | Tech3_A | 2026-08-31 | 2026-11-27 | $2,600 | $2,503 | $-97 |
| 3m | Tech3_B | 2026-08-31 | 2026-11-27 | $2,600 | $2,423 | $-177 |
| 3m | Tech3_C | 2026-08-31 | 2026-11-27 | $2,600 | $2,381 | $-219 |
| 5m | Core_A | 2026-07-01 | 2026-11-27 | $3,600 | $3,553 | $-47 |
| 5m | Core_B | 2026-07-01 | 2026-11-27 | $3,600 | $3,408 | $-192 |
| 5m | Core_C | 2026-07-01 | 2026-11-27 | $3,600 | $3,357 | $-243 |
| 5m | Tech1_A | 2026-07-01 | 2026-11-27 | $3,600 | $3,498 | $-102 |
| 5m | Tech1_B | 2026-07-01 | 2026-11-27 | $3,600 | $3,389 | $-211 |
| 5m | Tech1_C | 2026-07-01 | 2026-11-27 | $3,600 | $3,440 | $-160 |
| 5m | Tech2_A | 2026-07-01 | 2026-11-27 | $3,600 | $3,393 | $-207 |
| 5m | Tech2_B | 2026-07-01 | 2026-11-27 | $3,600 | $3,284 | $-316 |
| 5m | Tech2_C | 2026-07-01 | 2026-11-27 | $3,600 | $3,174 | $-426 |
| 5m | Tech3_A | 2026-07-01 | 2026-11-27 | $3,600 | $3,582 | $-18 |
| 5m | Tech3_B | 2026-07-01 | 2026-11-27 | $3,600 | $3,450 | $-150 |
| 5m | Tech3_C | 2026-07-01 | 2026-11-27 | $3,600 | $3,337 | $-263 |

## Interpretation and limitations

- Multiple windows overlap substantially; their hit frequencies are **descriptive historical sample rates**, not independent-event probabilities.
- Windows are chosen approximately monthly, not randomly. Different sampling grids may change the observed frequencies.
- Strong historic winners were selected using today's knowledge, introducing survivorship/selection bias.
- Zero trading fees are configured. The model excludes taxes, bid-ask spreads, idle-cash interest and possible trade restrictions.
- Strategy A waits for dips and may end some windows holding cash. Strategy C sells and reenters; a short horizon makes its timing especially uncertain.
- The worst observed drawdown is not a bound on possible future losses.
- $1,100 plus $250 biweekly means 2m/3m/5m total deposits of $2,100/$2,600/$3,600 in this trading-session approximation.
- The latest window in each group ends on the newest historical date, **not** in February or April of next year.

