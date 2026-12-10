# AlgoVision daily report - 2026-12-10

Prices through 2026-12-10; 518 of 518 symbols. Every ticker links to its TradingView chart.

**Regime.** The beaten-down basket (equal weight, the 90 stocks that were beaten down 20 bars ago): -8.5% over 20 bars, +0.1% over 10, vs SPY -7.4% over 20 (difference -1.1%). Breadth: 42% of the universe above the 50-day MA (72% 20 bars ago), 31% beaten down (18% 20 bars ago). SPY vs its 50-day MA -6.2%, vs its 200-day MA -4.0%.

**Basket falling.** The beaten-down basket lost -8.5% over the last 20 bars. Every rule in this report buys beaten-down stocks; when the basket itself is falling, their absolute returns fall with it (September 2026: every table lost, about as much as the average beaten-down stock). In the ten-year backtests (docs/research_filters.md) a regime gate did not help: the rules earned more over random entries precisely when the basket was falling and SPY was below its 50-day MA. So this is a description, not a gate: expect lower absolute returns, do not skip the signals.

## 1. Insider buying (SEC Form 4, officers & directors, last 45 days)

Rule tested 2016-2026: purchase >= $100k in a **beaten-down** stock (below 200-day MA, 6-month return < -8%): +10% vs random entry over 60 bars, +15% over 120, hit ~68%, both halves of the decade. Purchases in uptrending stocks showed no edge and are listed in one line for context only.

