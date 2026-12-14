# AlgoVision daily report - 2026-12-14

Prices through 2026-12-14; 518 of 518 symbols. Every ticker links to its TradingView chart.

**Regime.** The beaten-down basket (equal weight, the 93 stocks that were beaten down 20 bars ago): -6.6% over 20 bars, -4.5% over 10, vs SPY -7.5% over 20 (difference +1.0%). Breadth: 36% of the universe above the 50-day MA (71% 20 bars ago), 35% beaten down (18% 20 bars ago). SPY vs its 50-day MA -6.7%, vs its 200-day MA -4.9%.

**Basket falling.** The beaten-down basket lost -6.6% over the last 20 bars. Every rule in this report buys beaten-down stocks; when the basket itself is falling, their absolute returns fall with it (September 2026: every table lost, about as much as the average beaten-down stock). In the ten-year backtests (docs/research_filters.md) a regime gate did not help: the rules earned more over random entries precisely when the basket was falling and SPY was below its 50-day MA. So this is a description, not a gate: expect lower absolute returns, do not skip the signals.

## 1. Insider buying (SEC Form 4, officers & directors, last 45 days)

Rule tested 2016-2026: purchase >= $100k in a **beaten-down** stock (below 200-day MA, 6-month return < -8%): +10% vs random entry over 60 bars, +15% over 120, hit ~68%, both halves of the decade. Purchases in uptrending stocks showed no edge and are listed in one line for context only.

