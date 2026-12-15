# AlgoVision daily report - 2026-12-15

Prices through 2026-12-15; 518 of 518 symbols. Every ticker links to its TradingView chart.

**Regime.** The beaten-down basket (equal weight, the 111 stocks that were beaten down 20 bars ago): -4.9% over 20 bars, -7.4% over 10, vs SPY -6.9% over 20 (difference +2.0%). Breadth: 27% of the universe above the 50-day MA (65% 20 bars ago), 37% beaten down (22% 20 bars ago). SPY vs its 50-day MA -7.7%, vs its 200-day MA -6.1%.

**Basket falling.** The beaten-down basket lost -4.9% over the last 20 bars. Every rule in this report buys beaten-down stocks; when the basket itself is falling, their absolute returns fall with it (September 2026: every table lost, about as much as the average beaten-down stock). In the ten-year backtests (docs/research_filters.md) a regime gate did not help: the rules earned more over random entries precisely when the basket was falling and SPY was below its 50-day MA. So this is a description, not a gate: expect lower absolute returns, do not skip the signals.

## 1. Insider buying (SEC Form 4, officers & directors, last 45 days)

Rule tested 2016-2026: purchase >= $100k in a **beaten-down** stock (below 200-day MA, 6-month return < -8%): +10% vs random entry over 60 bars, +15% over 120, hit ~68%, both halves of the decade. Purchases in uptrending stocks showed no edge and are listed in one line for context only.