### Beaten-down stocks (the tested setup)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -1.5% (26 names, hit 46%), -0.6% vs SPY, +0.4% vs the beaten-down basket; verdict: noise so far; to date -2.1% (41 names), +4.0% vs SPY, -1.1% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed | sector                 | last filing   | cluster (2+ insiders/30d)   |   insiders 30d |   buys | total   |   avg price |   last | 6m   | vs MA200   | CEO/CFO   | MACD pre-touch                            | buyers                                                       |
|:-------------------------------------------------------|--------------:|:-----------------------|:--------------|:----------------------------|---------------:|-------:|:--------|------------:|-------:|:-----|:-----------|:----------|:------------------------------------------|:-------------------------------------------------------------|
| [COHR](https://www.tradingview.com/chart/?symbol=COHR) |            20 | Information Technology | 2026-11-30    | yes                         |              3 |     33 | $53.14M |      198.01 | 239.19 | -34% | -19%       | yes       | above signal                              | ANDERSON JAMES ROBERT; Digirolomo Enrico; PAGLIUCA STEPHEN G |
| [BA](https://www.tradingview.com/chart/?symbol=BA)     |            27 | Industrials            | 2026-11-18    | yes                         |              3 |      3 | $2.01M  |      170.68 | 158.04 | -29% | -24%       |           | touching                                  | Buckley Mortimer J; JOHRI AKHIL; MOLLENKOPF STEVEN M         |
| [BG](https://www.tradingview.com/chart/?symbol=BG)     |            13 | Consumer Staples       | 2026-11-30    | yes                         |              2 |      4 | $1.83M  |       91.67 |  90.21 | -27% | -20%       |           | above signal                              | Mahoney Christopher; Zenuk Mark N                            |
| [CAT](https://www.tradingview.com/chart/?symbol=CAT)   |            27 | Industrials            | 2026-11-13    | yes                         |              2 |      2 | $0.83M  |      614.09 | 530.2  | -41% | -33%       |           | above signal                              | Fish James C Jr; MacLennan David                             |
| [CRH](https://www.tradingview.com/chart/?symbol=CRH)   |            20 | Materials              | 2026-11-10    | yes                         |              2 |      2 | $0.76M  |       94.87 |  89.52 | -14% | -10%       |           | 1% · touch >= 100.90 (+12.7%) · gap 47.5% | FEARON RICHARD H; Talbot Siobhan                             |
| [ETN](https://www.tradingview.com/chart/?symbol=ETN)   |            17 | Industrials            | 2026-11-30    | yes                         |              2 |      2 | $0.61M  |      310.72 | 319.93 | -18% | -18%       |           | above signal                              | Johnson Gerald; Trabacchin Andrea                            |
| [ALNY](https://www.tradingview.com/chart/?symbol=ALNY) |            20 |                        | 2026-11-12    | yes                         |              2 |      2 | $0.54M  |      154.74 | 173.52 | -40% | -33%       |           | above signal                              | SCHULMAN AMY W; Sigal Charles Elliott                        |
| [HBAN](https://www.tradingview.com/chart/?symbol=HBAN) |             7 | Financials             | 2026-10-29    | yes                         |              2 |      2 | $0.39M  |       17.36 |  13.54 | -20% | -16%       |           | 1% · touch >= 14.92 (+10.2%) · gap 30.1%  | ROLLINS JAMES D III; TORGOW GARY                             |
| [MGM](https://www.tradingview.com/chart/?symbol=MGM)   |            25 | Consumer Discretionary | 2026-11-03    | no                          |              1 |      3 | $51.74M |       29.64 |  32.96 | -30% | -15%       |           | 1% · touch >= 35.54 (+7.8%) · gap 38.4%   | Meister Keith A.                                             |
| [HOOD](https://www.tradingview.com/chart/?symbol=HOOD) |             8 | Financials             | 2026-11-30    | no                          |              1 |      2 | $15.00M |       62.36 |  69.2  | -25% | -24%       |           | above signal                              | Malka Meyer                                                  |
| [INTC](https://www.tradingview.com/chart/?symbol=INTC) |            26 | Information Technology | 2026-11-04    | no                          |              1 |      1 | $9.71M  |       64.73 |  53.28 | -54% | -40%       | yes       | above signal                              | TAN LIP BU                                                   |
| [AKAM](https://www.tradingview.com/chart/?symbol=AKAM) |            17 | Information Technology | 2026-11-13    | no                          |              1 |      1 | $2.55M  |       85.08 | 107.94 | -19% | -3%        | yes       | above signal                              | LEIGHTON F THOMSON                                           |
| [CVS](https://www.tradingview.com/chart/?symbol=CVS)   |            14 | Health Care            | 2026-11-06    | no                          |              1 |      1 | $2.00M  |       83.89 |  82.05 | -17% | -8%        |           | above signal                              | Shah Prem S                                                  |
| [ROK](https://www.tradingview.com/chart/?symbol=ROK)   |            22 | Industrials            | 2026-11-09    | no                          |              1 |      3 | $1.55M  |      386.36 | 384.37 | -15% | -9%        | yes       | above signal                              | Moret Blake D.                                               |
| [TFC](https://www.tradingview.com/chart/?symbol=TFC)   |             2 | Financials             | 2026-10-29    | no                          |              1 |      1 | $1.21M  |       48.36 |  42.93 | -14% | -11%       | yes       | 1% · touch >= 50.07 (+16.6%) · gap 72.9%  | Lyons Michael P.                                             |
| [XYL](https://www.tradingview.com/chart/?symbol=XYL)   |            28 | Industrials            | 2026-10-29    | no                          |              1 |      1 | $0.99M  |       89.6  |  96.09 | -11% | -13%       |           | above signal                              | KOCH D CHRISTIAN                                             |
| [PLD](https://www.tradingview.com/chart/?symbol=PLD)   |            13 | Real Estate            | 2026-11-19    | no                          |              1 |      1 | $0.59M  |      124.97 | 124.54 | -14% | -8%        |           | above signal                              | KELLY ALFRED F JR                                            |
| [BKR](https://www.tradingview.com/chart/?symbol=BKR)   |            25 | Energy                 | 2026-11-05    | no                          |              1 |      1 | $0.53M  |       53.1  |  46.72 | -26% | -20%       |           | above signal                              | RICE JOHN G                                                  |
| [WY](https://www.tradingview.com/chart/?symbol=WY)     |            18 | Real Estate            | 2026-11-13    | no                          |              1 |      1 | $0.31M  |       20.44 |  19.93 | -16% | -11%       |           | 2% · touch >= 20.84 (+4.5%) · gap 85.2%   | BECKWITT RICHARD                                             |
| [CTVA](https://www.tradingview.com/chart/?symbol=CTVA) |            18 | Materials              | 2026-11-16    | no                          |              1 |      1 | $0.30M  |        9.3  |   7.81 | -30% | -34%       | yes       | above signal                              | KISSAM LUTHER C IV                                           |
| [TJX](https://www.tradingview.com/chart/?symbol=TJX)   |            10 | Consumer Discretionary | 2026-11-20    | no                          |              1 |      1 | $0.20M  |      140.03 | 133.01 | -20% | -10%       |           | 1% · touch >= 142.69 (+7.3%) · gap 202.3% | PINTOFF CRAIG ADAM                                           |
| [ADM](https://www.tradingview.com/chart/?symbol=ADM)   |            23 | Consumer Staples       | 2026-11-09    | no                          |              1 |      1 | $0.20M  |       70.27 |  63.06 | -19% | -17%       |           | touching                                  | McAtee David R II                                            |

### Other stocks with insider purchases (context)

No tested edge (uptrending stocks), one line only: [ACN](https://www.tradingview.com/chart/?symbol=ACN) 2026-10-28 $3.20M CEO/CFO cluster, [PLTR](https://www.tradingview.com/chart/?symbol=PLTR) 2026-11-24 $122.25M, [KMI](https://www.tradingview.com/chart/?symbol=KMI) 2026-11-06 $14.99M, [WMB](https://www.tradingview.com/chart/?symbol=WMB) 2026-11-25 $1.63M, [HSIC](https://www.tradingview.com/chart/?symbol=HSIC) 2026-12-04 $0.83M, [CLX](https://www.tradingview.com/chart/?symbol=CLX) 2026-11-05 $0.40M, [ELV](https://www.tradingview.com/chart/?symbol=ELV) 2026-11-20 $0.38M, [SYY](https://www.tradingview.com/chart/?symbol=SYY) 2026-11-05 $0.19M, [ECL](https://www.tradingview.com/chart/?symbol=ECL) 2026-11-12 $0.18M, [URI](https://www.tradingview.com/chart/?symbol=URI) 2026-11-23 $0.15M.

3198 officer/director open-market trades scanned.

## 2. Short-horizon signals

### News-day rule (>=4% gap on >=3x volume in a beaten-down stock, last 5 bars; hold ~60 bars; tested +6-7% vs random)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -2.1% (44 names, hit 39%), +0.5% vs SPY, -2.9% vs the beaten-down basket; verdict: noise so far; to date -4.0% (50 names), +3.0% vs SPY, -3.6% vs the basket; verdict: noise so far.

none

### Falling Wedge in beaten-down stocks (confirmed = closed above the upper line within the last 5 bars; hold ~20 bars; tested +3% vs random). Wedges still forming are on the watch list at the end of this section, not here.

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +3.0% (43 names, hit 72%), +5.3% vs SPY, -1.2% vs the beaten-down basket; verdict: noise so far; to date +2.7% (55 names), +10.5% vs SPY, +0.7% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed |   score | start      | end        | breakout   |   bars since breakout |   level |   stop |   last | 6m   | vs MA200   | volume   | max vol 10d   | MACD pre-touch                           | group                            |
|:-------------------------------------------------------|--------------:|--------:|:-----------|:-----------|:-----------|----------------------:|--------:|-------:|-------:|:-----|:-----------|:---------|:--------------|:-----------------------------------------|:---------------------------------|
| [NFLX](https://www.tradingview.com/chart/?symbol=NFLX) |             2 |    0.67 | 2026-09-03 | 2026-12-09 | 2026-12-09 |                     1 |   59.12 |  53.09 |  59.99 | -27% | -24%       | 0.7x     | 1.2x          | above signal                             | not beaten (27%) + wedge forming |
| [PODD](https://www.tradingview.com/chart/?symbol=PODD) |             4 |    0.76 | 2026-11-05 | 2026-12-07 | 2026-12-07 |                     3 |  132.7  | 124.04 | 133.89 | -11% | -18%       | 1.0x     | 1.2x          | 29% · touch >= 135.19 (+1.0%) · gap 9.6% | not beaten (25%)                 |

Order: names whose peer group is beaten down too first (the one condition that separated in the ten-year backtest and in every review of the forward test so far, docs/research_groups.md), then the table's usual order. A display order, not a filter. Within that, deepest decline first: in the ten-year backtests a decline of more than 40% from the 52-week high added +5-6% excess over random entries at 20 bars, and the detector *score* predicted nothing (the highest tercile did worst in both halves of the decade), so the score is shown but not used for the order (docs/research_filters.md).

*group*: the stock's peer group as one equal-weight basket, beaten down or not (in brackets the share of the other members that are beaten down), and "+ wedge" when the basket itself is in a falling wedge. Signals where most of the group was beaten down too earned +1.2% (train) / +1.9% (test) more over 20 bars, positive in all 6 years tested, not confirmed at 60 bars (docs/research_groups.md); moderate evidence, context not a filter.

*volume*: the breakout day's volume vs the prior 20-day average; *max vol 10d*: the largest volume day of the last 10 bars vs the prior 60-day average. Ten-year backtest (docs/research_volume.md): a loud breakout day is not a better one (the quietest breakouts did best in the first half of the decade, flat in the second); a 3-5x climax day within the 10 bars before the breakout added +0.5-0.8% at 20 bars in both periods, the only volume condition that passed, and days above 5x did worst in both periods. Context, not a filter or a rank.

One-rule file in Hebrew with the full technical analysis of every wedge (confirmed and forming), why the stock fell and the brief, each table row linked to its section: `wedge_2026-12-10.md` (https://github.com/OrenRachamim/AlgoVision/blob/claude/stock-pattern-detection-b94x35/journal/wedge_2026-12-10.md).

### Early rally in beaten-down stocks (a turn rule fired in the last 3 bars; hold ~20 bars; tested +2-3% net, hit ~58-61%, +3.5-4% vs random entry, about 0 vs SPY at 20 bars)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +4.5% (125 names, hit 74%), +8.2% vs SPY, -0.3% vs the beaten-down basket; verdict: noise so far; to date +1.0% (170 names), +8.4% vs SPY, +0.4% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed | rules                |   rules fired | signal_date   |   bars_ago | signal day   | 10d    | 6m     | from 52w high   | vs MA50   | vs MA200   | volume   |   last | MACD pre-touch                            | group            | sector                 |
|:-------------------------------------------------------|--------------:|:---------------------|--------------:|:--------------|-----------:|:-------------|:-------|:-------|:----------------|:----------|:-----------|:---------|-------:|:------------------------------------------|:-----------------|:-----------------------|
| [AKAM](https://www.tradingview.com/chart/?symbol=AKAM) |            13 | golden_20_50         |             1 | 2026-12-10    |          0 | -5.1%        | +21.7% | -18.5% | -33.0%          | +14.0%    | -3.4%      | 0.8x     | 107.94 | above signal                              | beaten (100%)    | Information Technology |
| [RKLB](https://www.tradingview.com/chart/?symbol=RKLB) |            11 | ma50_cross, thrust   |             2 | 2026-12-09    |          1 | +1.6%        | +26.3% | -44.7% | -61.4%          | +0.3%     | -24.3%     | 0.8x     |  56.67 | above signal                              | beaten (100%)    |                        |
| [SNDK](https://www.tradingview.com/chart/?symbol=SNDK) |             5 | thrust               |             1 | 2026-12-09    |          1 | +4.3%        | +19.8% | -54.5% | -68.0%          | -32.6%    | -42.2%     | 1.0x     |  85.43 | above signal                              | beaten (88%)     | Information Technology |
| [MCHP](https://www.tradingview.com/chart/?symbol=MCHP) |             7 | thrust               |             1 | 2026-12-09    |          1 | +3.9%        | +8.1%  | -29.7% | -39.8%          | -11.2%    | -20.6%     | 0.8x     |  57.2  | above signal                              | beaten (50%)     | Information Technology |
| [ECHO](https://www.tradingview.com/chart/?symbol=ECHO) |            11 | thrust               |             1 | 2026-12-09    |          1 | +1.6%        | +12.7% | -16.3% | -32.0%          | +3.3%     | -7.1%      | 0.6x     |  94.19 | above signal                              | beaten (100%)    | Communication Services |
| [FCX](https://www.tradingview.com/chart/?symbol=FCX)   |             5 | thrust               |             1 | 2026-12-09    |          1 | +2.0%        | +12.9% | -12.8% | -32.4%          | -12.4%    | -15.8%     | 0.7x     |  51.36 | above signal                              | beaten (50%)     | Materials              |
| [ADI](https://www.tradingview.com/chart/?symbol=ADI)   |             2 | thrust               |             1 | 2026-12-09    |          1 | +2.2%        | +10.8% | -11.5% | -22.0%          | -10.7%    | -8.2%      | 0.7x     | 327.89 | 11% · touch >= 342.99 (+4.6%) · gap 10.8% | beaten (50%)     | Information Technology |
| [VST](https://www.tradingview.com/chart/?symbol=VST)   |             7 | rsi_turn             |             1 | 2026-12-08    |          2 | +1.4%        | +5.8%  | -10.1% | -26.9%          | -5.0%     | -12.0%     | 1.0x     | 131.62 | above signal                              | beaten (88%)     | Utilities              |
| [IBKR](https://www.tradingview.com/chart/?symbol=IBKR) |             6 | rsi_turn             |             1 | 2026-12-08    |          2 | +2.9%        | +2.2%  | -9.4%  | -20.4%          | -3.1%     | -6.1%      | 0.9x     |  77.33 | above signal                              | beaten (100%)    | Financials             |
| [TPL](https://www.tradingview.com/chart/?symbol=TPL)   |             2 | thrust               |             1 | 2026-12-09    |          1 | +2.4%        | +9.5%  | -26.5% | -48.8%          | -10.9%    | -28.8%     | 1.0x     | 267.78 | above signal                              | not beaten (0%)  | Energy                 |
| [CARR](https://www.tradingview.com/chart/?symbol=CARR) |            11 | rsi_turn             |             1 | 2026-12-09    |          1 | +1.1%        | +2.8%  | -19.7% | -28.2%          | -0.5%     | -10.3%     | 0.6x     |  51.2  | 2% · touch >= 53.55 (+4.6%) · gap 9.8%    | not beaten (31%) | Industrials            |
| [CASY](https://www.tradingview.com/chart/?symbol=CASY) |             7 | higher_high          |             1 | 2026-12-09    |          1 | +2.4%        | +7.4%  | -19.3% | -19.3%          | +8.2%     | -1.4%      | 2.1x     | 741.32 | above signal                              | not beaten (5%)  | Consumer Staples       |
| [CDNS](https://www.tradingview.com/chart/?symbol=CDNS) |             2 | rsi_turn             |             1 | 2026-12-09    |          1 | +1.6%        | +5.1%  | -19.0% | -25.1%          | -3.4%     | -5.3%      | 1.5x     | 297.33 | above signal                              |                  | Information Technology |
| [SRE](https://www.tradingview.com/chart/?symbol=SRE)   |             5 | higher_high          |             1 | 2026-12-09    |          1 | +1.6%        | +4.3%  | -8.3%  | -16.3%          | +1.7%     | -5.9%      | 1.1x     |  78.89 | above signal                              | not beaten (0%)  | Utilities              |
| [PLD](https://www.tradingview.com/chart/?symbol=PLD)   |             8 | ma50_cross, rsi_turn |             2 | 2026-12-08    |          2 | +0.4%        | +2.3%  | -11.9% | -14.0%          | +0.1%     | -5.6%      | 0.8x     | 124.54 | above signal                              | not beaten (25%) | Real Estate            |
| [RDDT](https://www.tradingview.com/chart/?symbol=RDDT) |             3 | thrust               |             1 | 2026-12-08    |          2 | +0.1%        | +8.9%  | -45.7% | -62.7%          | -19.5%    | -35.2%     | 0.9x     |  93.52 | above signal                              | not beaten (10%) | Communication Services |

Order: names whose peer group is beaten down too first (the one condition that separated in the ten-year backtest and in every review of the forward test so far, docs/research_groups.md), then the table's usual order. A display order, not a filter.

*rules*: `ma50_cross` = close back above the 50-day MA after >= 15 of 20 bars below it; `golden_20_50` = 20-day MA crosses above the 50-day; `higher_high` = first close above the swing high after a higher low (Dow turn); `thrust` = +8% in 10 bars from the 60-bar low after a flat or negative 6 months; `rsi_turn` = RSI(14) back above 50 after < 35. Tested 2016-2026 on beaten-down stocks only (below the 200-day MA, 6-month return < -8%), one entry per stock per 30 days, entry at the next open, 10 bps cost: 20 bars +2.7% (train) / +2.2% (test), hit 61% / 58%, +4.0% / +3.5% over random entries in the same stocks (t 19 / 13), positive in all 10 years, but only +0.6% / 0.0% over the SPY at 20 bars and +0.8% / -0.4% at 60 (the rule times the stock's own turn, it does not beat the index). Only the deepest declines beat the SPY (6m < -30%: +6.1% / +4.5% net at 20 bars, +2.5% / +2.1% over the SPY); two or more rules within a week helps a little. The journal logs the day-0 rows as `early_rally_beaten_down` (docs/research_rally.md).

*volume*: the signal day's volume vs the prior 20-day average. Ten-year backtest (docs/research_volume.md): a loud turn is not a better one (signal-day volume above 1.5x: -1.4% train / 0.0% test vs the quiet turns; a 5-day volume expansion into the turn hurt at 20 bars in both periods; a day above 5x the 60-day average within the last 10 bars was the worst bucket in both periods, hit 46-47%). Shown as context only.

### Crossed above the 200-day MA after a long run below it (close above the line after >= 120 bars at or below it, last 3 bars; no tested edge: runs of 120+ bars, 20 bars: +1.1% / +1.2% raw, +0.1% / +0.9% vs random entries in the same stock, +0.7% / +0.1% vs SPY, hit 54% / 52% (train / test, n 446 / 361))

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -4.1% (16 names, hit 44%), +0.4% vs SPY, -3.6% vs the beaten-down basket; verdict: too early; to date -4.7% (21 names), +1.8% vs SPY, -1.1% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed | cross date   |   bars ago |   bars below | below since   | cross day   | 10d    | 6m     | from 52w high   | vs MA50   | vs MA200   | volume   |   last |   MA200 | MACD pre-touch   | group                            | sector                 |
|:-------------------------------------------------------|--------------:|:-------------|-----------:|-------------:|:--------------|:------------|:-------|:-------|:----------------|:----------|:-----------|:---------|-------:|--------:|:-----------------|:---------------------------------|:-----------------------|
| [PDD](https://www.tradingview.com/chart/?symbol=PDD)   |             3 | 2026-12-08   |          2 |          227 | 2026-01-13    | +2.8%       | +0.0%  | +7.6%  | -28.7%          | +6.9%     | -0.8%      | 0.8x     |  87.46 |   88.18 | above signal     | not beaten (36%) + wedge forming |                        |
| [CHTR](https://www.tradingview.com/chart/?symbol=CHTR) |             4 | 2026-12-07   |          3 |          298 | 2025-09-30    | +6.5%       | +18.5% | +25.5% | -29.7%          | +38.2%    | +13.0%     | 1.3x     | 174.56 |  154.47 | above signal     | not beaten (25%)                 | Communication Services |

*bars below*: consecutive closes at or below the 200-day MA before the cross (*below since* is the first of them); the list is sorted by recency, then by the length of the run. A stock here is by definition no longer beaten down, so none of the beaten-down rules apply to it; the ten-year backtest of this event itself is in docs/research_ma200.md and the heading quotes its result: at 20 bars the crosses after 120+ bars below earned about +0.1% (train) / +0.9% (test) over random entries in the same stock, hit 54% / 52%; at 60 bars +3.1% / +1.7% over random entries but +2.7% / -2.5% vs the SPY, so no edge held in both periods; the crosses after only 60-119 bars below did worse in the first half of the decade (-1.9% at 20 bars). Context, not a rule: nothing enters the journal, the checklist or the flags.

### Watch list: falling wedges still forming (not a signal; the signal is the close above the upper line)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +0.7% (106 names, hit 53%), +1.3% vs SPY, -1.1% vs the beaten-down basket; verdict: noise so far; to date +1.2% (124 names), +8.7% vs SPY, -1.2% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed |   score | start      | end        |   level |    stop |    last | 6m   | vs MA200   | volume   | max vol 10d   | MACD pre-touch                           | group                        |
|:-------------------------------------------------------|--------------:|--------:|:-----------|:-----------|--------:|--------:|--------:|:-----|:-----------|:---------|:--------------|:-----------------------------------------|:-----------------------------|
| [GL](https://www.tradingview.com/chart/?symbol=GL)     |             1 |    0.72 | 2026-10-23 | 2026-12-10 |  154.77 |  148.18 |  147.82 | -10% | -8%        | 0.8x     | 1.6x          | touching                                 | not beaten (33%)             |
| [HUBB](https://www.tradingview.com/chart/?symbol=HUBB) |            22 |    0.75 | 2026-05-21 | 2026-12-10 |  458.56 |  403.03 |  418.48 | -10% | -12%       | 1.0x     | 1.5x          | above signal                             | beaten (50%)                 |
| [SLB](https://www.tradingview.com/chart/?symbol=SLB)   |             8 |    0.76 | 2026-08-31 | 2026-12-10 |   49.51 |   44.65 |   46.58 | -16% | -8%        | 1.2x     | 1.1x          | 6% · touch >= 48.01 (+3.1%) · gap 10.4%  | not beaten (27%)             |
| [BAC](https://www.tradingview.com/chart/?symbol=BAC)   |             6 |    0.82 | 2026-09-11 | 2026-12-10 |   47.09 |   45.09 |   45.32 | -17% | -16%       | 1.4x     | 1.6x          | 1% · touch >= 47.17 (+4.1%) · gap 13.9%  | beaten (38%) + wedge forming |
| [IRM](https://www.tradingview.com/chart/?symbol=IRM)   |             9 |    0.74 | 2026-10-22 | 2026-12-10 |  106.33 |  100.92 |  102.16 | -17% | -12%       | 1.2x     | 2.1x          | touching                                 | beaten (50%) + wedge forming |
| [DOW](https://www.tradingview.com/chart/?symbol=DOW)   |             3 |    0.78 | 2026-10-30 | 2026-12-10 |   29.07 |   26.84 |   27.01 | -18% | -16%       | 1.1x     | 1.3x          | 1% · touch >= 30.88 (+14.3%) · gap 43.0% | not beaten (27%)             |
| [ADM](https://www.tradingview.com/chart/?symbol=ADM)   |             6 |    0.71 | 2026-10-15 | 2026-12-10 |   65.55 |   61.74 |   63.06 | -19% | -17%       | 1.0x     | 1.4x          | touching                                 | not beaten (33%)             |
| [LEN](https://www.tradingview.com/chart/?symbol=LEN)   |             6 |    0.7  | 2026-10-28 | 2026-12-10 |   83.58 |   75.66 |   75.84 | -19% | -12%       | 1.1x     | 1.3x          | 1% · touch >= 86.50 (+14.1%) · gap 75.7% | not beaten (22%)             |
| [LYB](https://www.tradingview.com/chart/?symbol=LYB)   |             1 |    0.6  | 2026-11-10 | 2026-12-10 |   54.59 |   50.13 |   50.4  | -19% | -20%       | 0.9x     | 2.2x          | 1% · touch >= 56.86 (+12.8%) · gap 23.9% | not beaten (27%)             |
| [HBAN](https://www.tradingview.com/chart/?symbol=HBAN) |             1 |    0.61 | 2026-10-14 | 2026-12-10 |   14.38 |   13.63 |   13.54 | -20% | -16%       | 1.3x     | 1.1x          | 1% · touch >= 14.92 (+10.2%) · gap 30.1% | beaten (88%)                 |
| [HAL](https://www.tradingview.com/chart/?symbol=HAL)   |            27 |    0.67 | 2026-04-17 | 2026-12-10 |   34.32 |   29.26 |   30.23 | -23% | -14%       | 1.2x     | 1.1x          | 2% · touch >= 31.47 (+4.1%) · gap 13.5%  | not beaten (27%)             |
| [MS](https://www.tradingview.com/chart/?symbol=MS)     |             1 |    0.62 | 2026-10-14 | 2026-12-10 |  171.01 |  160.86 |  162.37 | -23% | -16%       | 1.1x     | 1.2x          | 4% · touch >= 168.23 (+3.6%) · gap 10.7% | beaten (38%) + wedge forming |
| [BA](https://www.tradingview.com/chart/?symbol=BA)     |             4 |    0.61 | 2026-08-05 | 2026-12-10 |  170.34 |  153.42 |  158.04 | -29% | -24%       | 1.4x     | 1.0x          | touching                                 | beaten (100%)                |
| [SMCI](https://www.tradingview.com/chart/?symbol=SMCI) |             1 |    0.62 | 2026-10-28 | 2026-12-10 |   24.26 |   19.62 |   22.37 | -30% | -30%       | 0.9x     | 1.2x          | above signal                             | beaten (100%)                |
| [ASML](https://www.tradingview.com/chart/?symbol=ASML) |             6 |    0.69 | 2026-10-02 | 2026-12-10 | 1327.62 | 1224.19 | 1247.01 | -34% | -22%       | 1.3x     | 1.4x          | above signal                             | beaten (88%)                 |
| [ORCL](https://www.tradingview.com/chart/?symbol=ORCL) |            14 |    0.83 | 2026-10-28 | 2026-12-10 |  102.74 |   90.24 |   96.76 | -47% | -35%       | 1.2x     | 1.6x          | 39% · touch >= 97.61 (+0.9%) · gap 7.8%  | beaten (100%)                |

In the first five weeks of the forward test the forming wedges lost about 6% over 20 bars (hit 11%), the confirmed ones did not; a stock inside a falling wedge is a stock still falling. The journal logs a wedge only on its breakout day.

*days listed*: reports (of the last 30) in which the name sat in that table, today included. In the first five weeks the names listed 4-7 days did worst; a fresh listing was better than a stale one.

*MACD pre-touch*: will the daily MACD line (12/26) reach its signal line (9) at the next close, while the lines are still apart today (gap above 5% of |signal|)? The cell shows the probability, the close above which the lines touch tomorrow and the move it needs from the last close (negative = they touch even on a drop that size), and today's gap; bold when the probability is 70% or more; "touching" / "above signal" when there is nothing to forecast. Calibration from the AdaptiveMACD project (fitted on 2.2M US stock-days; 2015-2026 out of sample, at >= 70% about 82% of the flagged stocks touched or crossed the next day). It predicts the movement of the indicator lines, not the price direction, and has no tested link to returns here: context, not a filter or a rank. Computed on split-adjusted, dividend-unadjusted closes fetched for this purpose (a `~` marks a name computed from the dividend-adjusted cache only).

## 3. Stock briefs (one per name in the tables above)

### Checklist: the names passing the most checks today

Not a new composite score: every column is one condition that can be checked on its own, and 'What has worked so far' and docs/research_filters.md say what each one did. A row needs a tested signal table today (news-day, confirmed wedge, insider buys in a beaten-down stock, early rally) and no warning flag (Z, S, T); then: a deep decline (D, more than 40% below the 52-week high: the strongest positive condition in the ten-year backtests), the peer group beaten down too (the one condition that separated both in the ten-year backtest and in every review of the forward test so far; it replaced 'market-wide among the causes', noise or worse in every review), and the read 'signs of a bottom' (five weeks only). Sorted by checks passed, then by read score; at most 10 names.

**Basket falling:** the beaten-down basket fell over the last 20 bars (see the regime line at the top); this applies to every name here. In the ten-year backtests the rules earned more over random entries when the basket was falling, so this is a description, not a gate.

No name passes the first two checks today (a signal table and no warning flag).

### Summary table

Full briefs (price context, why it fell, investor concerns and sentiment, analysts, last report, fundamentals) for 0 stocks in `briefs_2026-12-10.md`. The *read* column is a rule-based score over listed signals (signs of a bottom / undecided / still falling), not a forecast. *Why fell* names the evidence found around the largest down days (headlines naming the company, rating cuts, market-wide days) or says "not found"; nothing is inferred. *Vs peers 20d* is the stock's 20-day return relative to its peer group (the stocks most correlated with it after removing the market, from prices) and its z-score against the last year; below -2 means an unusual drop versus peers.

*Flags* (Z, S, T are warnings from the look-back of the first five weeks, context not a filter; D is a plus confirmed by the ten-year backtests; two or more warnings are bold): **Z** = warning: z vs peers below -1 (an unusual drop against the peer group; such names fell a further 5-7 points in 5-10 bars in the first five weeks; the sector proxy over ten years was noise); **S** = warning: negative sentiment read (five weeks only, not backtestable); **T** = warning: analysts' target more than 50% above the price, targets not yet cut (five weeks only); **D** = plus: more than 40% below the 52-week high. In the ten-year backtests the strongest positive condition of all three rules (+4-6% excess over random entries at 20 bars, positive in nearly every year, docs/research_filters.md); in the five weeks those names fell further.

**The read 'signs of a bottom' in the forward test**: against the other reads, -5.1% vs the beaten-down basket at 20 bars (n 70/117; verdict: better without it), -6.6% to date (n 85/131; verdict: better without it). The names read as 'signs of a bottom' have done worse than the rest so far; the read stays context, not a filter.

none

*MACD pre-touch*: will the daily MACD line (12/26) reach its signal line (9) at the next close, while the lines are still apart today (gap above 5% of |signal|)? The cell shows the probability, the close above which the lines touch tomorrow and the move it needs from the last close (negative = they touch even on a drop that size), and today's gap; bold when the probability is 70% or more; "touching" / "above signal" when there is nothing to forecast. Calibration from the AdaptiveMACD project (fitted on 2.2M US stock-days; 2015-2026 out of sample, at >= 70% about 82% of the flagged stocks touched or crossed the next day). It predicts the movement of the indicator lines, not the price direction, and has no tested link to returns here: context, not a filter or a rank. Computed on split-adjusted, dividend-unadjusted closes fetched for this purpose (a `~` marks a name computed from the dividend-adjusted cache only).

### Model decisions (Jev), a forward test

skipped (no OpenRouter API key, or the model was unreachable)

## 4. What has worked so far (every name the reports listed)

Every (table, symbol) pair measured from its first appearance in the dated reports (2026-09-05 to 2026-12-09, 67 reports): entry at the next open, return after 5, 10 and 20 bars and to the latest close, against SPY and against the beaten-down basket of the same day (the fair benchmark for a rule that only buys beaten-down stocks: a positive 'vs basket' means the filter picked better than the average beaten-down stock). Flags: Z = z vs peers below -1, S = negative sentiment, T = target upside above 50% (warnings), D = more than 40% below the 52-week high (a plus in the ten-year backtests, docs/research_filters.md). A ledger of the reports themselves, not a backtest: a few weeks, one regime, overlapping windows; small n in the cuts. 'Hit' = share of names with a positive return.

| group | n | 10 bars | hit 10 | vs basket 10 | n20 | 20 bars | hit 20 | vs SPY 20 | vs basket 20 | to date | hit | vs SPY | vs basket |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **by table** | | | | | | | | | | | | | |
| news-day | 50 | -2.5% | 35% | -1.8% | 44 | -2.1% | 39% | +0.5% | -2.9% | -4.0% | 42% | +3.0% | -3.6% |
| falling wedge (confirmed) | 55 | +2.3% | 57% | +0.7% | 43 | +3.0% | 72% | +5.3% | -1.2% | +2.7% | 53% | +10.5% | +0.7% |
| falling wedge, forming (watch list) | 124 | -0.4% | 45% | -0.2% | 106 | +0.7% | 53% | +1.3% | -1.1% | +1.2% | 54% | +8.7% | -1.2% |
| insider buys, beaten-down | 41 | -0.6% | 33% | +0.9% | 26 | -1.5% | 46% | -0.6% | +0.4% | -2.1% | 37% | +4.0% | -1.1% |
| insider buys, other | 26 | -2.7% | 19% | +0.5% | 26 | -1.7% | 27% | -2.9% | +1.2% | -8.2% | 38% | -0.0% | -10.5% |
| early rally | 170 | +3.4% | 71% | +1.2% | 125 | +4.5% | 74% | +8.2% | -0.3% | +1.0% | 52% | +8.4% | +0.4% |
| growth screen (retired) | 22 | -1.8% | 36% | +2.1% | 22 | -3.4% | 36% | -5.2% | +1.5% | -18.6% | 14% | -10.6% | -20.2% |
| **briefs** | | | | | | | | | | | | | |
| all briefs | 216 | +0.4% | 50% | +0.1% | 187 | +2.9% | 70% | +4.7% | -0.5% | +1.0% | 53% | +8.6% | -1.7% |
| **by number of flags** | | | | | | | | | | | | | |
| no warning flag | 104 | +0.8% | 53% | +0.1% | 93 | +3.8% | 78% | +5.5% | -0.1% | +2.5% | 61% | +10.4% | -1.2% |
| one warning flag | 93 | +0.5% | 51% | +0.7% | 78 | +3.5% | 69% | +5.4% | +0.4% | +1.8% | 49% | +9.1% | -0.0% |
| two or more warning flags | 19 | -2.9% | 31% | -2.8% | 16 | -5.4% | 25% | -3.3% | -7.7% | -11.1% | 32% | -4.0% | -12.5% |
| **by flag** | | | | | | | | | | | | | |
| Z: z vs peers below -1 (yes) | 43 | -0.3% | 51% | -0.7% | 37 | -0.9% | 46% | +1.4% | -4.0% | -5.8% | 37% | +1.5% | -6.9% |
| Z: z vs peers below -1 (no) | 173 | +0.6% | 50% | +0.3% | 150 | +3.9% | 76% | +5.5% | +0.4% | +2.7% | 57% | +10.3% | -0.4% |
| D: more than 40% below the 52-week high (a plus over ten years) (yes) | 45 | -0.7% | 36% | -0.6% | 36 | +1.6% | 58% | +3.5% | -1.5% | -3.7% | 38% | +3.5% | -5.2% |
| D: more than 40% below the 52-week high (a plus over ten years) (no) | 171 | +0.7% | 54% | +0.3% | 151 | +3.2% | 73% | +5.0% | -0.3% | +2.3% | 57% | +9.9% | -0.8% |
| S: negative sentiment (yes) | 61 | +0.0% | 43% | +0.0% | 55 | +2.3% | 64% | +4.0% | -0.9% | +1.1% | 52% | +8.9% | -2.0% |
| S: negative sentiment (no) | 155 | +0.5% | 53% | +0.2% | 132 | +3.2% | 73% | +5.0% | -0.3% | +1.0% | 54% | +8.4% | -1.6% |
| T: target upside above 50% (yes) | 33 | -1.7% | 38% | -0.8% | 24 | -2.0% | 46% | -0.4% | -4.4% | -6.8% | 33% | -0.4% | -7.2% |
| T: target upside above 50% (no) | 183 | +0.7% | 53% | +0.3% | 163 | +3.7% | 74% | +5.5% | +0.1% | +2.4% | 57% | +10.2% | -0.7% |
| **by read** | | | | | | | | | | | | | |
| read: signs of a bottom | 85 | -1.7% | 44% | -1.6% | 70 | -0.7% | 56% | +1.3% | -3.7% | -3.5% | 41% | +3.8% | -5.7% |
| read: undecided | 115 | +1.4% | 52% | +1.0% | 103 | +4.5% | 78% | +6.0% | +0.7% | +3.8% | 62% | +11.6% | +0.5% |
| read: still falling | 16 | +4.4% | 73% | +2.9% | 14 | +9.4% | 86% | +12.7% | +6.5% | +4.7% | 56% | +12.3% | +3.5% |
| **by cause of the decline** | | | | | | | | | | | | | |
| 'market-wide' among the causes (yes) | 98 | +0.3% | 56% | +0.1% | 74 | +1.0% | 57% | +3.4% | -2.0% | -2.3% | 39% | +4.5% | -3.3% |
| 'market-wide' among the causes (no) | 118 | +0.5% | 47% | +0.1% | 113 | +4.1% | 79% | +5.6% | +0.5% | +3.8% | 65% | +12.0% | -0.4% |
| **by days listed** | | | | | | | | | | | | | |
| listed 1 day | 28 | +2.1% | 63% | +1.1% | 24 | +4.5% | 75% | +5.3% | +0.8% | +3.1% | 54% | +10.6% | -0.7% |
| listed 2-3 days | 92 | +1.8% | 61% | +0.8% | 62 | +2.4% | 65% | +4.7% | -0.6% | -1.4% | 46% | +5.4% | -1.7% |
| listed 4-7 days | 167 | +0.1% | 52% | -0.5% | 125 | +1.1% | 61% | +3.3% | -1.7% | -0.4% | 47% | +6.7% | -1.2% |
| listed 8+ days | 201 | +0.5% | 44% | +0.8% | 181 | +0.6% | 50% | +2.1% | -0.2% | -1.6% | 49% | +6.2% | -3.0% |
| **by Jev** | | | | | | | | | | | | | |
| Jev: buy | 66 | -0.1% | 57% | -1.3% | 52 | +0.3% | 54% | +3.7% | -3.2% | -3.2% | 38% | +3.7% | -4.0% |
| Jev: watch | 124 | +4.9% | 81% | +2.0% | 108 | +5.9% | 75% | +9.2% | +1.4% | +3.3% | 62% | +11.0% | +1.1% |
| Jev: skip | 7 | +5.9% | 71% | +2.9% | 7 | +3.1% | 57% | +9.3% | +1.1% | -4.0% | 43% | +4.4% | -6.9% |
| Jev: P(buy) >= 0.6 (logged as jev_pick) | 47 | +0.1% | 56% | -1.3% | 36 | +1.6% | 50% | +5.1% | -1.6% | -2.3% | 40% | +4.4% | -3.2% |
| Jev: P(buy) < 0.2 | 86 | +5.3% | 81% | +2.3% | 77 | +5.7% | 71% | +9.6% | +1.7% | +2.0% | 57% | +9.9% | -0.2% |

## 5. Forward test (journal)

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      190 |      127 | +1.72% | 57%   | +5.38%   | +0.11%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       46 |       36 | +0.81% | 52%   | +3.45%   | -1.69%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       24 |        0 | -0.11% | 46%   | +5.65%   | +2.67%             |
| jev_pick                  | untested (forward test only)                     |       90 |       61 | -0.33% | 42%   | +2.80%   | -1.05%             |
| jev_skip                  | untested; a fall is the success case             |       17 |       16 | +1.19% | 59%   | +5.00%   | +1.09%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       56 |        6 | -4.41% | 43%   | +2.03%   | -4.16%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 190, closed: 127, open: 63
- closed trades: mean +4.38%, median +5.76%, hit 73%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean -3.64%, hit 25%
- SPY over the same holding periods: mean -3.66% (excess +5.38%)
- beaten-down basket over the same holding periods: mean +1.62% (excess +0.11%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 46, closed: 36, open: 10
- closed trades: mean +1.92%, median +3.50%, hit 61%, best +15.9%, worst -22.2%
- open trades mark-to-market: mean -3.19%, hit 20%
- SPY over the same holding periods: mean -2.63% (excess +3.45%)
- beaten-down basket over the same holding periods: mean +2.50% (excess -1.69%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 24, closed: 0, open: 24
- open trades mark-to-market: mean -0.11%, hit 46%
- SPY over the same holding periods: mean -5.76% (excess +5.65%)
- beaten-down basket over the same holding periods: mean -2.79% (excess +2.67%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 90, closed: 61, open: 29
- closed trades: mean +0.49%, median -0.31%, hit 49%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean -2.04%, hit 28%
- SPY over the same holding periods: mean -3.12% (excess +2.80%)
- beaten-down basket over the same holding periods: mean +0.72% (excess -1.05%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 17, closed: 16, open: 1
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -2.00%, hit 0%
- SPY over the same holding periods: mean -3.81% (excess +5.00%)
- beaten-down basket over the same holding periods: mean +0.09% (excess +1.09%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 56, closed: 6, open: 50
- closed trades: mean -1.00%, median +0.65%, hit 50%, best +12.5%, worst -24.5%
- open trades mark-to-market: mean -4.82%, hit 42%
- SPY over the same holding periods: mean -6.44% (excess +2.03%)
- beaten-down basket over the same holding periods: mean -0.25% (excess -4.16%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             66 |         120 | +21.98% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             61 |         120 | +11.31% |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             64 |         120 | -17.04% |
| newsday                   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-09-18    | 2026-09-21   |       71.82   |             58 |          60 | -16.47% |
| newsday                   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-09-24    | 2026-09-25   |       33.99   |             54 |          60 | -3.03%  |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-09-29    | 2026-09-30   |      602.02   |             51 |          60 | +3.67%  |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-10-01    | 2026-10-02   |       12.3087 |             49 |          60 | -36.55% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-10-01    | 2026-10-02   |      614      |             49 |          60 | +1.65%  |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-10-02    | 2026-10-05   |       33.4377 |             48 |          60 | +1.95%  |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.22   |             47 |          60 | -0.21%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             43 |          60 | +8.67%  |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             43 |          60 | +0.94%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             40 |          60 | -28.49% |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             39 |          60 | -32.62% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             38 |         120 | +3.61%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             33 |          60 | -8.13%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             32 |          60 | -16.63% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             31 |          60 | +6.06%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             31 |          60 | -5.56%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             30 |          60 | +9.09%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             30 |          60 | +2.18%  |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             30 |          60 | -28.33% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             30 |          60 | +16.18% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             29 |          60 | +0.47%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             29 |          60 | -3.18%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             29 |          60 | -3.98%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             29 |          60 | -1.94%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             28 |          60 | +1.42%  |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             28 |          60 | -18.53% |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             29 |         120 | +4.79%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             25 |          60 | +19.91% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.9    |             25 |          60 | -22.01% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.86   |             25 |          60 | +12.63% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             25 |          60 | -0.75%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             25 |          60 | -30.62% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             26 |         120 | -10.71% |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             26 |         120 | +2.20%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             26 |         120 | -13.00% |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             24 |          60 | -23.92% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             24 |          60 | +10.95% |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             24 |          60 | +23.15% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             24 |          60 | -5.26%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             24 |          60 | -7.94%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      106.03   |             24 |          60 | -3.65%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             24 |          60 | -0.41%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             24 |          60 | -12.24% |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             25 |         120 | -5.72%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             23 |          60 | +20.68% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             24 |         120 | +1.00%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             24 |         120 | -3.19%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             22 |          60 | +0.14%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             22 |          60 | -27.71% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             22 |         120 | -1.59%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             22 |         120 | -8.90%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             19 |          60 | -25.98% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             19 |          60 | -13.74% |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-11-12    | 2026-11-13   |      356.54   |             19 |          20 | -9.50%  |
| jev_pick                  | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-12    | 2026-11-13   |       15.63   |             19 |          20 | -6.97%  |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             19 |         120 | +4.11%  |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             19 |         120 | +9.02%  |
| early_rally_beaten_down   | [PCG](https://www.tradingview.com/chart/?symbol=PCG)     | 2026-11-13    | 2026-11-16   |       13.37   |             18 |          20 | +4.71%  |
| jev_pick                  | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-13    | 2026-11-16   |      201.36   |             18 |          20 | +18.79% |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             18 |         120 | +26.78% |
| early_rally_beaten_down   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-16    | 2026-11-17   |      215.69   |             17 |          20 | +4.69%  |
| jev_pick                  | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-16    | 2026-11-17   |      215.69   |             17 |          20 | +4.69%  |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             16 |          60 | -2.98%  |
| falling_wedge_beaten_down | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-17    | 2026-11-18   |       85.44   |             16 |          20 | +26.33% |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             18 |         120 | -4.22%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             17 |         120 | -15.04% |
| early_rally_beaten_down   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      136.496  |             16 |          20 | +2.52%  |
| jev_pick                  | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-11-17    | 2026-11-18   |      348.71   |             16 |          20 | -7.47%  |
| jev_pick                  | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      136.496  |             16 |          20 | +2.52%  |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             15 |          60 | +5.16%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             16 |         120 | -5.24%  |
| early_rally_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-18    | 2026-11-19   |      230.5    |             15 |          20 | +3.77%  |
| early_rally_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-18    | 2026-11-19   |       93.34   |             15 |          20 | +15.64% |
| early_rally_beaten_down   | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |             15 |          20 | -3.69%  |
| jev_pick                  | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |             15 |          20 | -3.69%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             14 |          60 | +0.42%  |
| early_rally_beaten_down   | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-19    | 2026-11-20   |      286.858  |             14 |          20 | +3.45%  |
| early_rally_beaten_down   | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-19    | 2026-11-20   |      505.18   |             14 |          20 | -0.12%  |
| jev_pick                  | [SNPS](https://www.tradingview.com/chart/?symbol=SNPS)   | 2026-11-19    | 2026-11-20   |      425      |             14 |          20 | +4.09%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             13 |          60 | +1.93%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      123.65   |             14 |         120 | +0.72%  |
| early_rally_beaten_down   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-11-20    | 2026-11-23   |       22.06   |             13 |          20 | +1.86%  |
| jev_pick                  | [KMI](https://www.tradingview.com/chart/?symbol=KMI)     | 2026-11-20    | 2026-11-23   |       30.71   |             13 |          20 | +4.30%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-20    | 2026-11-23   |      387.33   |             13 |          20 | -0.76%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-20    | 2026-11-23   |      125      |             13 |          20 | -0.37%  |
| jev_pick                  | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-20    | 2026-11-23   |      303.419  |             13 |          20 | -2.20%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-20    | 2026-11-23   |      553      |             13 |          20 | -8.76%  |
| jev_pick                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-20    | 2026-11-23   |      246.81   |             13 |          20 | -6.38%  |
| jev_pick                  | [TT](https://www.tradingview.com/chart/?symbol=TT)       | 2026-11-20    | 2026-11-23   |      407.032  |             13 |          20 | -2.97%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-20    | 2026-11-23   |      183.02   |             13 |          20 | -16.88% |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             12 |          60 | +4.63%  |
| falling_wedge_beaten_down | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-23    | 2026-11-24   |      169.09   |             12 |          20 | -10.04% |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             13 |         120 | -5.52%  |
| early_rally_beaten_down   | [APO](https://www.tradingview.com/chart/?symbol=APO)     | 2026-11-23    | 2026-11-24   |      116.18   |             12 |          20 | -3.39%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-23    | 2026-11-24   |      139.38   |             12 |          20 | -4.57%  |
| jev_pick                  | [STLD](https://www.tradingview.com/chart/?symbol=STLD)   | 2026-11-23    | 2026-11-24   |      211.71   |             12 |          20 | +0.58%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             12 |         120 | -1.73%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       65.05   |             12 |         120 | +9.42%  |
| early_rally_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-24    | 2026-11-25   |      164.43   |             11 |          20 | +5.53%  |
| early_rally_beaten_down   | [F](https://www.tradingview.com/chart/?symbol=F)         | 2026-11-24    | 2026-11-25   |       11.91   |             11 |          20 | -4.20%  |
| falling_wedge_beaten_down | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             10 |          20 | -4.53%  |
| early_rally_beaten_down   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-11-25    | 2026-11-27   |      352      |             10 |          20 | +0.72%  |
| early_rally_beaten_down   | [JBHT](https://www.tradingview.com/chart/?symbol=JBHT)   | 2026-11-25    | 2026-11-27   |      231.59   |             10 |          20 | -3.51%  |
| early_rally_beaten_down   | [CARR](https://www.tradingview.com/chart/?symbol=CARR)   | 2026-11-25    | 2026-11-27   |       54.57   |             10 |          20 | -6.18%  |
| early_rally_beaten_down   | [MOS](https://www.tradingview.com/chart/?symbol=MOS)     | 2026-11-25    | 2026-11-27   |       20.5414 |             10 |          20 | +0.72%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-25    | 2026-11-27   |       20.3917 |             10 |          20 | -2.26%  |
| jev_pick                  | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             10 |          20 | -4.53%  |
| jev_pick                  | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-25    | 2026-11-27   |      139.45   |             10 |          20 | -2.29%  |
| early_rally_beaten_down   | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-27    | 2026-11-30   |      175.731  |              9 |          20 | -3.97%  |
| early_rally_beaten_down   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-27    | 2026-11-30   |      364.07   |              9 |          20 | +5.83%  |
| early_rally_beaten_down   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-27    | 2026-11-30   |       36.5323 |              9 |          20 | -6.69%  |
| early_rally_beaten_down   | [ARE](https://www.tradingview.com/chart/?symbol=ARE)     | 2026-11-27    | 2026-11-30   |       43      |              9 |          20 | -12.91% |
| jev_pick                  | [PNR](https://www.tradingview.com/chart/?symbol=PNR)     | 2026-11-27    | 2026-11-30   |       73.67   |              9 |          20 | -7.41%  |
| falling_wedge_beaten_down | [AMAT](https://www.tradingview.com/chart/?symbol=AMAT)   | 2026-11-30    | 2026-12-01   |      339.23   |              8 |          20 | -12.48% |
| falling_wedge_beaten_down | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-30    | 2026-12-01   |      251.4    |              8 |          20 | -8.09%  |
| falling_wedge_beaten_down | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-30    | 2026-12-01   |      149.98   |              8 |          20 | -9.15%  |
| early_rally_beaten_down   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-11-30    | 2026-12-01   |      291.542  |              8 |          20 | -7.96%  |
| early_rally_beaten_down   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-11-30    | 2026-12-01   |      295.062  |              8 |          20 | -7.82%  |
| early_rally_beaten_down   | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-11-30    | 2026-12-01   |       81.16   |              8 |          20 | -4.72%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |              7 |          20 | -5.11%  |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |              8 |         120 | -5.75%  |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |              7 |          20 | -12.22% |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |              7 |          20 | -11.37% |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |              7 |          20 | -5.11%  |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |              7 |          20 | -6.58%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |              7 |          20 | -19.06% |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |              7 |          20 | -16.38% |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |              7 |          20 | -14.23% |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |              7 |          20 | -9.92%  |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |              7 |          20 | -9.54%  |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.8    |              7 |          20 | -9.05%  |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |              7 |          20 | -5.79%  |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |              7 |          20 | -9.32%  |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |              7 |          20 | +14.70% |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |              7 |          20 | +16.84% |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |              7 |          20 | -8.06%  |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.84   |              7 |          20 | +0.60%  |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |              7 |          20 | -8.17%  |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |              7 |          20 | -2.78%  |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |              7 |          20 | -5.06%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       80.2    |              6 |          20 | -1.63%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |              6 |          20 | -9.50%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |              6 |          20 | -5.36%  |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |              6 |          20 | -1.88%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |              5 |          60 | -8.52%  |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |              5 |          60 | -3.35%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |              5 |          20 | -13.04% |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |              5 |          20 | -6.04%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.5    |              5 |          20 | -1.35%  |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |              5 |          20 | -13.85% |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |              5 |          20 | -5.07%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |              5 |          20 | -4.75%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |              5 |          20 | -3.66%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |              4 |          20 | -8.89%  |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |              4 |          20 | -2.56%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       99.7    |              4 |          20 | -3.07%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |              3 |          20 | -0.02%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |              3 |          20 | +1.36%  |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |              2 |          20 | -4.39%  |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |              2 |          20 | +2.99%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |              2 |          20 | -4.13%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |              2 |          20 | -1.54%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |              2 |          20 | -2.81%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |              2 |          20 | +0.01%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |              2 |          20 | -4.86%  |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      104.6    |              2 |          20 | -2.33%  |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |              2 |          20 | -3.87%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |              2 |          20 | -2.00%  |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.565  |              1 |          20 | +0.71%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |              1 |          20 | -1.71%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |              1 |          20 | -1.85%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      740.82   |              1 |          20 | +0.07%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |              1 |          20 | -2.98%  |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      337.97   |              1 |          20 | -2.98%  |

---
Systematic screens and a forward test, not investment advice. Survivorship bias applies to all backtests (today's index members); see docs/research*.md for methods and caveats.