### Beaten-down stocks (the tested setup)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -1.5% (26 names, hit 46%), -0.6% vs SPY, +0.4% vs the beaten-down basket; verdict: noise so far; to date -2.8% (41 names), +4.1% vs SPY, -1.4% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed | sector                 | last filing   | cluster (2+ insiders/30d)   |   insiders 30d |   buys | total   |   avg price |   last | 6m   | vs MA200   | CEO/CFO   | MACD pre-touch                             | buyers                                                       |
|:-------------------------------------------------------|--------------:|:-----------------------|:--------------|:----------------------------|---------------:|-------:|:--------|------------:|-------:|:-----|:-----------|:----------|:-------------------------------------------|:-------------------------------------------------------------|
| [COHR](https://www.tradingview.com/chart/?symbol=COHR) |            22 | Information Technology | 2026-11-30    | yes                         |              3 |     33 | $53.14M |      198.01 | 252.12 | -39% | -15%       | yes       | above signal                               | ANDERSON JAMES ROBERT; Digirolomo Enrico; PAGLIUCA STEPHEN G |
| [BA](https://www.tradingview.com/chart/?symbol=BA)     |            29 | Industrials            | 2026-11-18    | yes                         |              3 |      3 | $2.01M  |      170.68 | 151.17 | -34% | -27%       |           | 1% · touch >= 165.93 (+9.8%) · gap 22.6%   | Buckley Mortimer J; JOHRI AKHIL; MOLLENKOPF STEVEN M         |
| [BG](https://www.tradingview.com/chart/?symbol=BG)     |            15 | Consumer Staples       | 2026-11-30    | yes                         |              2 |      4 | $1.83M  |       91.67 |  87.3  | -28% | -22%       |           | above signal                               | Mahoney Christopher; Zenuk Mark N                            |
| [CAT](https://www.tradingview.com/chart/?symbol=CAT)   |            29 | Industrials            | 2026-11-13    | yes                         |              2 |      2 | $0.83M  |      614.09 | 532.2  | -43% | -32%       |           | above signal                               | Fish James C Jr; MacLennan David                             |
| [CRH](https://www.tradingview.com/chart/?symbol=CRH)   |            22 | Materials              | 2026-11-10    | yes                         |              2 |      2 | $0.76M  |       94.87 |  88.22 | -19% | -11%       |           | 1% · touch >= 103.42 (+17.2%) · gap 111.2% | FEARON RICHARD H; Talbot Siobhan                             |
| [ETN](https://www.tradingview.com/chart/?symbol=ETN)   |            19 | Industrials            | 2026-11-30    | yes                         |              2 |      2 | $0.61M  |      310.72 | 317.45 | -22% | -19%       |           | above signal                               | Johnson Gerald; Trabacchin Andrea                            |
| [ALNY](https://www.tradingview.com/chart/?symbol=ALNY) |            22 |                        | 2026-11-12    | yes                         |              2 |      2 | $0.54M  |      154.74 | 168.07 | -42% | -35%       |           | above signal                               | SCHULMAN AMY W; Sigal Charles Elliott                        |
| [MGM](https://www.tradingview.com/chart/?symbol=MGM)   |            27 | Consumer Discretionary | 2026-11-03    | no                          |              1 |      3 | $51.74M |       29.64 |  32.88 | -32% | -15%       |           | 1% · touch >= 35.48 (+7.9%) · gap 48.5%    | Meister Keith A.                                             |
| [HOOD](https://www.tradingview.com/chart/?symbol=HOOD) |            10 | Financials             | 2026-11-30    | no                          |              1 |      2 | $15.00M |       62.36 |  66.95 | -32% | -26%       |           | above signal                               | Malka Meyer                                                  |
| [INTC](https://www.tradingview.com/chart/?symbol=INTC) |            28 | Information Technology | 2026-11-04    | no                          |              1 |      1 | $9.71M  |       64.73 |  51.86 | -59% | -41%       | yes       | above signal                               | TAN LIP BU                                                   |
| [AKAM](https://www.tradingview.com/chart/?symbol=AKAM) |            19 | Information Technology | 2026-11-13    | no                          |              1 |      1 | $2.55M  |       85.08 | 108.72 | -19% | -3%        | yes       | above signal                               | LEIGHTON F THOMSON                                           |
| [CVS](https://www.tradingview.com/chart/?symbol=CVS)   |            16 | Health Care            | 2026-11-06    | no                          |              1 |      1 | $2.00M  |       83.89 |  79.7  | -20% | -10%       |           | 21% · touch >= 80.99 (+1.6%) · gap 5.3%    | Shah Prem S                                                  |
| [ROK](https://www.tradingview.com/chart/?symbol=ROK)   |            24 | Industrials            | 2026-11-09    | no                          |              1 |      3 | $1.55M  |      386.36 | 382.8  | -17% | -9%        | yes       | above signal                               | Moret Blake D.                                               |
| [PLD](https://www.tradingview.com/chart/?symbol=PLD)   |            15 | Real Estate            | 2026-11-19    | no                          |              1 |      1 | $0.59M  |      124.97 | 127.13 | -13% | -6%        |           | above signal                               | KELLY ALFRED F JR                                            |
| [BKR](https://www.tradingview.com/chart/?symbol=BKR)   |            27 | Energy                 | 2026-11-05    | no                          |              1 |      1 | $0.53M  |       53.1  |  44.62 | -28% | -23%       |           | above signal                               | RICE JOHN G                                                  |
| [ELV](https://www.tradingview.com/chart/?symbol=ELV)   |             1 | Health Care            | 2026-11-20    | no                          |              1 |      1 | $0.38M  |      383.86 | 364.97 | -8%  | -3%        |           | 1% · touch >= 385.39 (+5.6%) · gap 17.6%   | PERU RAMIRO G                                                |
| [WY](https://www.tradingview.com/chart/?symbol=WY)     |            20 | Real Estate            | 2026-11-13    | no                          |              1 |      1 | $0.31M  |       20.44 |  20.14 | -17% | -10%       |           | 5% · touch >= 20.83 (+3.4%) · gap 162.0%   | BECKWITT RICHARD                                             |
| [CTVA](https://www.tradingview.com/chart/?symbol=CTVA) |            20 | Materials              | 2026-11-16    | no                          |              1 |      1 | $0.30M  |        9.3  |   7.77 | -31% | -34%       | yes       | above signal                               | KISSAM LUTHER C IV                                           |
| [TJX](https://www.tradingview.com/chart/?symbol=TJX)   |            12 | Consumer Discretionary | 2026-11-20    | no                          |              1 |      1 | $0.20M  |      140.03 | 138.39 | -17% | -6%        |           | 29% · touch >= 139.55 (+0.8%) · gap 60.4%  | PINTOFF CRAIG ADAM                                           |
| [ADM](https://www.tradingview.com/chart/?symbol=ADM)   |            25 | Consumer Staples       | 2026-11-09    | no                          |              1 |      1 | $0.20M  |       70.27 |  61.47 | -21% | -19%       |           | 25% · touch >= 62.02 (+0.9%) · gap 6.3%    | McAtee David R II                                            |

### Other stocks with insider purchases (context)

No tested edge (uptrending stocks), one line only: [PLTR](https://www.tradingview.com/chart/?symbol=PLTR) 2026-11-24 $122.25M, [KMI](https://www.tradingview.com/chart/?symbol=KMI) 2026-11-06 $14.99M, [WMB](https://www.tradingview.com/chart/?symbol=WMB) 2026-11-25 $1.63M, [HSIC](https://www.tradingview.com/chart/?symbol=HSIC) 2026-12-04 $0.83M, [CLX](https://www.tradingview.com/chart/?symbol=CLX) 2026-11-05 $0.40M, [SYY](https://www.tradingview.com/chart/?symbol=SYY) 2026-11-05 $0.19M, [ECL](https://www.tradingview.com/chart/?symbol=ECL) 2026-11-12 $0.18M, [URI](https://www.tradingview.com/chart/?symbol=URI) 2026-11-23 $0.15M.

3018 officer/director open-market trades scanned.

## 2. Short-horizon signals

### News-day rule (>=4% gap on >=3x volume in a beaten-down stock, last 5 bars; hold ~60 bars; tested +6-7% vs random)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -2.1% (44 names, hit 39%), +0.5% vs SPY, -2.9% vs the beaten-down basket; verdict: noise so far; to date -4.6% (50 names), +3.2% vs SPY, -4.0% vs the basket; verdict: noise so far.

none

### Falling Wedge in beaten-down stocks (confirmed = closed above the upper line within the last 5 bars; hold ~20 bars; tested +3% vs random). Wedges still forming are on the watch list at the end of this section, not here.

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +2.8% (45 names, hit 69%), +5.3% vs SPY, -1.0% vs the beaten-down basket; verdict: noise so far; to date +2.4% (55 names), +10.9% vs SPY, +0.8% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed |   score | start      | end        | breakout   |   bars since breakout |   level |   stop |   last | 6m   | vs MA200   | volume   | max vol 10d   | MACD pre-touch   | group                            |
|:-------------------------------------------------------|--------------:|--------:|:-----------|:-----------|:-----------|----------------------:|--------:|-------:|-------:|:-----|:-----------|:---------|:--------------|:-----------------|:---------------------------------|
| [NFLX](https://www.tradingview.com/chart/?symbol=NFLX) |             4 |    0.67 | 2026-09-03 | 2026-12-09 | 2026-12-09 |                     3 |   59.12 |  53.09 |  59.41 | -27% | -24%       | 0.7x     | 1.2x          | above signal     | not beaten (36%) + wedge forming |
| [PODD](https://www.tradingview.com/chart/?symbol=PODD) |             6 |    0.76 | 2026-11-05 | 2026-12-07 | 2026-12-07 |                     5 |  132.7  | 124.04 | 137.24 | -11% | -18%       | 1.0x     | 1.2x          | above signal     | not beaten (0%) + wedge forming  |

Order: names whose peer group is beaten down too first (the one condition that separated in the ten-year backtest and in every review of the forward test so far, docs/research_groups.md), then the table's usual order. A display order, not a filter. Within that, deepest decline first: in the ten-year backtests a decline of more than 40% from the 52-week high added +5-6% excess over random entries at 20 bars, and the detector *score* predicted nothing (the highest tercile did worst in both halves of the decade), so the score is shown but not used for the order (docs/research_filters.md).

*group*: the stock's peer group as one equal-weight basket, beaten down or not (in brackets the share of the other members that are beaten down), and "+ wedge" when the basket itself is in a falling wedge. Signals where most of the group was beaten down too earned +1.2% (train) / +1.9% (test) more over 20 bars, positive in all 6 years tested, not confirmed at 60 bars (docs/research_groups.md); moderate evidence, context not a filter.

*volume*: the breakout day's volume vs the prior 20-day average; *max vol 10d*: the largest volume day of the last 10 bars vs the prior 60-day average. Ten-year backtest (docs/research_volume.md): a loud breakout day is not a better one (the quietest breakouts did best in the first half of the decade, flat in the second); a 3-5x climax day within the 10 bars before the breakout added +0.5-0.8% at 20 bars in both periods, the only volume condition that passed, and days above 5x did worst in both periods. Context, not a filter or a rank.

One-rule file in Hebrew with the full technical analysis of every wedge (confirmed and forming), why the stock fell and the brief, each table row linked to its section: `wedge_2026-12-14.md` (https://github.com/OrenRachamim/AlgoVision/blob/claude/stock-pattern-detection-b94x35/journal/wedge_2026-12-14.md).

### Early rally in beaten-down stocks (a turn rule fired in the last 3 bars; hold ~20 bars; tested +2-3% net, hit ~58-61%, +3.5-4% vs random entry, about 0 vs SPY at 20 bars)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +4.3% (127 names, hit 73%), +8.1% vs SPY, -0.3% vs the beaten-down basket; verdict: noise so far; to date +0.5% (170 names), +8.7% vs SPY, +0.4% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed | rules        |   rules fired | signal_date   |   bars_ago | signal day   | 10d    | 6m     | from 52w high   | vs MA50   | vs MA200   | volume   |   last | MACD pre-touch   | group                            | sector                 |
|:-------------------------------------------------------|--------------:|:-------------|--------------:|:--------------|-----------:|:-------------|:-------|:-------|:----------------|:----------|:-----------|:---------|-------:|:-----------------|:---------------------------------|:-----------------------|
| [WDC](https://www.tradingview.com/chart/?symbol=WDC)   |             7 | rsi_turn     |             1 | 2026-12-14    |          0 | +3.8%        | -1.9%  | -51.7% | -57.7%          | -5.0%     | -25.6%     | 1.1x     | 315.35 | above signal     | beaten (88%)                     | Information Technology |
| [IBKR](https://www.tradingview.com/chart/?symbol=IBKR) |             7 | rsi_turn     |             1 | 2026-12-14    |          0 | +1.1%        | -1.2%  | -15.7% | -20.4%          | -2.4%     | -6.2%      | 1.2x     |  77.97 | above signal     | beaten (100%)                    | Financials             |
| [KEYS](https://www.tradingview.com/chart/?symbol=KEYS) |             4 | rsi_turn     |             1 | 2026-12-14    |          0 | +2.5%        | +5.6%  | -15.0% | -21.8%          | -3.0%     | -6.5%      | 1.4x     | 303.38 | above signal     | beaten (88%)                     | Information Technology |
| [COHR](https://www.tradingview.com/chart/?symbol=COHR) |            10 | ma50_cross   |             1 | 2026-12-11    |          1 | +7.0%        | +14.3% | -33.6% | -40.1%          | +6.7%     | -13.8%     | 0.9x     | 252.12 | above signal     | beaten (88%)                     | Information Technology |
| [MU](https://www.tradingview.com/chart/?symbol=MU)     |             5 | rsi_turn     |             1 | 2026-12-11    |          1 | +6.6%        | +17.0% | -22.9% | -37.6%          | -7.6%     | -4.5%      | 1.2x     | 739.65 | above signal     | beaten (88%)                     | Information Technology |
| [AKAM](https://www.tradingview.com/chart/?symbol=AKAM) |            15 | golden_20_50 |             1 | 2026-12-10    |          2 | -5.1%        | +21.7% | -18.5% | -33.0%          | +14.0%    | -3.4%      | 0.8x     | 108.72 | above signal     | beaten (100%)                    | Information Technology |
| [NFLX](https://www.tradingview.com/chart/?symbol=NFLX) |             2 | rsi_turn     |             1 | 2026-12-11    |          1 | +3.2%        | +1.6%  | -23.0% | -42.6%          | -3.0%     | -21.2%     | 1.6x     |  59.41 | above signal     | not beaten (36%) + wedge forming | Communication Services |
| [HWM](https://www.tradingview.com/chart/?symbol=HWM)   |            22 | higher_high  |             1 | 2026-12-11    |          1 | +5.5%        | +7.8%  | -11.4% | -19.9%          | +8.1%     | -5.1%      | 1.3x     | 237.61 | above signal     | not beaten (0%)                  | Industrials            |

Order: names whose peer group is beaten down too first (the one condition that separated in the ten-year backtest and in every review of the forward test so far, docs/research_groups.md), then the table's usual order. A display order, not a filter.

*rules*: `ma50_cross` = close back above the 50-day MA after >= 15 of 20 bars below it; `golden_20_50` = 20-day MA crosses above the 50-day; `higher_high` = first close above the swing high after a higher low (Dow turn); `thrust` = +8% in 10 bars from the 60-bar low after a flat or negative 6 months; `rsi_turn` = RSI(14) back above 50 after < 35. Tested 2016-2026 on beaten-down stocks only (below the 200-day MA, 6-month return < -8%), one entry per stock per 30 days, entry at the next open, 10 bps cost: 20 bars +2.7% (train) / +2.2% (test), hit 61% / 58%, +4.0% / +3.5% over random entries in the same stocks (t 19 / 13), positive in all 10 years, but only +0.6% / 0.0% over the SPY at 20 bars and +0.8% / -0.4% at 60 (the rule times the stock's own turn, it does not beat the index). Only the deepest declines beat the SPY (6m < -30%: +6.1% / +4.5% net at 20 bars, +2.5% / +2.1% over the SPY); two or more rules within a week helps a little. The journal logs the day-0 rows as `early_rally_beaten_down` (docs/research_rally.md).

*volume*: the signal day's volume vs the prior 20-day average. Ten-year backtest (docs/research_volume.md): a loud turn is not a better one (signal-day volume above 1.5x: -1.4% train / 0.0% test vs the quiet turns; a 5-day volume expansion into the turn hurt at 20 bars in both periods; a day above 5x the 60-day average within the last 10 bars was the worst bucket in both periods, hit 46-47%). Shown as context only.

### Crossed above the 200-day MA after a long run below it (close above the line after >= 120 bars at or below it, last 3 bars; no tested edge: runs of 120+ bars, 20 bars: +1.1% / +1.2% raw, +0.1% / +0.9% vs random entries in the same stock, +0.7% / +0.1% vs SPY, hit 54% / 52% (train / test, n 446 / 361))

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -4.1% (16 names, hit 44%), +0.4% vs SPY, -3.6% vs the beaten-down basket; verdict: too early; to date -5.3% (21 names), +2.1% vs SPY, -1.6% vs the basket; verdict: noise so far.

none

### Watch list: falling wedges still forming (not a signal; the signal is the close above the upper line)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +1.0% (107 names, hit 53%), +1.6% vs SPY, -0.7% vs the beaten-down basket; verdict: noise so far; to date +0.3% (131 names), +8.2% vs SPY, -1.5% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed |   score | start      | end        |   level |    stop |    last | 6m   | vs MA200   | volume   | max vol 10d   | MACD pre-touch                             | group                            |
|:-------------------------------------------------------|--------------:|--------:|:-----------|:-----------|--------:|--------:|--------:|:-----|:-----------|:---------|:--------------|:-------------------------------------------|:---------------------------------|
| [CEG](https://www.tradingview.com/chart/?symbol=CEG)   |             2 |    0.73 | 2026-09-30 | 2026-12-14 |  263.74 |  224.22 |  235.7  | -10% | -14%       | 1.5x     | 1.8x          | 5% · touch >= 249.81 (+6.0%) · gap 26.7%   | beaten (100%)                    |
| [FANG](https://www.tradingview.com/chart/?symbol=FANG) |             1 |    0.62 | 2026-10-07 | 2026-12-14 |  185.36 |  164.99 |  165.83 | -12% | -13%       | 1.0x     | 2.0x          | 1% · touch >= 182.72 (+10.2%) · gap 31.6%  | not beaten (40%) + wedge forming |
| [HUBB](https://www.tradingview.com/chart/?symbol=HUBB) |            22 |    0.75 | 2026-05-21 | 2026-12-14 |  457.07 |  402.23 |  423.76 | -13% | -11%       | 0.9x     | 1.1x          | 7% · touch >= 437.26 (+3.2%) · gap 32.8%   | beaten (60%)                     |
| [NVR](https://www.tradingview.com/chart/?symbol=NVR)   |             1 |    0.66 | 2026-10-22 | 2026-12-14 | 5654.82 | 5198.73 | 5201.74 | -18% | -17%       | 1.2x     | 1.1x          | 1% · touch >= 5856.41 (+12.6%) · gap 41.3% | not beaten (33%)                 |
| [IRM](https://www.tradingview.com/chart/?symbol=IRM)   |            11 |    0.77 | 2026-10-22 | 2026-12-14 |  105.37 |  100.54 |  101.91 | -19% | -12%       | 0.8x     | 1.2x          | 15% · touch >= 104.04 (+2.1%) · gap 11.5%  | beaten (50%) + wedge forming     |
| [BAC](https://www.tradingview.com/chart/?symbol=BAC)   |             8 |    0.78 | 2026-09-11 | 2026-12-14 |   46.58 |   44.16 |   44.26 | -20% | -18%       | 1.4x     | 1.6x          | 1% · touch >= 47.19 (+6.6%) · gap 19.2%    | beaten (62%)                     |
| [SLB](https://www.tradingview.com/chart/?symbol=SLB)   |            10 |    0.69 | 2026-08-31 | 2026-12-14 |   49.22 |   43.22 |   42.68 | -20% | -16%       | 1.1x     | 1.2x          | 1% · touch >= 51.15 (+19.9%) · gap 60.1%   | not beaten (40%) + wedge forming |
| [ADM](https://www.tradingview.com/chart/?symbol=ADM)   |             8 |    0.71 | 2026-10-15 | 2026-12-14 |   64.63 |   61.17 |   61.47 | -21% | -19%       | 1.0x     | 1.5x          | 25% · touch >= 62.02 (+0.9%) · gap 6.3%    | beaten (33%)                     |
| [MS](https://www.tradingview.com/chart/?symbol=MS)     |             3 |    0.64 | 2026-10-14 | 2026-12-14 |  168.85 |  159.01 |  160.43 | -26% | -17%       | 1.0x     | 1.2x          | 2% · touch >= 168.06 (+4.8%) · gap 15.3%   | beaten (62%)                     |
| [CARR](https://www.tradingview.com/chart/?symbol=CARR) |            23 |    0.75 | 2026-05-21 | 2026-12-14 |   54.25 |   49.04 |   50.45 | -29% | -16%       | 0.9x     | 3.1x          | 1% · touch >= 55.92 (+10.8%) · gap 102.3%  | not beaten (38%)                 |
| [SMCI](https://www.tradingview.com/chart/?symbol=SMCI) |             3 |    0.62 | 2026-10-28 | 2026-12-14 |   23.48 |   19.14 |   21.2  | -31% | -33%       | 0.7x     | 1.2x          | above signal                               | beaten (100%)                    |
| [ASML](https://www.tradingview.com/chart/?symbol=ASML) |             8 |    0.7  | 2026-10-29 | 2026-12-14 | 1311.71 | 1214.58 | 1271.57 | -33% | -20%       | 0.8x     | 1.4x          | above signal                               | beaten (88%)                     |
| [BA](https://www.tradingview.com/chart/?symbol=BA)     |             6 |    0.61 | 2026-07-21 | 2026-12-14 |  168.78 |  149.95 |  151.17 | -34% | -27%       | 2.7x     | 2.1x          | 1% · touch >= 165.93 (+9.8%) · gap 22.6%   | beaten (100%)                    |
| [ORCL](https://www.tradingview.com/chart/?symbol=ORCL) |            16 |    0.83 | 2026-10-28 | 2026-12-14 |   99.78 |   88.57 |   98.6  | -48% | -34%       | 2.1x     | 1.8x          | touching                                   | beaten (100%)                    |
| [OXY](https://www.tradingview.com/chart/?symbol=OXY)   |             2 |    0.7  | 2026-09-29 | 2026-12-14 |   53.77 |   50.3  |   49.13 | -9%  | -14%       | 0.8x     | 1.4x          | 1% · touch >= 54.99 (+11.9%) · gap 26.6%   | not beaten (40%) + wedge forming |

In the first five weeks of the forward test the forming wedges lost about 6% over 20 bars (hit 11%), the confirmed ones did not; a stock inside a falling wedge is a stock still falling. The journal logs a wedge only on its breakout day.

*days listed*: reports (of the last 30) in which the name sat in that table, today included. In the first five weeks the names listed 4-7 days did worst; a fresh listing was better than a stale one.

*MACD pre-touch*: will the daily MACD line (12/26) reach its signal line (9) at the next close, while the lines are still apart today (gap above 5% of |signal|)? The cell shows the probability, the close above which the lines touch tomorrow and the move it needs from the last close (negative = they touch even on a drop that size), and today's gap; bold when the probability is 70% or more; "touching" / "above signal" when there is nothing to forecast. Calibration from the AdaptiveMACD project (fitted on 2.2M US stock-days; 2015-2026 out of sample, at >= 70% about 82% of the flagged stocks touched or crossed the next day). It predicts the movement of the indicator lines, not the price direction, and has no tested link to returns here: context, not a filter or a rank. Computed on split-adjusted, dividend-unadjusted closes fetched for this purpose (a `~` marks a name computed from the dividend-adjusted cache only).

## 3. Stock briefs (one per name in the tables above)

### Checklist: the names passing the most checks today

Not a new composite score: every column is one condition that can be checked on its own, and 'What has worked so far' and docs/research_filters.md say what each one did. A row needs a tested signal table today (news-day, confirmed wedge, insider buys in a beaten-down stock, early rally) and no warning flag (Z, S, T); then: a deep decline (D, more than 40% below the 52-week high: the strongest positive condition in the ten-year backtests), the peer group beaten down too (the one condition that separated both in the ten-year backtest and in every review of the forward test so far; it replaced 'market-wide among the causes', noise or worse in every review), and the read 'signs of a bottom' (five weeks only). Sorted by checks passed, then by read score; at most 10 names.

**Basket falling:** the beaten-down basket fell over the last 20 bars (see the regime line at the top); this applies to every name here. In the ten-year backtests the rules earned more over random entries when the basket was falling, so this is a description, not a gate.

No name passes the first two checks today (a signal table and no warning flag).

### Summary table

Full briefs (price context, why it fell, investor concerns and sentiment, analysts, last report, fundamentals) for 0 stocks in `briefs_2026-12-14.md`. The *read* column is a rule-based score over listed signals (signs of a bottom / undecided / still falling), not a forecast. *Why fell* names the evidence found around the largest down days (headlines naming the company, rating cuts, market-wide days) or says "not found"; nothing is inferred. *Vs peers 20d* is the stock's 20-day return relative to its peer group (the stocks most correlated with it after removing the market, from prices) and its z-score against the last year; below -2 means an unusual drop versus peers.

*Flags* (Z, S, T are warnings from the look-back of the first five weeks, context not a filter; D is a plus confirmed by the ten-year backtests; two or more warnings are bold): **Z** = warning: z vs peers below -1 (an unusual drop against the peer group; such names fell a further 5-7 points in 5-10 bars in the first five weeks; the sector proxy over ten years was noise); **S** = warning: negative sentiment read (five weeks only, not backtestable); **T** = warning: analysts' target more than 50% above the price, targets not yet cut (five weeks only); **D** = plus: more than 40% below the 52-week high. In the ten-year backtests the strongest positive condition of all three rules (+4-6% excess over random entries at 20 bars, positive in nearly every year, docs/research_filters.md); in the five weeks those names fell further.

**The read 'signs of a bottom' in the forward test**: against the other reads, -5.4% vs the beaten-down basket at 20 bars (n 71/118; verdict: better without it), -5.5% to date (n 89/133; verdict: better without it). The names read as 'signs of a bottom' have done worse than the rest so far; the read stays context, not a filter.

none

*MACD pre-touch*: will the daily MACD line (12/26) reach its signal line (9) at the next close, while the lines are still apart today (gap above 5% of |signal|)? The cell shows the probability, the close above which the lines touch tomorrow and the move it needs from the last close (negative = they touch even on a drop that size), and today's gap; bold when the probability is 70% or more; "touching" / "above signal" when there is nothing to forecast. Calibration from the AdaptiveMACD project (fitted on 2.2M US stock-days; 2015-2026 out of sample, at >= 70% about 82% of the flagged stocks touched or crossed the next day). It predicts the movement of the indicator lines, not the price direction, and has no tested link to returns here: context, not a filter or a rank. Computed on split-adjusted, dividend-unadjusted closes fetched for this purpose (a `~` marks a name computed from the dividend-adjusted cache only).

### Model decisions (Jev), a forward test

skipped (no OpenRouter API key, or the model was unreachable)

## 4. What has worked so far (every name the reports listed)

Every (table, symbol) pair measured from its first appearance in the dated reports (2026-09-05 to 2026-12-11, 69 reports): entry at the next open, return after 5, 10 and 20 bars and to the latest close, against SPY and against the beaten-down basket of the same day (the fair benchmark for a rule that only buys beaten-down stocks: a positive 'vs basket' means the filter picked better than the average beaten-down stock). Flags: Z = z vs peers below -1, S = negative sentiment, T = target upside above 50% (warnings), D = more than 40% below the 52-week high (a plus in the ten-year backtests, docs/research_filters.md). A ledger of the reports themselves, not a backtest: a few weeks, one regime, overlapping windows; small n in the cuts. 'Hit' = share of names with a positive return.

| group | n | 10 bars | hit 10 | vs basket 10 | n20 | 20 bars | hit 20 | vs SPY 20 | vs basket 20 | to date | hit | vs SPY | vs basket |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **by table** | | | | | | | | | | | | | |
| news-day | 50 | -2.5% | 35% | -1.8% | 44 | -2.1% | 39% | +0.5% | -2.9% | -4.6% | 42% | +3.2% | -4.0% |
| falling wedge (confirmed) | 55 | +2.0% | 55% | +0.5% | 45 | +2.8% | 69% | +5.3% | -1.0% | +2.4% | 55% | +10.9% | +0.8% |
| falling wedge, forming (watch list) | 131 | -0.4% | 45% | -0.1% | 107 | +1.0% | 53% | +1.6% | -0.7% | +0.3% | 49% | +8.2% | -1.5% |
| insider buys, beaten-down | 41 | -0.6% | 33% | +0.9% | 26 | -1.5% | 46% | -0.6% | +0.4% | -2.8% | 39% | +4.1% | -1.4% |
| insider buys, other | 26 | -2.7% | 19% | +0.5% | 26 | -1.7% | 27% | -2.9% | +1.2% | -9.0% | 42% | -0.1% | -10.9% |
| early rally | 170 | +3.3% | 70% | +1.2% | 127 | +4.3% | 73% | +8.1% | -0.3% | +0.5% | 53% | +8.7% | +0.4% |
| growth screen (retired) | 22 | -1.8% | 36% | +2.1% | 22 | -3.4% | 36% | -5.2% | +1.5% | -19.5% | 5% | -10.7% | -20.7% |
| **briefs** | | | | | | | | | | | | | |
| all briefs | 222 | +0.3% | 50% | +0.1% | 189 | +3.0% | 70% | +4.8% | -0.3% | +0.3% | 51% | +8.4% | -1.9% |
| **by number of flags** | | | | | | | | | | | | | |
| no warning flag | 108 | +0.7% | 52% | +0.0% | 94 | +3.7% | 78% | +5.4% | -0.1% | +1.6% | 56% | +9.9% | -1.5% |
| one warning flag | 95 | +0.5% | 52% | +0.7% | 79 | +3.9% | 70% | +5.8% | +0.9% | +1.3% | 51% | +9.3% | -0.0% |
| two or more warning flags | 19 | -2.9% | 31% | -2.8% | 16 | -5.4% | 25% | -3.3% | -7.7% | -12.6% | 32% | -4.7% | -13.7% |
| **by flag** | | | | | | | | | | | | | |
| Z: z vs peers below -1 (yes) | 43 | -0.3% | 51% | -0.7% | 37 | -0.9% | 46% | +1.4% | -4.0% | -7.2% | 35% | +0.9% | -7.9% |
| Z: z vs peers below -1 (no) | 179 | +0.5% | 50% | +0.3% | 152 | +3.9% | 76% | +5.7% | +0.6% | +2.0% | 55% | +10.2% | -0.5% |
| D: more than 40% below the 52-week high (a plus over ten years) (yes) | 47 | -0.6% | 37% | -0.5% | 38 | +2.0% | 58% | +4.1% | -0.6% | -3.6% | 40% | +4.2% | -4.6% |
| D: more than 40% below the 52-week high (a plus over ten years) (no) | 175 | +0.6% | 54% | +0.3% | 151 | +3.2% | 73% | +5.0% | -0.3% | +1.3% | 54% | +9.5% | -1.2% |
| S: negative sentiment (yes) | 61 | -0.1% | 43% | +0.0% | 55 | +2.3% | 64% | +4.0% | -0.9% | +0.3% | 54% | +8.9% | -2.3% |
| S: negative sentiment (no) | 161 | +0.5% | 53% | +0.2% | 134 | +3.3% | 72% | +5.2% | -0.1% | +0.2% | 50% | +8.2% | -1.8% |
| T: target upside above 50% (yes) | 35 | -1.6% | 40% | -0.6% | 25 | -0.8% | 48% | +1.1% | -2.8% | -6.5% | 37% | +0.4% | -6.5% |
| T: target upside above 50% (no) | 187 | +0.7% | 52% | +0.2% | 164 | +3.6% | 73% | +5.4% | +0.0% | +1.5% | 54% | +9.9% | -1.1% |
| **by read** | | | | | | | | | | | | | |
| read: signs of a bottom | 89 | -1.7% | 45% | -1.5% | 71 | -0.8% | 55% | +1.2% | -3.7% | -3.6% | 42% | +4.2% | -5.2% |
| read: undecided | 117 | +1.3% | 51% | +1.0% | 104 | +4.7% | 78% | +6.2% | +1.0% | +2.6% | 58% | +11.0% | -0.2% |
| read: still falling | 16 | +4.2% | 75% | +2.9% | 14 | +9.4% | 86% | +12.7% | +6.5% | +4.3% | 56% | +12.7% | +3.4% |
| **by cause of the decline** | | | | | | | | | | | | | |
| 'market-wide' among the causes (yes) | 103 | +0.2% | 55% | +0.1% | 76 | +1.3% | 57% | +3.8% | -1.5% | -2.8% | 38% | +4.4% | -3.4% |
| 'market-wide' among the causes (no) | 119 | +0.5% | 47% | +0.1% | 113 | +4.1% | 79% | +5.6% | +0.5% | +2.9% | 63% | +11.8% | -0.7% |
| **by days listed** | | | | | | | | | | | | | |
| listed 1 day | 31 | +2.0% | 62% | +1.1% | 23 | +4.6% | 74% | +5.6% | +1.2% | +1.5% | 48% | +8.8% | -1.1% |
| listed 2-3 days | 92 | +1.7% | 61% | +0.8% | 62 | +2.6% | 66% | +4.9% | -0.4% | -2.2% | 42% | +5.3% | -2.2% |
| listed 4-7 days | 165 | +0.0% | 52% | -0.4% | 129 | +1.3% | 60% | +3.6% | -1.2% | -0.9% | 48% | +7.1% | -1.3% |
| listed 8+ days | 207 | +0.4% | 44% | +0.8% | 183 | +0.5% | 49% | +2.0% | -0.3% | -2.2% | 48% | +6.4% | -3.0% |
| **by Jev** | | | | | | | | | | | | | |
| Jev: buy | 70 | -0.1% | 58% | -1.3% | 53 | +0.1% | 53% | +3.5% | -3.2% | -3.3% | 39% | +4.1% | -3.6% |
| Jev: watch | 126 | +4.7% | 80% | +1.9% | 109 | +6.1% | 75% | +9.5% | +1.7% | +2.2% | 56% | +10.6% | +0.4% |
| Jev: skip | 7 | +5.9% | 71% | +2.9% | 7 | +3.1% | 57% | +9.3% | +1.1% | -3.6% | 43% | +5.6% | -6.1% |
| Jev: P(buy) >= 0.6 (logged as jev_pick) | 50 | +0.1% | 57% | -1.2% | 36 | +1.6% | 50% | +5.1% | -1.6% | -1.9% | 42% | +5.3% | -2.3% |
| Jev: P(buy) < 0.2 | 87 | +5.3% | 82% | +2.3% | 77 | +5.7% | 71% | +9.6% | +1.7% | +1.2% | 53% | +9.7% | -0.6% |

## 5. Forward test (journal)

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      192 |      128 | +1.69% | 58%   | +5.60%   | +0.20%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       46 |       37 | +1.17% | 54%   | +3.97%   | -1.28%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       24 |        0 | -0.74% | 42%   | +5.84%   | +2.22%             |
| jev_pick                  | untested (forward test only)                     |      100 |       63 | -0.25% | 39%   | +2.93%   | -0.69%             |
| jev_skip                  | untested; a fall is the success case             |       17 |       16 | +0.96% | 59%   | +4.82%   | +0.89%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       56 |        7 | -5.23% | 39%   | +1.93%   | -4.82%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 192, closed: 128, open: 64
- closed trades: mean +4.41%, median +5.77%, hit 73%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean -3.75%, hit 28%
- SPY over the same holding periods: mean -3.91% (excess +5.60%)
- beaten-down basket over the same holding periods: mean +1.49% (excess +0.20%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 46, closed: 37, open: 9
- closed trades: mean +1.83%, median +3.28%, hit 59%, best +15.9%, worst -22.2%
- open trades mark-to-market: mean -1.52%, hit 33%
- SPY over the same holding periods: mean -2.79% (excess +3.97%)
- beaten-down basket over the same holding periods: mean +2.46% (excess -1.28%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 24, closed: 0, open: 24
- open trades mark-to-market: mean -0.74%, hit 42%
- SPY over the same holding periods: mean -6.58% (excess +5.84%)
- beaten-down basket over the same holding periods: mean -2.95% (excess +2.22%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 100, closed: 63, open: 37
- closed trades: mean +0.80%, median -0.31%, hit 49%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean -2.04%, hit 22%
- SPY over the same holding periods: mean -3.19% (excess +2.93%)
- beaten-down basket over the same holding periods: mean +0.44% (excess -0.69%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 17, closed: 16, open: 1
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -5.83%, hit 0%
- SPY over the same holding periods: mean -3.86% (excess +4.82%)
- beaten-down basket over the same holding periods: mean +0.07% (excess +0.89%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 56, closed: 7, open: 49
- closed trades: mean -3.33%, median -1.99%, hit 43%, best +12.5%, worst -24.5%
- open trades mark-to-market: mean -5.51%, hit 39%
- SPY over the same holding periods: mean -7.16% (excess +1.93%)
- beaten-down basket over the same holding periods: mean -0.42% (excess -4.82%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             68 |         120 | +20.67% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             63 |         120 | +9.93%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             66 |         120 | -17.48% |
| newsday                   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-09-24    | 2026-09-25   |       33.99   |             56 |          60 | -3.27%  |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-09-29    | 2026-09-30   |      602.02   |             53 |          60 | +3.53%  |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-10-01    | 2026-10-02   |       12.3087 |             51 |          60 | -36.87% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-10-01    | 2026-10-02   |      614      |             51 |          60 | +1.51%  |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-10-02    | 2026-10-05   |       33.4377 |             50 |          60 | +3.24%  |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.22   |             49 |          60 | +2.00%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             45 |          60 | +6.15%  |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             45 |          60 | +1.30%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             42 |          60 | -35.62% |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             41 |          60 | -39.34% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             40 |         120 | +7.20%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             35 |          60 | -7.01%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             34 |          60 | -16.40% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             33 |          60 | +4.62%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             33 |          60 | -4.37%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             32 |          60 | +9.34%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             32 |          60 | +8.01%  |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             32 |          60 | -28.28% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             32 |          60 | +12.46% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             31 |          60 | -2.68%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             31 |          60 | -5.10%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             31 |          60 | -5.88%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             31 |          60 | -3.03%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             30 |          60 | +2.06%  |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             30 |          60 | -20.70% |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             31 |         120 | +3.36%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             27 |          60 | +21.89% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.9    |             27 |          60 | -23.08% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.86   |             27 |          60 | +9.19%  |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             27 |          60 | -0.56%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             27 |          60 | -29.33% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             28 |         120 | -14.59% |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             28 |         120 | +1.95%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             28 |         120 | -12.68% |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             26 |          60 | -23.23% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             26 |          60 | +9.20%  |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             26 |          60 | +21.35% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             26 |          60 | -7.51%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             26 |          60 | -7.68%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      106.03   |             26 |          60 | -3.89%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             26 |          60 | -0.81%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             26 |          60 | -12.53% |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             27 |         120 | -8.23%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             25 |          60 | +22.80% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             26 |         120 | -3.54%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             26 |         120 | -4.60%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             24 |          60 | +0.62%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             24 |          60 | -28.83% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             24 |         120 | -1.99%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             24 |         120 | -11.19% |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             21 |          60 | -27.13% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             21 |          60 | -14.18% |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             21 |         120 | +9.74%  |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             21 |         120 | +5.59%  |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             20 |         120 | +27.70% |
| early_rally_beaten_down   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-16    | 2026-11-17   |      215.69   |             19 |          20 | -2.57%  |
| jev_pick                  | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-16    | 2026-11-17   |      215.69   |             19 |          20 | -2.57%  |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             18 |          60 | -1.76%  |
| falling_wedge_beaten_down | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-17    | 2026-11-18   |       85.44   |             18 |          20 | +27.25% |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             20 |         120 | -3.21%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             19 |         120 | -15.48% |
| early_rally_beaten_down   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      136.496  |             18 |          20 | +4.78%  |
| jev_pick                  | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-11-17    | 2026-11-18   |      348.71   |             18 |          20 | -0.17%  |
| jev_pick                  | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      136.496  |             18 |          20 | +4.78%  |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             17 |          60 | -2.13%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             18 |         120 | -5.98%  |
| early_rally_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-18    | 2026-11-19   |      230.5    |             17 |          20 | +9.38%  |
| early_rally_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-18    | 2026-11-19   |       93.34   |             17 |          20 | +16.48% |
| early_rally_beaten_down   | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |             17 |          20 | -3.26%  |
| jev_pick                  | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |             17 |          20 | -3.26%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             16 |          60 | -1.16%  |
| early_rally_beaten_down   | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-19    | 2026-11-20   |      286.858  |             16 |          20 | +9.93%  |
| early_rally_beaten_down   | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-19    | 2026-11-20   |      505.18   |             16 |          20 | +4.06%  |
| jev_pick                  | [SNPS](https://www.tradingview.com/chart/?symbol=SNPS)   | 2026-11-19    | 2026-11-20   |      425      |             16 |          20 | +6.72%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             15 |          60 | +0.74%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      123.65   |             16 |         120 | +2.81%  |
| early_rally_beaten_down   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-11-20    | 2026-11-23   |       22.06   |             15 |          20 | +2.22%  |
| jev_pick                  | [KMI](https://www.tradingview.com/chart/?symbol=KMI)     | 2026-11-20    | 2026-11-23   |       30.71   |             15 |          20 | +1.04%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-20    | 2026-11-23   |      387.33   |             15 |          20 | -1.17%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-20    | 2026-11-23   |      125      |             15 |          20 | +1.70%  |
| jev_pick                  | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-20    | 2026-11-23   |      303.419  |             15 |          20 | +3.93%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-20    | 2026-11-23   |      553      |             15 |          20 | -4.93%  |
| jev_pick                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-20    | 2026-11-23   |      246.81   |             15 |          20 | -5.40%  |
| jev_pick                  | [TT](https://www.tradingview.com/chart/?symbol=TT)       | 2026-11-20    | 2026-11-23   |      407.032  |             15 |          20 | -2.65%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-20    | 2026-11-23   |      183.02   |             15 |          20 | -17.00% |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             14 |          60 | +3.16%  |
| falling_wedge_beaten_down | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-23    | 2026-11-24   |      169.09   |             14 |          20 | -10.17% |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             15 |         120 | -1.70%  |
| early_rally_beaten_down   | [APO](https://www.tradingview.com/chart/?symbol=APO)     | 2026-11-23    | 2026-11-24   |      116.18   |             14 |          20 | -8.34%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-23    | 2026-11-24   |      139.38   |             14 |          20 | -0.71%  |
| jev_pick                  | [STLD](https://www.tradingview.com/chart/?symbol=STLD)   | 2026-11-23    | 2026-11-24   |      211.71   |             14 |          20 | -2.48%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             14 |         120 | -4.90%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       64.5702 |             14 |         120 | +7.79%  |
| early_rally_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-24    | 2026-11-25   |      164.43   |             13 |          20 | +2.21%  |
| early_rally_beaten_down   | [F](https://www.tradingview.com/chart/?symbol=F)         | 2026-11-24    | 2026-11-25   |       11.91   |             13 |          20 | -2.77%  |
| falling_wedge_beaten_down | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             12 |          20 | -6.03%  |
| early_rally_beaten_down   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-11-25    | 2026-11-27   |      352      |             12 |          20 | +0.96%  |
| early_rally_beaten_down   | [JBHT](https://www.tradingview.com/chart/?symbol=JBHT)   | 2026-11-25    | 2026-11-27   |      231.59   |             12 |          20 | -7.06%  |
| early_rally_beaten_down   | [CARR](https://www.tradingview.com/chart/?symbol=CARR)   | 2026-11-25    | 2026-11-27   |       54.57   |             12 |          20 | -7.55%  |
| early_rally_beaten_down   | [MOS](https://www.tradingview.com/chart/?symbol=MOS)     | 2026-11-25    | 2026-11-27   |       20.5414 |             12 |          20 | +1.60%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-25    | 2026-11-27   |       20.3917 |             12 |          20 | -1.23%  |
| jev_pick                  | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             12 |          20 | -6.03%  |
| jev_pick                  | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-25    | 2026-11-27   |      139.45   |             12 |          20 | -2.98%  |
| early_rally_beaten_down   | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-27    | 2026-11-30   |      175.731  |             11 |          20 | -5.48%  |
| early_rally_beaten_down   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-27    | 2026-11-30   |      364.07   |             11 |          20 | +7.70%  |
| early_rally_beaten_down   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-27    | 2026-11-30   |       36.5323 |             11 |          20 | -5.51%  |
| early_rally_beaten_down   | [ARE](https://www.tradingview.com/chart/?symbol=ARE)     | 2026-11-27    | 2026-11-30   |       43      |             11 |          20 | -9.58%  |
| jev_pick                  | [PNR](https://www.tradingview.com/chart/?symbol=PNR)     | 2026-11-27    | 2026-11-30   |       73.67   |             11 |          20 | -8.32%  |
| falling_wedge_beaten_down | [AMAT](https://www.tradingview.com/chart/?symbol=AMAT)   | 2026-11-30    | 2026-12-01   |      339.23   |             10 |          20 | -12.37% |
| falling_wedge_beaten_down | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-30    | 2026-12-01   |      251.4    |             10 |          20 | -7.13%  |
| falling_wedge_beaten_down | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-30    | 2026-12-01   |      149.98   |             10 |          20 | -9.79%  |
| early_rally_beaten_down   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-11-30    | 2026-12-01   |      291.542  |             10 |          20 | -9.78%  |
| early_rally_beaten_down   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-11-30    | 2026-12-01   |      295.062  |             10 |          20 | -9.65%  |
| early_rally_beaten_down   | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-11-30    | 2026-12-01   |       81.16   |             10 |          20 | -3.93%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |              9 |          20 | +2.38%  |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |             10 |         120 | -8.81%  |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |              9 |          20 | -12.91% |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |              9 |          20 | -10.29% |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |              9 |          20 | +2.38%  |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |              9 |          20 | -5.52%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |              9 |          20 | -13.38% |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |              9 |          20 | -10.22% |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |              9 |          20 | -14.17% |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |              9 |          20 | -10.77% |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |              9 |          20 | -8.59%  |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.8    |              9 |          20 | -9.68%  |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |              9 |          20 | -10.02% |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |              9 |          20 | -13.27% |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |              9 |          20 | +17.60% |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |              9 |          20 | +18.94% |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |              9 |          20 | -18.52% |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.84   |              9 |          20 | -2.48%  |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |              9 |          20 | -8.88%  |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |              9 |          20 | +2.49%  |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |              9 |          20 | -5.44%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       79.5579 |              8 |          20 | -1.93%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |              8 |          20 | -8.68%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |              8 |          20 | -13.29% |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |              8 |          20 | -5.07%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |              7 |          60 | -16.03% |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |              7 |          60 | -4.61%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |              7 |          20 | -21.71% |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |              7 |          20 | -5.79%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.5    |              7 |          20 | +2.80%  |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |              7 |          20 | -12.38% |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |              7 |          20 | -7.79%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |              7 |          20 | -6.05%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |              7 |          20 | -3.19%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |              6 |          20 | -8.07%  |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |              6 |          20 | -7.46%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       99.7    |              6 |          20 | -1.51%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |              5 |          20 | +2.48%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |              5 |          20 | +0.84%  |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |              4 |          20 | -3.78%  |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |              4 |          20 | -0.33%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |              4 |          20 | -5.53%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |              4 |          20 | -2.31%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |              4 |          20 | -4.34%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |              4 |          20 | +0.10%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |              4 |          20 | -10.25% |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      104.6    |              4 |          20 | -2.57%  |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |              4 |          20 | -1.98%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |              4 |          20 | -5.83%  |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.57   |              3 |          20 | -0.27%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |              3 |          20 | -1.27%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |              3 |          20 | -3.23%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      739.71   |              3 |          20 | +2.39%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |              3 |          20 | -0.23%  |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      338.4    |              3 |          20 | -3.42%  |
| early_rally_beaten_down   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-11    | 2026-12-14   |       62.22   |              1 |          20 | -4.52%  |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-12-11    | 2026-12-14   |      233      |              1 |          20 | +1.98%  |
| jev_pick                  | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-12-11    | 2026-12-14   |      109.035  |              1 |          20 | -0.29%  |
| jev_pick                  | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-11    | 2026-12-14   |       80.5    |              1 |          20 | -0.99%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-11    | 2026-12-14   |       62.5    |              1 |          20 | -1.65%  |
| jev_pick                  | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-11    | 2026-12-14   |      765.3    |              1 |          20 | -3.35%  |
| jev_pick                  | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-11    | 2026-12-14   |      298.755  |              1 |          20 | +2.34%  |
| jev_pick                  | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-11    | 2026-12-14   |       94.86   |              1 |          20 | -1.21%  |
| jev_pick                  | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-11    | 2026-12-14   |       49.675  |              1 |          20 | -1.80%  |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-11    | 2026-12-14   |      335.705  |              1 |          20 | -2.64%  |
| jev_pick                  | [CEG](https://www.tradingview.com/chart/?symbol=CEG)     | 2026-12-11    | 2026-12-14   |      225.755  |              1 |          20 | +4.41%  |
| jev_pick                  | [OXY](https://www.tradingview.com/chart/?symbol=OXY)     | 2026-12-11    | 2026-12-14   |       50.37   |              1 |          20 | -2.46%  |

---
Systematic screens and a forward test, not investment advice. Survivorship bias applies to all backtests (today's index members); see docs/research*.md for methods and caveats.