### Beaten-down stocks (the tested setup)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -0.6% (28 names, hit 46%), +0.9% vs SPY, +1.7% vs the beaten-down basket; verdict: noise so far; to date -3.9% (42 names), +4.0% vs SPY, -1.4% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed | sector                 | last filing   | cluster (2+ insiders/30d)   |   insiders 30d |   buys | total   |   avg price |    last | 6m   | vs MA200   | CEO/CFO   | MACD pre-touch                             | buyers                                                       |
|:-------------------------------------------------------|--------------:|:-----------------------|:--------------|:----------------------------|---------------:|-------:|:--------|------------:|--------:|:-----|:-----------|:----------|:-------------------------------------------|:-------------------------------------------------------------|
| [COHR](https://www.tradingview.com/chart/?symbol=COHR) |            23 | Information Technology | 2026-11-30    | yes                         |              3 |     33 | $53.14M |      198.01 |  251.19 | -34% | -15%       | yes       | above signal                               | ANDERSON JAMES ROBERT; Digirolomo Enrico; PAGLIUCA STEPHEN G |
| [BA](https://www.tradingview.com/chart/?symbol=BA)     |            30 | Industrials            | 2026-11-18    | yes                         |              3 |      3 | $2.01M  |      170.68 |  150.17 | -34% | -27%       |           | 1% · touch >= 167.87 (+11.8%) · gap 30.5%  | Buckley Mortimer J; JOHRI AKHIL; MOLLENKOPF STEVEN M         |
| [BG](https://www.tradingview.com/chart/?symbol=BG)     |            16 | Consumer Staples       | 2026-12-11    | yes                         |              3 |      5 | $1.98M  |       91.39 |   86.28 | -27% | -23%       |           | above signal                               | Isman Adrian; Mahoney Christopher; Zenuk Mark N              |
| [CAT](https://www.tradingview.com/chart/?symbol=CAT)   |            30 | Industrials            | 2026-11-13    | yes                         |              2 |      2 | $0.83M  |      614.09 |  528.5  | -44% | -33%       |           | above signal                               | Fish James C Jr; MacLennan David                             |
| [CRH](https://www.tradingview.com/chart/?symbol=CRH)   |            23 | Materials              | 2026-11-10    | yes                         |              2 |      2 | $0.76M  |       94.87 |   84.53 | -24% | -14%       |           | 1% · touch >= 105.84 (+25.2%) · gap 238.4% | FEARON RICHARD H; Talbot Siobhan                             |
| [ETN](https://www.tradingview.com/chart/?symbol=ETN)   |            20 | Industrials            | 2026-11-30    | yes                         |              2 |      2 | $0.61M  |      310.72 |  306.34 | -24% | -22%       |           | 12% · touch >= 316.91 (+3.5%) · gap 7.0%   | Johnson Gerald; Trabacchin Andrea                            |
| [ALNY](https://www.tradingview.com/chart/?symbol=ALNY) |            23 |                        | 2026-11-12    | yes                         |              2 |      2 | $0.54M  |      154.74 |  166.35 | -41% | -36%       |           | above signal                               | SCHULMAN AMY W; Sigal Charles Elliott                        |
| [WY](https://www.tradingview.com/chart/?symbol=WY)     |            21 | Real Estate            | 2026-12-10    | yes                         |              2 |      2 | $0.51M  |       20.35 |   19.69 | -19% | -12%       |           | 1% · touch >= 21.08 (+7.1%) · gap 890.5%   | BECKWITT RICHARD; Lewis Sara Grootwassink                    |
| [MGM](https://www.tradingview.com/chart/?symbol=MGM)   |            28 | Consumer Discretionary | 2026-11-03    | no                          |              1 |      3 | $51.74M |       29.64 |   32.64 | -32% | -16%       |           | 1% · touch >= 35.57 (+9.0%) · gap 61.4%    | Meister Keith A.                                             |
| [HOOD](https://www.tradingview.com/chart/?symbol=HOOD) |            11 | Financials             | 2026-11-30    | no                          |              1 |      2 | $15.00M |       62.36 |   63.93 | -34% | -29%       |           | above signal                               | Malka Meyer                                                  |
| [INTC](https://www.tradingview.com/chart/?symbol=INTC) |            29 | Information Technology | 2026-11-04    | no                          |              1 |      1 | $9.71M  |       64.73 |   51.32 | -56% | -42%       | yes       | above signal                               | TAN LIP BU                                                   |
| [MELI](https://www.tradingview.com/chart/?symbol=MELI) |             1 |                        | 2026-12-10    | no                          |              1 |      2 | $5.03M  |     1436.53 | 1394.98 | -17% | -19%       |           | above signal                               | Sanders Richard A                                            |
| [AKAM](https://www.tradingview.com/chart/?symbol=AKAM) |            20 | Information Technology | 2026-11-13    | no                          |              1 |      1 | $2.55M  |       85.08 |  108.93 | -18% | -3%        | yes       | above signal                               | LEIGHTON F THOMSON                                           |
| [CVS](https://www.tradingview.com/chart/?symbol=CVS)   |            17 | Health Care            | 2026-11-06    | no                          |              1 |      1 | $2.00M  |       83.89 |   77.87 | -22% | -12%       |           | 2% · touch >= 82.43 (+5.8%) · gap 19.0%    | Shah Prem S                                                  |
| [ROK](https://www.tradingview.com/chart/?symbol=ROK)   |            25 | Industrials            | 2026-11-09    | no                          |              1 |      3 | $1.55M  |      386.36 |  370.62 | -20% | -12%       | yes       | 4% · touch >= 388.02 (+4.7%) · gap 14.0%   | Moret Blake D.                                               |
| [PLD](https://www.tradingview.com/chart/?symbol=PLD)   |            16 | Real Estate            | 2026-11-19    | no                          |              1 |      1 | $0.59M  |      124.97 |  127.22 | -12% | -6%        |           | above signal                               | KELLY ALFRED F JR                                            |
| [BKR](https://www.tradingview.com/chart/?symbol=BKR)   |            28 | Energy                 | 2026-11-05    | no                          |              1 |      1 | $0.53M  |       53.1  |   43.62 | -28% | -25%       |           | 1% · touch >= 46.50 (+6.6%) · gap 13.0%    | RICE JOHN G                                                  |
| [ELV](https://www.tradingview.com/chart/?symbol=ELV)   |             2 | Health Care            | 2026-11-20    | no                          |              1 |      1 | $0.38M  |      383.86 |  356.3  | -10% | -6%        |           | 1% · touch >= 388.08 (+8.9%) · gap 23.2%   | PERU RAMIRO G                                                |
| [CTVA](https://www.tradingview.com/chart/?symbol=CTVA) |            21 | Materials              | 2026-11-16    | no                          |              1 |      1 | $0.30M  |        9.3  |    7.65 | -33% | -35%       | yes       | above signal                               | KISSAM LUTHER C IV                                           |
| [TJX](https://www.tradingview.com/chart/?symbol=TJX)   |            13 | Consumer Discretionary | 2026-11-20    | no                          |              1 |      1 | $0.20M  |      140.03 |  136.29 | -18% | -8%        |           | 13% · touch >= 138.96 (+2.0%) · gap 47.1%  | PINTOFF CRAIG ADAM                                           |
| [ADM](https://www.tradingview.com/chart/?symbol=ADM)   |            26 | Consumer Staples       | 2026-11-09    | no                          |              1 |      1 | $0.20M  |       70.27 |   61.04 | -21% | -19%       |           | 21% · touch >= 61.71 (+1.1%) · gap 7.2%    | McAtee David R II                                            |

### Other stocks with insider purchases (context)

No tested edge (uptrending stocks), one line only: [PLTR](https://www.tradingview.com/chart/?symbol=PLTR) 2026-11-24 $122.25M, [KMI](https://www.tradingview.com/chart/?symbol=KMI) 2026-11-06 $14.99M, [WMB](https://www.tradingview.com/chart/?symbol=WMB) 2026-11-25 $1.63M, [HSIC](https://www.tradingview.com/chart/?symbol=HSIC) 2026-12-04 $0.83M, [CLX](https://www.tradingview.com/chart/?symbol=CLX) 2026-11-05 $0.40M, [SYY](https://www.tradingview.com/chart/?symbol=SYY) 2026-11-05 $0.19M, [ECL](https://www.tradingview.com/chart/?symbol=ECL) 2026-11-12 $0.18M, [URI](https://www.tradingview.com/chart/?symbol=URI) 2026-11-23 $0.15M.

3383 officer/director open-market trades scanned.

## 2. Short-horizon signals

### News-day rule (>=4% gap on >=3x volume in a beaten-down stock, last 5 bars; hold ~60 bars; tested +6-7% vs random)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -2.1% (44 names, hit 39%), +0.5% vs SPY, -2.9% vs the beaten-down basket; verdict: noise so far; to date -5.6% (50 names), +3.3% vs SPY, -3.8% vs the basket; verdict: noise so far.

none

### Falling Wedge in beaten-down stocks (confirmed = closed above the upper line within the last 5 bars; hold ~20 bars; tested +3% vs random). Wedges still forming are on the watch list at the end of this section, not here.

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +2.8% (45 names, hit 69%), +5.3% vs SPY, -1.0% vs the beaten-down basket; verdict: noise so far; to date +1.1% (55 names), +10.8% vs SPY, +0.8% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed |   score | start      | end        | breakout   |   bars since breakout |   level |   stop |   last | 6m   | vs MA200   | volume   | max vol 10d   | MACD pre-touch   | group                            |
|:-------------------------------------------------------|--------------:|--------:|:-----------|:-----------|:-----------|----------------------:|--------:|-------:|-------:|:-----|:-----------|:---------|:--------------|:-----------------|:---------------------------------|
| [ORCL](https://www.tradingview.com/chart/?symbol=ORCL) |             1 |    0.79 | 2026-10-28 | 2026-12-14 | 2026-12-14 |                     1 |   97.75 |  90.23 | 108.32 | -48% | -34%       | 2.3x     | 2.0x          | above signal     | beaten (100%)                    |
| [IRM](https://www.tradingview.com/chart/?symbol=IRM)   |             1 |    0.8  | 2026-10-22 | 2026-12-15 | 2026-12-15 |                     0 |  104.9  | 100.38 | 105.58 | -17% | -9%        | 1.6x     | 1.6x          | touching         | beaten (50%) + wedge forming     |
| [NFLX](https://www.tradingview.com/chart/?symbol=NFLX) |             5 |    0.67 | 2026-09-03 | 2026-12-09 | 2026-12-09 |                     4 |   59.12 |  53.09 |  58.57 | -27% | -24%       | 0.7x     | 1.2x          | above signal     | not beaten (36%) + wedge forming |

Order: names whose peer group is beaten down too first (the one condition that separated in the ten-year backtest and in every review of the forward test so far, docs/research_groups.md), then the table's usual order. A display order, not a filter. Within that, deepest decline first: in the ten-year backtests a decline of more than 40% from the 52-week high added +5-6% excess over random entries at 20 bars, and the detector *score* predicted nothing (the highest tercile did worst in both halves of the decade), so the score is shown but not used for the order (docs/research_filters.md).

*group*: the stock's peer group as one equal-weight basket, beaten down or not (in brackets the share of the other members that are beaten down), and "+ wedge" when the basket itself is in a falling wedge. Signals where most of the group was beaten down too earned +1.2% (train) / +1.9% (test) more over 20 bars, positive in all 6 years tested, not confirmed at 60 bars (docs/research_groups.md); moderate evidence, context not a filter.

*volume*: the breakout day's volume vs the prior 20-day average; *max vol 10d*: the largest volume day of the last 10 bars vs the prior 60-day average. Ten-year backtest (docs/research_volume.md): a loud breakout day is not a better one (the quietest breakouts did best in the first half of the decade, flat in the second); a 3-5x climax day within the 10 bars before the breakout added +0.5-0.8% at 20 bars in both periods, the only volume condition that passed, and days above 5x did worst in both periods. Context, not a filter or a rank.

One-rule file in Hebrew with the full technical analysis of every wedge (confirmed and forming), why the stock fell and the brief, each table row linked to its section: `wedge_2026-12-15.md` (https://github.com/OrenRachamim/AlgoVision/blob/claude/stock-pattern-detection-b94x35/journal/wedge_2026-12-15.md).

### Early rally in beaten-down stocks (a turn rule fired in the last 3 bars; hold ~20 bars; tested +2-3% net, hit ~58-61%, +3.5-4% vs random entry, about 0 vs SPY at 20 bars)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +4.3% (127 names, hit 73%), +8.1% vs SPY, -0.3% vs the beaten-down basket; verdict: noise so far; to date -0.7% (170 names), +8.7% vs SPY, +0.4% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed | rules       |   rules fired | signal_date   |   bars_ago | signal day   | 10d    | 6m     | from 52w high   | vs MA50   | vs MA200   | volume   |   last | MACD pre-touch   | group                            | sector                 |
|:-------------------------------------------------------|--------------:|:------------|--------------:|:--------------|-----------:|:-------------|:-------|:-------|:----------------|:----------|:-----------|:---------|-------:|:-----------------|:---------------------------------|:-----------------------|
| [RKLB](https://www.tradingview.com/chart/?symbol=RKLB) |            13 | ma50_cross  |             1 | 2026-12-15    |          0 | +0.2%        | -2.0%  | -45.5% | -62.0%          | +0.6%     | -25.4%     | 1.3x     |  57.02 | above signal     | beaten (100%)                    |                        |
| [WDC](https://www.tradingview.com/chart/?symbol=WDC)   |             8 | rsi_turn    |             1 | 2026-12-14    |          1 | +3.8%        | -1.9%  | -51.7% | -57.7%          | -5.0%     | -25.6%     | 1.1x     | 313.16 | above signal     | beaten (88%)                     | Information Technology |
| [IBKR](https://www.tradingview.com/chart/?symbol=IBKR) |             8 | rsi_turn    |             1 | 2026-12-14    |          1 | +1.1%        | -1.2%  | -15.7% | -20.4%          | -2.4%     | -6.2%      | 1.2x     |  75.14 | above signal     | beaten (100%)                    | Financials             |
| [KEYS](https://www.tradingview.com/chart/?symbol=KEYS) |             5 | rsi_turn    |             1 | 2026-12-14    |          1 | +2.5%        | +5.6%  | -15.0% | -21.8%          | -3.0%     | -6.5%      | 1.4x     | 302.61 | above signal     | beaten (88%)                     | Information Technology |
| [COHR](https://www.tradingview.com/chart/?symbol=COHR) |            11 | ma50_cross  |             1 | 2026-12-11    |          2 | +7.0%        | +14.3% | -33.6% | -40.1%          | +6.7%     | -13.8%     | 0.9x     | 251.19 | above signal     | beaten (88%)                     | Information Technology |
| [MU](https://www.tradingview.com/chart/?symbol=MU)     |             6 | rsi_turn    |             1 | 2026-12-11    |          2 | +6.6%        | +17.0% | -22.9% | -37.6%          | -7.6%     | -4.5%      | 1.2x     | 743.26 | above signal     | beaten (88%)                     | Information Technology |
| [DDOG](https://www.tradingview.com/chart/?symbol=DDOG) |             5 | rsi_turn    |             1 | 2026-12-15    |          0 | +6.3%        | +1.2%  | -19.1% | -36.2%          | -12.4%    | -9.8%      | 1.2x     | 187.03 | above signal     | not beaten (0%)                  | Information Technology |
| [NFLX](https://www.tradingview.com/chart/?symbol=NFLX) |             3 | rsi_turn    |             1 | 2026-12-11    |          2 | +3.2%        | +1.6%  | -23.0% | -42.6%          | -3.0%     | -21.2%     | 1.6x     |  58.57 | above signal     | not beaten (36%) + wedge forming | Communication Services |
| [HWM](https://www.tradingview.com/chart/?symbol=HWM)   |            23 | higher_high |             1 | 2026-12-11    |          2 | +5.5%        | +7.8%  | -11.4% | -19.9%          | +8.1%     | -5.1%      | 1.3x     | 235.12 | above signal     | not beaten (0%)                  | Industrials            |

Order: names whose peer group is beaten down too first (the one condition that separated in the ten-year backtest and in every review of the forward test so far, docs/research_groups.md), then the table's usual order. A display order, not a filter.

*rules*: `ma50_cross` = close back above the 50-day MA after >= 15 of 20 bars below it; `golden_20_50` = 20-day MA crosses above the 50-day; `higher_high` = first close above the swing high after a higher low (Dow turn); `thrust` = +8% in 10 bars from the 60-bar low after a flat or negative 6 months; `rsi_turn` = RSI(14) back above 50 after < 35. Tested 2016-2026 on beaten-down stocks only (below the 200-day MA, 6-month return < -8%), one entry per stock per 30 days, entry at the next open, 10 bps cost: 20 bars +2.7% (train) / +2.2% (test), hit 61% / 58%, +4.0% / +3.5% over random entries in the same stocks (t 19 / 13), positive in all 10 years, but only +0.6% / 0.0% over the SPY at 20 bars and +0.8% / -0.4% at 60 (the rule times the stock's own turn, it does not beat the index). Only the deepest declines beat the SPY (6m < -30%: +6.1% / +4.5% net at 20 bars, +2.5% / +2.1% over the SPY); two or more rules within a week helps a little. The journal logs the day-0 rows as `early_rally_beaten_down` (docs/research_rally.md).

*volume*: the signal day's volume vs the prior 20-day average. Ten-year backtest (docs/research_volume.md): a loud turn is not a better one (signal-day volume above 1.5x: -1.4% train / 0.0% test vs the quiet turns; a 5-day volume expansion into the turn hurt at 20 bars in both periods; a day above 5x the 60-day average within the last 10 bars was the worst bucket in both periods, hit 46-47%). Shown as context only.

### Crossed above the 200-day MA after a long run below it (close above the line after >= 120 bars at or below it, last 3 bars; no tested edge: runs of 120+ bars, 20 bars: +1.1% / +1.2% raw, +0.1% / +0.9% vs random entries in the same stock, +0.7% / +0.1% vs SPY, hit 54% / 52% (train / test, n 446 / 361))

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars -4.1% (16 names, hit 44%), +0.4% vs SPY, -3.6% vs the beaten-down basket; verdict: too early; to date -7.4% (21 names), +1.2% vs SPY, -2.8% vs the basket; verdict: noise so far.

none

### Watch list: falling wedges still forming (not a signal; the signal is the close above the upper line)

**Forward test so far** (the ledger of the reports themselves; the fair benchmark is the beaten-down basket): at 20 bars +1.0% (107 names, hit 53%), +1.6% vs SPY, -0.7% vs the beaten-down basket; verdict: noise so far; to date -1.1% (133 names), +7.9% vs SPY, -1.4% vs the basket; verdict: noise so far.

| symbol                                                 |   days listed |   score | start      | end        |   level |    stop |    last | 6m   | vs MA200   | volume   | max vol 10d   | MACD pre-touch                             | group                            |
|:-------------------------------------------------------|--------------:|--------:|:-----------|:-----------|--------:|--------:|--------:|:-----|:-----------|:---------|:--------------|:-------------------------------------------|:---------------------------------|
| [OXY](https://www.tradingview.com/chart/?symbol=OXY)   |             3 |    0.61 | 2026-09-29 | 2026-12-15 |   53.48 |   49.37 |   47.85 | -10% | -16%       | 1.1x     | 1.4x          | 1% · touch >= 55.85 (+16.7%) · gap 35.4%   | not beaten (40%) + wedge forming |
| [FANG](https://www.tradingview.com/chart/?symbol=FANG) |             2 |    0.63 | 2026-10-07 | 2026-12-15 |  184.5  |  161.68 |  162.85 | -12% | -14%       | 1.0x     | 2.0x          | 1% · touch >= 186.58 (+14.6%) · gap 47.6%  | not beaten (40%) + wedge forming |
| [STT](https://www.tradingview.com/chart/?symbol=STT)   |             1 |    0.64 | 2026-07-29 | 2026-12-15 |  165.43 |  147.76 |  149.22 | -12% | -9%        | 1.2x     | 1.1x          | 1% · touch >= 165.46 (+10.9%) · gap 36.3%  | beaten (88%)                     |
| [AXP](https://www.tradingview.com/chart/?symbol=AXP)   |             1 |    0.6  | 2026-10-23 | 2026-12-15 |  311.04 |  289.92 |  289.59 | -15% | -9%        | 1.5x     | 1.4x          | 1% · touch >= 323.71 (+11.8%) · gap 72.7%  | beaten (100%)                    |
| [HUBB](https://www.tradingview.com/chart/?symbol=HUBB) |            22 |    0.75 | 2026-05-21 | 2026-12-15 |  456.32 |  401.84 |  411.92 | -18% | -13%       | 0.7x     | 1.0x          | 1% · touch >= 445.42 (+8.1%) · gap 69.2%   | beaten (60%)                     |
| [ADM](https://www.tradingview.com/chart/?symbol=ADM)   |             9 |    0.74 | 2026-10-15 | 2026-12-15 |   64.17 |   60.52 |   61.04 | -21% | -19%       | 1.0x     | 1.5x          | 21% · touch >= 61.71 (+1.1%) · gap 7.2%    | beaten (33%)                     |
| [BAC](https://www.tradingview.com/chart/?symbol=BAC)   |             9 |    0.77 | 2026-09-11 | 2026-12-15 |   46.33 |   43.64 |   44.21 | -21% | -18%       | 1.4x     | 1.6x          | 1% · touch >= 46.93 (+6.2%) · gap 19.6%    | beaten (88%)                     |
| [APO](https://www.tradingview.com/chart/?symbol=APO)   |             1 |    0.62 | 2026-08-14 | 2026-12-15 |  122.45 |  106.88 |  105.93 | -23% | -12%       | 1.6x     | 1.7x          | 1% · touch >= 133.99 (+26.5%) · gap 319.2% | beaten (67%)                     |
| [MS](https://www.tradingview.com/chart/?symbol=MS)     |             4 |    0.65 | 2026-10-14 | 2026-12-15 |  167.76 |  157.7  |  158.24 | -28% | -18%       | 1.0x     | 1.2x          | 1% · touch >= 167.79 (+6.0%) · gap 17.4%   | beaten (88%)                     |
| [SMCI](https://www.tradingview.com/chart/?symbol=SMCI) |             4 |    0.62 | 2026-10-28 | 2026-12-15 |   23.09 |   18.9  |   21.09 | -28% | -33%       | 0.6x     | 1.2x          | above signal                               | beaten (100%)                    |
| [ASML](https://www.tradingview.com/chart/?symbol=ASML) |             9 |    0.7  | 2026-10-29 | 2026-12-15 | 1299.83 | 1209.77 | 1271.99 | -29% | -20%       | 0.6x     | 1.4x          | above signal                               | beaten (88%)                     |
| [CARR](https://www.tradingview.com/chart/?symbol=CARR) |            23 |    0.75 | 2026-05-21 | 2026-12-15 |   54.07 |   48.43 |   49.28 | -30% | -18%       | 1.1x     | 3.1x          | 1% · touch >= 56.55 (+14.8%) · gap 103.2%  | not beaten (38%)                 |
| [BA](https://www.tradingview.com/chart/?symbol=BA)     |             7 |    0.61 | 2026-07-21 | 2026-12-15 |  168    |  149.45 |  150.17 | -34% | -27%       | 1.4x     | 2.1x          | 1% · touch >= 167.87 (+11.8%) · gap 30.5%  | beaten (100%)                    |
| [AMAT](https://www.tradingview.com/chart/?symbol=AMAT) |             7 |    0.69 | 2026-10-29 | 2026-12-15 |  326.13 |  285.37 |  290.13 | -49% | -35%       | 0.7x     | 1.2x          | touching                                   | beaten (88%)                     |
| [CEG](https://www.tradingview.com/chart/?symbol=CEG)   |             3 |    0.73 | 2026-09-30 | 2026-12-15 |  262.78 |  223.82 |  242.28 | -9%  | -11%       | 1.2x     | 1.8x          | 58% · touch >= 240.82 (-0.6%) · gap 13.0%  | beaten (100%)                    |

In the first five weeks of the forward test the forming wedges lost about 6% over 20 bars (hit 11%), the confirmed ones did not; a stock inside a falling wedge is a stock still falling. The journal logs a wedge only on its breakout day.

*days listed*: reports (of the last 30) in which the name sat in that table, today included. In the first five weeks the names listed 4-7 days did worst; a fresh listing was better than a stale one.

*MACD pre-touch*: will the daily MACD line (12/26) reach its signal line (9) at the next close, while the lines are still apart today (gap above 5% of |signal|)? The cell shows the probability, the close above which the lines touch tomorrow and the move it needs from the last close (negative = they touch even on a drop that size), and today's gap; bold when the probability is 70% or more; "touching" / "above signal" when there is nothing to forecast. Calibration from the AdaptiveMACD project (fitted on 2.2M US stock-days; 2015-2026 out of sample, at >= 70% about 82% of the flagged stocks touched or crossed the next day). It predicts the movement of the indicator lines, not the price direction, and has no tested link to returns here: context, not a filter or a rank. Computed on split-adjusted, dividend-unadjusted closes fetched for this purpose (a `~` marks a name computed from the dividend-adjusted cache only).

## 3. Stock briefs (one per name in the tables above)

### Checklist: the names passing the most checks today

Not a new composite score: every column is one condition that can be checked on its own, and 'What has worked so far' and docs/research_filters.md say what each one did. A row needs a tested signal table today (news-day, confirmed wedge, insider buys in a beaten-down stock, early rally) and no warning flag (Z, S, T); then: a deep decline (D, more than 40% below the 52-week high: the strongest positive condition in the ten-year backtests), the peer group beaten down too (the one condition that separated both in the ten-year backtest and in every review of the forward test so far; it replaced 'market-wide among the causes', noise or worse in every review), and the read 'signs of a bottom' (five weeks only). Sorted by checks passed, then by read score; at most 10 names.

**Basket falling:** the beaten-down basket fell over the last 20 bars (see the regime line at the top); this applies to every name here. In the ten-year backtests the rules earned more over random entries when the basket was falling, so this is a description, not a gate.

No name passes the first two checks today (a signal table and no warning flag).

### Summary table

Full briefs (price context, why it fell, investor concerns and sentiment, analysts, last report, fundamentals) for 0 stocks in `briefs_2026-12-15.md`. The *read* column is a rule-based score over listed signals (signs of a bottom / undecided / still falling), not a forecast. *Why fell* names the evidence found around the largest down days (headlines naming the company, rating cuts, market-wide days) or says "not found"; nothing is inferred. *Vs peers 20d* is the stock's 20-day return relative to its peer group (the stocks most correlated with it after removing the market, from prices) and its z-score against the last year; below -2 means an unusual drop versus peers.

*Flags* (Z, S, T are warnings from the look-back of the first five weeks, context not a filter; D is a plus confirmed by the ten-year backtests; two or more warnings are bold): **Z** = warning: z vs peers below -1 (an unusual drop against the peer group; such names fell a further 5-7 points in 5-10 bars in the first five weeks; the sector proxy over ten years was noise); **S** = warning: negative sentiment read (five weeks only, not backtestable); **T** = warning: analysts' target more than 50% above the price, targets not yet cut (five weeks only); **D** = plus: more than 40% below the 52-week high. In the ten-year backtests the strongest positive condition of all three rules (+4-6% excess over random entries at 20 bars, positive in nearly every year, docs/research_filters.md); in the five weeks those names fell further.

**The read 'signs of a bottom' in the forward test**: against the other reads, -4.9% vs the beaten-down basket at 20 bars (n 72/118; verdict: better without it), -5.6% to date (n 89/133; verdict: better without it). The names read as 'signs of a bottom' have done worse than the rest so far; the read stays context, not a filter.

none

*MACD pre-touch*: will the daily MACD line (12/26) reach its signal line (9) at the next close, while the lines are still apart today (gap above 5% of |signal|)? The cell shows the probability, the close above which the lines touch tomorrow and the move it needs from the last close (negative = they touch even on a drop that size), and today's gap; bold when the probability is 70% or more; "touching" / "above signal" when there is nothing to forecast. Calibration from the AdaptiveMACD project (fitted on 2.2M US stock-days; 2015-2026 out of sample, at >= 70% about 82% of the flagged stocks touched or crossed the next day). It predicts the movement of the indicator lines, not the price direction, and has no tested link to returns here: context, not a filter or a rank. Computed on split-adjusted, dividend-unadjusted closes fetched for this purpose (a `~` marks a name computed from the dividend-adjusted cache only).

### Model decisions (Jev), a forward test

skipped (no OpenRouter API key, or the model was unreachable)

## 4. What has worked so far (every name the reports listed)

Every (table, symbol) pair measured from its first appearance in the dated reports (2026-09-05 to 2026-12-14, 70 reports): entry at the next open, return after 5, 10 and 20 bars and to the latest close, against SPY and against the beaten-down basket of the same day (the fair benchmark for a rule that only buys beaten-down stocks: a positive 'vs basket' means the filter picked better than the average beaten-down stock). Flags: Z = z vs peers below -1, S = negative sentiment, T = target upside above 50% (warnings), D = more than 40% below the 52-week high (a plus in the ten-year backtests, docs/research_filters.md). A ledger of the reports themselves, not a backtest: a few weeks, one regime, overlapping windows; small n in the cuts. 'Hit' = share of names with a positive return.

| group | n | 10 bars | hit 10 | vs basket 10 | n20 | 20 bars | hit 20 | vs SPY 20 | vs basket 20 | to date | hit | vs SPY | vs basket |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **by table** | | | | | | | | | | | | | |
| news-day | 50 | -2.5% | 35% | -1.8% | 44 | -2.1% | 39% | +0.5% | -2.9% | -5.6% | 38% | +3.3% | -3.8% |
| falling wedge (confirmed) | 55 | +1.1% | 51% | +0.2% | 45 | +2.8% | 69% | +5.3% | -1.0% | +1.1% | 51% | +10.8% | +0.8% |
| falling wedge, forming (watch list) | 133 | -0.4% | 45% | -0.1% | 107 | +1.0% | 53% | +1.6% | -0.7% | -1.1% | 43% | +7.9% | -1.4% |
| insider buys, beaten-down | 42 | -0.6% | 33% | +0.9% | 28 | -0.6% | 46% | +0.9% | +1.7% | -3.9% | 29% | +4.0% | -1.4% |
| insider buys, other | 26 | -2.7% | 19% | +0.5% | 26 | -1.7% | 27% | -2.9% | +1.2% | -10.0% | 35% | +0.2% | -10.1% |
| early rally | 170 | +3.0% | 69% | +1.1% | 127 | +4.3% | 73% | +8.1% | -0.3% | -0.7% | 49% | +8.7% | +0.4% |
| growth screen (retired) | 22 | -1.8% | 36% | +2.1% | 22 | -3.4% | 36% | -5.2% | +1.5% | -20.9% | 5% | -11.0% | -20.4% |
| **briefs** | | | | | | | | | | | | | |
| all briefs | 222 | +0.3% | 50% | +0.1% | 190 | +3.1% | 70% | +5.0% | -0.2% | -1.2% | 49% | +8.2% | -1.9% |
| **by number of flags** | | | | | | | | | | | | | |
| no warning flag | 108 | +0.7% | 52% | +0.0% | 94 | +3.7% | 78% | +5.4% | -0.1% | +0.0% | 52% | +9.6% | -1.6% |
| one warning flag | 95 | +0.5% | 52% | +0.7% | 80 | +4.1% | 70% | +6.1% | +1.2% | +0.1% | 48% | +9.2% | +0.0% |
| two or more warning flags | 19 | -2.9% | 31% | -2.8% | 16 | -5.4% | 25% | -3.3% | -7.7% | -14.1% | 32% | -5.0% | -13.8% |
| **by flag** | | | | | | | | | | | | | |
| Z: z vs peers below -1 (yes) | 43 | -0.3% | 51% | -0.7% | 37 | -0.9% | 46% | +1.4% | -4.0% | -8.4% | 33% | +0.8% | -7.9% |
| Z: z vs peers below -1 (no) | 179 | +0.5% | 50% | +0.3% | 153 | +4.1% | 76% | +5.8% | +0.7% | +0.6% | 53% | +9.9% | -0.5% |
| D: more than 40% below the 52-week high (a plus over ten years) (yes) | 47 | -0.6% | 37% | -0.5% | 39 | +2.6% | 59% | +4.9% | +0.2% | -4.5% | 40% | +4.4% | -4.3% |
| D: more than 40% below the 52-week high (a plus over ten years) (no) | 175 | +0.6% | 54% | +0.3% | 151 | +3.2% | 73% | +5.0% | -0.3% | -0.2% | 51% | +9.2% | -1.3% |
| S: negative sentiment (yes) | 61 | -0.1% | 43% | +0.0% | 55 | +2.3% | 64% | +4.0% | -0.9% | -1.4% | 54% | +8.4% | -2.6% |
| S: negative sentiment (no) | 161 | +0.5% | 53% | +0.2% | 135 | +3.4% | 73% | +5.4% | +0.1% | -1.1% | 47% | +8.1% | -1.7% |
| T: target upside above 50% (yes) | 35 | -1.6% | 40% | -0.6% | 26 | +0.2% | 50% | +2.3% | -1.5% | -7.0% | 34% | +1.1% | -5.8% |
| T: target upside above 50% (no) | 187 | +0.7% | 52% | +0.2% | 164 | +3.6% | 73% | +5.4% | +0.0% | -0.1% | 51% | +9.5% | -1.2% |
| **by read** | | | | | | | | | | | | | |
| read: signs of a bottom | 89 | -1.7% | 45% | -1.5% | 72 | -0.5% | 56% | +1.7% | -3.2% | -4.9% | 40% | +4.0% | -5.3% |
| read: undecided | 117 | +1.3% | 51% | +1.0% | 104 | +4.7% | 78% | +6.2% | +1.0% | +1.3% | 54% | +10.8% | -0.0% |
| read: still falling | 16 | +4.2% | 75% | +2.9% | 14 | +9.4% | 86% | +12.7% | +6.5% | +2.2% | 56% | +11.9% | +2.7% |
| **by cause of the decline** | | | | | | | | | | | | | |
| 'market-wide' among the causes (yes) | 103 | +0.2% | 55% | +0.1% | 77 | +1.6% | 57% | +4.1% | -1.1% | -3.9% | 38% | +4.5% | -3.3% |
| 'market-wide' among the causes (no) | 119 | +0.5% | 47% | +0.1% | 113 | +4.1% | 79% | +5.6% | +0.5% | +1.3% | 58% | +11.4% | -0.8% |
| **by days listed** | | | | | | | | | | | | | |
| listed 1 day | 32 | +2.0% | 62% | +1.1% | 23 | +4.6% | 74% | +5.6% | +1.2% | -0.0% | 47% | +8.3% | -1.1% |
| listed 2-3 days | 91 | +1.5% | 59% | +0.8% | 61 | +2.6% | 66% | +4.9% | -0.3% | -3.0% | 37% | +5.6% | -1.8% |
| listed 4-7 days | 166 | -0.3% | 51% | -0.6% | 130 | +1.3% | 60% | +3.6% | -1.3% | -2.3% | 43% | +6.7% | -1.6% |
| listed 8+ days | 209 | +0.4% | 43% | +0.8% | 185 | +0.6% | 49% | +2.2% | -0.1% | -3.4% | 43% | +6.3% | -2.7% |
| **by Jev** | | | | | | | | | | | | | |
| Jev: buy | 70 | -0.1% | 58% | -1.3% | 54 | +0.6% | 54% | +4.1% | -2.6% | -4.4% | 37% | +4.1% | -3.6% |
| Jev: watch | 126 | +4.7% | 80% | +1.9% | 109 | +6.1% | 75% | +9.5% | +1.7% | +0.7% | 52% | +10.3% | +0.3% |
| Jev: skip | 7 | +5.9% | 71% | +2.9% | 7 | +3.1% | 57% | +9.3% | +1.1% | -6.9% | 43% | +3.4% | -8.0% |
| Jev: P(buy) >= 0.6 (logged as jev_pick) | 50 | +0.1% | 57% | -1.2% | 37 | +2.3% | 51% | +5.8% | -0.7% | -3.0% | 40% | +5.3% | -2.2% |
| Jev: P(buy) < 0.2 | 87 | +5.3% | 82% | +2.3% | 77 | +5.7% | 71% | +9.6% | +1.7% | -0.3% | 49% | +9.4% | -0.7% |

## 5. Forward test (journal)

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      192 |      129 | +1.48% | 57%   | +5.80%   | +0.26%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       47 |       37 | +1.20% | 54%   | +4.23%   | -1.10%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       25 |        0 | -2.37% | 40%   | +5.16%   | +1.44%             |
| jev_pick                  | untested (forward test only)                     |      100 |       64 | -0.61% | 39%   | +3.03%   | -0.72%             |
| jev_skip                  | untested; a fall is the success case             |       17 |       16 | +0.85% | 59%   | +4.79%   | +0.84%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       56 |        7 | -6.21% | 34%   | +1.98%   | -4.84%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 192, closed: 129, open: 63
- closed trades: mean +4.35%, median +5.76%, hit 73%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean -4.38%, hit 25%
- SPY over the same holding periods: mean -4.31% (excess +5.80%)
- beaten-down basket over the same holding periods: mean +1.22% (excess +0.26%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 47, closed: 37, open: 10
- closed trades: mean +1.83%, median +3.28%, hit 59%, best +15.9%, worst -22.2%
- open trades mark-to-market: mean -1.38%, hit 33%
- SPY over the same holding periods: mean -3.03% (excess +4.23%)
- beaten-down basket over the same holding periods: mean +2.30% (excess -1.10%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 25, closed: 0, open: 25
- open trades mark-to-market: mean -2.37%, hit 40%
- SPY over the same holding periods: mean -7.53% (excess +5.16%)
- beaten-down basket over the same holding periods: mean -3.81% (excess +1.44%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 100, closed: 64, open: 36
- closed trades: mean +0.73%, median -0.59%, hit 48%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean -2.98%, hit 22%
- SPY over the same holding periods: mean -3.64% (excess +3.03%)
- beaten-down basket over the same holding periods: mean +0.11% (excess -0.72%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 17, closed: 16, open: 1
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -7.66%, hit 0%
- SPY over the same holding periods: mean -3.93% (excess +4.79%)
- beaten-down basket over the same holding periods: mean +0.01% (excess +0.84%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 56, closed: 7, open: 49
- closed trades: mean -3.33%, median -1.99%, hit 43%, best +12.5%, worst -24.5%
- open trades mark-to-market: mean -6.62%, hit 33%
- SPY over the same holding periods: mean -8.19% (excess +1.98%)
- beaten-down basket over the same holding periods: mean -1.37% (excess -4.84%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             69 |         120 | +22.23% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             64 |         120 | +7.09%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             67 |         120 | -21.07% |
| newsday                   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-09-24    | 2026-09-25   |       33.99   |             57 |          60 | -3.97%  |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-09-29    | 2026-09-30   |      602.02   |             54 |          60 | +1.32%  |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-10-01    | 2026-10-02   |       12.3087 |             52 |          60 | -37.85% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-10-01    | 2026-10-02   |      614      |             52 |          60 | -0.66%  |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-10-02    | 2026-10-05   |       33.4377 |             51 |          60 | +1.08%  |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.22   |             50 |          60 | -2.77%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             46 |          60 | +4.92%  |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             46 |          60 | +0.18%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             43 |          60 | -32.87% |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             42 |          60 | -36.74% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             41 |         120 | +6.08%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             36 |          60 | -5.95%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             35 |          60 | -18.10% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             34 |          60 | +1.99%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             34 |          60 | -7.04%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             33 |          60 | +8.19%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             33 |          60 | +9.18%  |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             33 |          60 | -29.27% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             33 |          60 | +8.67%  |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             32 |          60 | -3.68%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             32 |          60 | -6.53%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             32 |          60 | -7.35%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             32 |          60 | -5.56%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             31 |          60 | +4.18%  |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             31 |          60 | -21.53% |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             32 |         120 | +0.76%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             28 |          60 | +23.22% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.3258 |             28 |          60 | -21.40% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.86   |             28 |          60 | +10.75% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             28 |          60 | -3.73%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             28 |          60 | -31.88% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             29 |         120 | -15.16% |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             29 |         120 | +1.21%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             29 |         120 | -13.28% |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             27 |          60 | -26.75% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             27 |          60 | +7.75%  |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             27 |          60 | +21.52% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             27 |          60 | -8.98%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             27 |          60 | -9.56%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      106.03   |             27 |          60 | -0.42%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             27 |          60 | -3.97%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             27 |          60 | -13.50% |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             28 |         120 | -9.18%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             26 |          60 | +22.76% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             27 |         120 | -5.71%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             27 |         120 | -8.59%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             25 |          60 | -2.55%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             25 |          60 | -31.36% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             25 |         120 | -5.11%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             25 |         120 | -11.81% |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             22 |          60 | -29.72% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             22 |          60 | -15.51% |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             22 |         120 | +9.33%  |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             22 |         120 | +4.51%  |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             21 |         120 | +27.94% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             19 |          60 | -3.81%  |
| falling_wedge_beaten_down | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-17    | 2026-11-18   |       85.44   |             19 |          20 | +27.49% |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             21 |         120 | -5.37%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             20 |         120 | -16.78% |
| early_rally_beaten_down   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      136.496  |             19 |          20 | -0.12%  |
| jev_pick                  | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-11-17    | 2026-11-18   |      348.71   |             19 |          20 | +0.36%  |
| jev_pick                  | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      136.496  |             19 |          20 | -0.12%  |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             18 |          60 | -3.28%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             19 |         120 | -9.27%  |
| early_rally_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-18    | 2026-11-19   |      230.5    |             18 |          20 | +8.98%  |
| early_rally_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-18    | 2026-11-19   |       93.34   |             18 |          20 | +16.70% |
| early_rally_beaten_down   | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |             18 |          20 | -2.83%  |
| jev_pick                  | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |             18 |          20 | -2.83%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             17 |          60 | +0.41%  |
| early_rally_beaten_down   | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-19    | 2026-11-20   |      286.858  |             17 |          20 | +9.17%  |
| early_rally_beaten_down   | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-19    | 2026-11-20   |      505.18   |             17 |          20 | +1.09%  |
| jev_pick                  | [SNPS](https://www.tradingview.com/chart/?symbol=SNPS)   | 2026-11-19    | 2026-11-20   |      425      |             17 |          20 | +5.23%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             16 |          60 | -0.37%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      123.65   |             17 |         120 | +2.89%  |
| early_rally_beaten_down   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-11-20    | 2026-11-23   |       22.06   |             16 |          20 | +1.09%  |
| jev_pick                  | [KMI](https://www.tradingview.com/chart/?symbol=KMI)     | 2026-11-20    | 2026-11-23   |       30.71   |             16 |          20 | +0.42%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-20    | 2026-11-23   |      387.33   |             16 |          20 | -4.31%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-20    | 2026-11-23   |      125      |             16 |          20 | +1.78%  |
| jev_pick                  | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-20    | 2026-11-23   |      303.419  |             16 |          20 | +3.21%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-20    | 2026-11-23   |      553      |             16 |          20 | -7.65%  |
| jev_pick                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-20    | 2026-11-23   |      246.81   |             16 |          20 | -3.75%  |
| jev_pick                  | [TT](https://www.tradingview.com/chart/?symbol=TT)       | 2026-11-20    | 2026-11-23   |      407.032  |             16 |          20 | -4.36%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-20    | 2026-11-23   |      183.02   |             16 |          20 | -14.52% |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             15 |          60 | +0.27%  |
| falling_wedge_beaten_down | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-23    | 2026-11-24   |      169.09   |             15 |          20 | -7.48%  |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             16 |         120 | -3.19%  |
| early_rally_beaten_down   | [APO](https://www.tradingview.com/chart/?symbol=APO)     | 2026-11-23    | 2026-11-24   |      116.18   |             15 |          20 | -8.82%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-23    | 2026-11-24   |      139.38   |             15 |          20 | -2.22%  |
| jev_pick                  | [STLD](https://www.tradingview.com/chart/?symbol=STLD)   | 2026-11-23    | 2026-11-24   |      211.71   |             15 |          20 | -2.89%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             15 |         120 | -6.01%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       64.5702 |             15 |         120 | +5.54%  |
| early_rally_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-24    | 2026-11-25   |      164.43   |             14 |          20 | +1.17%  |
| early_rally_beaten_down   | [F](https://www.tradingview.com/chart/?symbol=F)         | 2026-11-24    | 2026-11-25   |       11.91   |             14 |          20 | -4.53%  |
| falling_wedge_beaten_down | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             13 |          20 | -7.60%  |
| early_rally_beaten_down   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-11-25    | 2026-11-27   |      352      |             13 |          20 | -0.11%  |
| early_rally_beaten_down   | [JBHT](https://www.tradingview.com/chart/?symbol=JBHT)   | 2026-11-25    | 2026-11-27   |      231.59   |             13 |          20 | -8.83%  |
| early_rally_beaten_down   | [CARR](https://www.tradingview.com/chart/?symbol=CARR)   | 2026-11-25    | 2026-11-27   |       54.57   |             13 |          20 | -9.69%  |
| early_rally_beaten_down   | [MOS](https://www.tradingview.com/chart/?symbol=MOS)     | 2026-11-25    | 2026-11-27   |       20.5414 |             13 |          20 | +1.45%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-25    | 2026-11-27   |       20.3917 |             13 |          20 | -3.44%  |
| jev_pick                  | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             13 |          20 | -7.60%  |
| jev_pick                  | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-25    | 2026-11-27   |      139.45   |             13 |          20 | -4.83%  |
| early_rally_beaten_down   | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-27    | 2026-11-30   |      175.731  |             12 |          20 | -7.06%  |
| early_rally_beaten_down   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-27    | 2026-11-30   |      364.07   |             12 |          20 | +7.66%  |
| early_rally_beaten_down   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-27    | 2026-11-30   |       36.5323 |             12 |          20 | -7.48%  |
| early_rally_beaten_down   | [ARE](https://www.tradingview.com/chart/?symbol=ARE)     | 2026-11-27    | 2026-11-30   |       43      |             12 |          20 | -8.49%  |
| jev_pick                  | [PNR](https://www.tradingview.com/chart/?symbol=PNR)     | 2026-11-27    | 2026-11-30   |       73.67   |             12 |          20 | -11.33% |
| falling_wedge_beaten_down | [AMAT](https://www.tradingview.com/chart/?symbol=AMAT)   | 2026-11-30    | 2026-12-01   |      339.23   |             11 |          20 | -14.47% |
| falling_wedge_beaten_down | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-30    | 2026-12-01   |      251.4    |             11 |          20 | -5.51%  |
| falling_wedge_beaten_down | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-30    | 2026-12-01   |      149.98   |             11 |          20 | -11.51% |
| early_rally_beaten_down   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-11-30    | 2026-12-01   |      291.542  |             11 |          20 | -11.19% |
| early_rally_beaten_down   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-11-30    | 2026-12-01   |      295.062  |             11 |          20 | -11.01% |
| early_rally_beaten_down   | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-11-30    | 2026-12-01   |       81.16   |             11 |          20 | -7.42%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |             10 |          20 | +2.91%  |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |             11 |         120 | -12.93% |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |             10 |          20 | -13.86% |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |             10 |          20 | -9.27%  |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |             10 |          20 | +2.91%  |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |             10 |          20 | -5.55%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |             10 |          20 | -14.82% |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |             10 |          20 | -6.28%  |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |             10 |          20 | -15.36% |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |             10 |          20 | -10.61% |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |             10 |          20 | -6.99%  |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.8    |             10 |          20 | -11.41% |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |             10 |          20 | -12.04% |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |             10 |          20 | -13.84% |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |             10 |          20 | +17.04% |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |             10 |          20 | +23.90% |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |             10 |          20 | -17.97% |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.84   |             10 |          20 | -1.09%  |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |             10 |          20 | -12.07% |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |             10 |          20 | +2.23%  |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |             10 |          20 | -8.45%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       79.5579 |              9 |          20 | -2.81%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |              9 |          20 | -2.95%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |              9 |          20 | -15.10% |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |              9 |          20 | -9.35%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |              8 |          60 | -19.28% |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |              8 |          60 | -4.92%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |              8 |          20 | -18.37% |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |              8 |          20 | -5.81%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.5    |              8 |          20 | +3.30%  |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |              8 |          20 | -12.06% |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |              8 |          20 | -9.90%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |              8 |          20 | -8.41%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |              8 |          20 | -2.49%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |              7 |          20 | -12.28% |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |              7 |          20 | -9.33%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       99.7    |              7 |          20 | -2.22%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |              6 |          20 | +5.40%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |              6 |          20 | +1.84%  |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |              5 |          20 | -1.79%  |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |              5 |          20 | -1.50%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |              5 |          20 | -9.48%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |              5 |          20 | -5.72%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |              5 |          20 | -2.82%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |              5 |          20 | -2.71%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |              5 |          20 | -11.62% |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      104.6    |              5 |          20 | +0.94%  |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |              5 |          20 | -1.94%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |              5 |          20 | -7.66%  |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.57   |              4 |          20 | -1.68%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |              4 |          20 | -1.10%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |              4 |          20 | -5.94%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      739.71   |              4 |          20 | +3.42%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |              4 |          20 | -1.37%  |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      338.4    |              4 |          20 | -4.49%  |
| early_rally_beaten_down   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-11    | 2026-12-14   |       62.22   |              2 |          20 | -5.87%  |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-12-11    | 2026-12-14   |      233      |              2 |          20 | +0.91%  |
| jev_pick                  | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-12-11    | 2026-12-14   |      109.46   |              2 |          20 | -0.48%  |
| jev_pick                  | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-11    | 2026-12-14   |       80.5    |              2 |          20 | -3.27%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-11    | 2026-12-14   |       62.5    |              2 |          20 | -2.34%  |
| jev_pick                  | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-11    | 2026-12-14   |      765.26   |              2 |          20 | -2.87%  |
| jev_pick                  | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-11    | 2026-12-14   |      299      |              2 |          20 | +1.09%  |
| jev_pick                  | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-11    | 2026-12-14   |       94.86   |              2 |          20 | -0.23%  |
| jev_pick                  | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-11    | 2026-12-14   |       49.68   |              2 |          20 | -3.80%  |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-11    | 2026-12-14   |      336.87   |              2 |          20 | -4.06%  |
| jev_pick                  | [CEG](https://www.tradingview.com/chart/?symbol=CEG)     | 2026-12-11    | 2026-12-14   |      225.755  |              2 |          20 | +7.32%  |
| jev_pick                  | [OXY](https://www.tradingview.com/chart/?symbol=OXY)     | 2026-12-11    | 2026-12-14   |       50.37   |              2 |          20 | -5.00%  |
| falling_wedge_beaten_down | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-15    |              |               |            nan |          20 |         |
| insider_buy_beaten_down   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-12-10    | 2026-12-11   |     1443.77   |              3 |         120 | -3.38%  |

---
Systematic screens and a forward test, not investment advice. Survivorship bias applies to all backtests (today's index members); see docs/research*.md for methods and caveats.
