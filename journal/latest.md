# Forward-test journal - 2026-12-30

Data through 2026-12-30; 518 of 518 symbols loaded.

## New signals today (1)

| rule                    | symbol                                               | signal_date   |   ref_price |   hold_bars | note                                                        |
|:------------------------|:-----------------------------------------------------|:--------------|------------:|------------:|:------------------------------------------------------------|
| early_rally_beaten_down | [STX](https://www.tradingview.com/chart/?symbol=STX) | 2026-12-30    |      606.58 |          20 | golden_20_50; day +0.6%, 10d +18.9%, 6m -34%, vs MA200 -16% |

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      219 |      169 | +3.07% | 61%   | +5.00%   | +0.41%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       51 |       44 | +2.57% | 59%   | +4.15%   | -0.53%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       28 |        0 | +2.01% | 57%   | +3.18%   | +0.76%             |
| jev_pick                  | untested (forward test only)                     |      138 |       82 | +0.83% | 49%   | +1.93%   | -0.54%             |
| jev_skip                  | untested; a fall is the success case             |       21 |       16 | -0.45% | 48%   | +2.44%   | -0.53%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       58 |       13 | -0.97% | 48%   | +1.92%   | -3.60%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 219, closed: 169, open: 50
- closed trades: mean +4.43%, median +5.05%, hit 69%, best +40.5%, worst -27.9%
- open trades mark-to-market: mean -1.62%, hit 37%
- SPY over the same holding periods: mean -1.93% (excess +5.00%)
- beaten-down basket over the same holding periods: mean +2.66% (excess +0.41%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 51, closed: 44, open: 7
- closed trades: mean +2.71%, median +3.50%, hit 59%, best +29.2%, worst -22.2%
- open trades mark-to-market: mean +1.66%, hit 57%
- SPY over the same holding periods: mean -1.58% (excess +4.15%)
- beaten-down basket over the same holding periods: mean +3.10% (excess -0.53%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 28, closed: 0, open: 28
- open trades mark-to-market: mean +2.01%, hit 57%
- SPY over the same holding periods: mean -1.17% (excess +3.18%)
- beaten-down basket over the same holding periods: mean +1.25% (excess +0.76%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 138, closed: 82, open: 56
- closed trades: mean +1.63%, median +1.16%, hit 52%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean -0.33%, hit 43%
- SPY over the same holding periods: mean -1.10% (excess +1.93%)
- beaten-down basket over the same holding periods: mean +1.38% (excess -0.54%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 21, closed: 16, open: 5
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -6.33%, hit 0%
- SPY over the same holding periods: mean -2.90% (excess +2.44%)
- beaten-down basket over the same holding periods: mean +0.07% (excess -0.53%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 58, closed: 13, open: 45
- closed trades: mean -3.83%, median -0.05%, hit 46%, best +12.5%, worst -37.0%
- open trades mark-to-market: mean -0.14%, hit 49%
- SPY over the same holding periods: mean -2.89% (excess +1.92%)
- beaten-down basket over the same holding periods: mean +2.63% (excess -3.60%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             79 |         120 | +22.88% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             74 |         120 | +7.27%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             77 |         120 | -20.17% |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             56 |          60 | +13.14% |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             56 |          60 | +8.76%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             53 |          60 | -12.39% |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             52 |          60 | -17.45% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             51 |         120 | +7.17%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             46 |          60 | +0.05%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             45 |          60 | -13.99% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             44 |          60 | +6.16%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             44 |          60 | -0.64%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             43 |          60 | +5.83%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             43 |          60 | +8.42%  |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             43 |          60 | -24.07% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             43 |          60 | +11.81% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             42 |          60 | +0.12%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             42 |          60 | +0.41%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             42 |          60 | -0.39%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             42 |          60 | +2.41%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             41 |          60 | +16.68% |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             41 |          60 | -13.50% |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             42 |         120 | +4.88%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             38 |          60 | +30.30% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.3258 |             38 |          60 | -18.30% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.679  |             38 |          60 | +22.11% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             38 |          60 | +6.49%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             38 |          60 | -27.76% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             39 |         120 | -9.27%  |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             39 |         120 | -0.31%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             39 |         120 | -5.80%  |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             37 |          60 | -23.81% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             37 |          60 | +24.05% |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             37 |          60 | +39.10% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             37 |          60 | -0.01%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             37 |          60 | -5.02%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      104.997  |             37 |          60 | +9.49%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             37 |          60 | +3.13%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             37 |          60 | -5.10%  |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             38 |         120 | +0.11%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             36 |          60 | +35.64% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             37 |         120 | +5.02%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             37 |         120 | -6.72%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             35 |          60 | -2.00%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             35 |          60 | -21.31% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             35 |         120 | +1.91%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             35 |         120 | -10.40% |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             32 |          60 | -19.43% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             32 |          60 | -18.05% |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             32 |         120 | +6.43%  |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             32 |         120 | +8.63%  |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             31 |         120 | +47.19% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             29 |          60 | -7.59%  |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             31 |         120 | -9.74%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             30 |         120 | -19.29% |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             28 |          60 | -4.17%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             29 |         120 | -1.92%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             27 |          60 | -1.23%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             26 |          60 | +0.61%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      122.61   |             27 |         120 | +5.68%  |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             25 |          60 | +9.63%  |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             26 |         120 | -0.62%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             25 |         120 | -4.27%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       64.5702 |             25 |         120 | +14.67% |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |             21 |         120 | -4.28%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       79.5579 |             19 |          20 | -2.11%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |             19 |          20 | +5.04%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |             19 |          20 | -4.37%  |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |             19 |          20 | -0.35%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |             18 |          60 | -11.23% |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |             18 |          60 | -5.93%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |             18 |          20 | +6.53%  |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |             18 |          20 | -0.78%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.358  |             18 |          20 | -2.94%  |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |             18 |          20 | +0.51%  |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |             18 |          20 | -7.80%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |             18 |          20 | -4.66%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |             18 |          20 | -1.05%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |             17 |          20 | -8.76%  |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |             17 |          20 | -5.08%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       98.616  |             17 |          20 | +0.67%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |             16 |          20 | +3.70%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |             16 |          20 | +7.09%  |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |             15 |          20 | +10.00% |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |             15 |          20 | +0.33%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |             15 |          20 | -7.62%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |             15 |          20 | +1.91%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |             15 |          20 | -4.41%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |             15 |          20 | +2.41%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |             15 |          20 | -7.68%  |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      103.581  |             15 |          20 | +10.99% |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |             15 |          20 | +5.43%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |             15 |          20 | -21.66% |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.57   |             14 |          20 | +4.55%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |             14 |          20 | -7.28%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |             14 |          20 | +2.84%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      739.71   |             14 |          20 | +4.20%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |             14 |          20 | -11.20% |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      338.4    |             14 |          20 | +4.78%  |
| early_rally_beaten_down   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-11    | 2026-12-14   |       62.22   |             12 |          20 | +0.10%  |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-12-11    | 2026-12-14   |      233      |             12 |          20 | +5.45%  |
| jev_pick                  | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-12-11    | 2026-12-14   |      109.46   |             12 |          20 | +14.49% |
| jev_pick                  | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-11    | 2026-12-14   |       80.5    |             12 |          20 | -1.01%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-11    | 2026-12-14   |       62.5    |             12 |          20 | -0.77%  |
| jev_pick                  | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-11    | 2026-12-14   |      765.109  |             12 |          20 | -8.74%  |
| jev_pick                  | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-11    | 2026-12-14   |      299      |             12 |          20 | -8.98%  |
| jev_pick                  | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-11    | 2026-12-14   |       94.86   |             12 |          20 | +4.91%  |
| jev_pick                  | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-11    | 2026-12-14   |       49.68   |             12 |          20 | +0.70%  |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-11    | 2026-12-14   |      336.87   |             12 |          20 | +5.25%  |
| jev_pick                  | [CEG](https://www.tradingview.com/chart/?symbol=CEG)     | 2026-12-11    | 2026-12-14   |      225.755  |             12 |          20 | +20.04% |
| jev_pick                  | [OXY](https://www.tradingview.com/chart/?symbol=OXY)     | 2026-12-11    | 2026-12-14   |       50.37   |             12 |          20 | +4.90%  |
| falling_wedge_beaten_down | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-15    | 2026-12-16   |      106.62   |             10 |          20 | +7.82%  |
| insider_buy_beaten_down   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-12-10    | 2026-12-11   |     1443.77   |             13 |         120 | +1.47%  |
| newsday                   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-16    | 2026-12-17   |      291      |              9 |          60 | +0.99%  |
| insider_buy_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-15    | 2026-12-16   |      737      |             10 |         120 | +9.50%  |
| early_rally_beaten_down   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-16    | 2026-12-17   |      111.53   |              9 |          20 | +3.08%  |
| early_rally_beaten_down   | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-16    | 2026-12-17   |      165.11   |              9 |          20 | -4.33%  |
| early_rally_beaten_down   | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-16    | 2026-12-17   |      116.85   |              9 |          20 | -2.94%  |
| early_rally_beaten_down   | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-16    | 2026-12-17   |      654.18   |              9 |          20 | -5.16%  |
| early_rally_beaten_down   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-16    | 2026-12-17   |      106.39   |              9 |          20 | +0.33%  |
| newsday                   | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-17    | 2026-12-18   |       66.25   |              8 |          60 | -8.48%  |
| falling_wedge_beaten_down | [BAC](https://www.tradingview.com/chart/?symbol=BAC)     | 2026-12-17    | 2026-12-18   |       46.24   |              8 |          20 | +0.99%  |
| insider_buy_beaten_down   | [NTRS](https://www.tradingview.com/chart/?symbol=NTRS)   | 2026-12-16    | 2026-12-17   |      152.24   |              9 |         120 | +1.60%  |
| early_rally_beaten_down   | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-17    | 2026-12-18   |      232.78   |              8 |          20 | -16.22% |
| early_rally_beaten_down   | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-17    | 2026-12-18   |      186.5    |              8 |          20 | -5.95%  |
| early_rally_beaten_down   | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-17    | 2026-12-18   |       69.97   |              8 |          20 | -4.93%  |
| early_rally_beaten_down   | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-17    | 2026-12-18   |      250.28   |              8 |          20 | -13.23% |
| early_rally_beaten_down   | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-17    | 2026-12-18   |     1393.92   |              8 |          20 | -1.88%  |
| early_rally_beaten_down   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-12-17    | 2026-12-18   |      166.17   |              8 |          20 | -3.48%  |
| early_rally_beaten_down   | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              8 |          20 | +4.36%  |
| early_rally_beaten_down   | [DELL](https://www.tradingview.com/chart/?symbol=DELL)   | 2026-12-17    | 2026-12-18   |      344.39   |              8 |          20 | +4.35%  |
| jev_pick                  | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-12-17    | 2026-12-18   |      280.5    |              8 |          20 | -12.83% |
| jev_pick                  | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-17    | 2026-12-18   |      119.06   |              8 |          20 | -4.74%  |
| jev_pick                  | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              8 |          20 | +4.36%  |
| jev_skip                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-17    | 2026-12-18   |      307.22   |              8 |          20 | -4.34%  |
| early_rally_beaten_down   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-12-18    | 2026-12-21   |      437.85   |              7 |          20 | +0.56%  |
| early_rally_beaten_down   | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-18    | 2026-12-21   |      172.5    |              7 |          20 | -1.50%  |
| early_rally_beaten_down   | [BKNG](https://www.tradingview.com/chart/?symbol=BKNG)   | 2026-12-18    | 2026-12-21   |      152.41   |              7 |          20 | -3.69%  |
| early_rally_beaten_down   | [ALB](https://www.tradingview.com/chart/?symbol=ALB)     | 2026-12-21    | 2026-12-22   |       82.39   |              6 |          20 | -3.43%  |
| early_rally_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-22   |      568      |              6 |          20 | +1.08%  |
| early_rally_beaten_down   | [APTV](https://www.tradingview.com/chart/?symbol=APTV)   | 2026-12-21    | 2026-12-22   |       37.49   |              6 |          20 | -2.21%  |
| early_rally_beaten_down   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-12-21    | 2026-12-22   |      150.45   |              6 |          20 | -2.60%  |
| jev_pick                  | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-12-21    | 2026-12-22   |      173.35   |              6 |          20 | -0.25%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-21    | 2026-12-22   |      394.2    |              6 |          20 | +0.97%  |
| jev_pick                  | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-21    | 2026-12-22   |      791.09   |              6 |          20 | +2.02%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-12-21    | 2026-12-22   |      129.55   |              6 |          20 | +0.02%  |
| jev_pick                  | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-22   |      568      |              6 |          20 | +1.08%  |
| jev_pick                  | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-21    | 2026-12-22   |      111.495  |              6 |          20 | -3.50%  |
| jev_pick                  | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-21    | 2026-12-22   |       63.33   |              6 |          20 | -1.66%  |
| jev_pick                  | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-21    | 2026-12-22   |      276.5    |              6 |          20 | -5.57%  |
| jev_pick                  | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-21    | 2026-12-22   |     1183.18   |              6 |          20 | -0.73%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-21    | 2026-12-22   |      186.36   |              6 |          20 | -5.88%  |
| jev_pick                  | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-21    | 2026-12-22   |      147.28   |              6 |          20 | -3.26%  |
| jev_pick                  | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-12-21    | 2026-12-22   |       82.27   |              6 |          20 | -2.53%  |
| jev_pick                  | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-21    | 2026-12-22   |      171.08   |              6 |          20 | -0.68%  |
| jev_pick                  | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-21    | 2026-12-22   |      209.05   |              6 |          20 | -6.71%  |
| jev_pick                  | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-21    | 2026-12-22   |       67.91   |              6 |          20 | -2.05%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-12-21    | 2026-12-22   |      578.133  |              6 |          20 | +4.92%  |
| jev_pick                  | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-21    | 2026-12-22   |       84.4    |              6 |          20 | +1.88%  |
| jev_pick                  | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-21    | 2026-12-22   |      645.5    |              6 |          20 | -3.89%  |
| jev_pick                  | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-21    | 2026-12-22   |      164.35   |              6 |          20 | -3.89%  |
| jev_pick                  | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-21    | 2026-12-22   |      104.81   |              6 |          20 | -0.35%  |
| jev_pick                  | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-21    | 2026-12-22   |      228.78   |              6 |          20 | -5.07%  |
| jev_pick                  | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-21    | 2026-12-22   |      107.2    |              6 |          20 | -0.43%  |
| jev_pick                  | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-21    | 2026-12-22   |      680.2    |              6 |          20 | +0.67%  |
| jev_pick                  | [TPR](https://www.tradingview.com/chart/?symbol=TPR)     | 2026-12-21    | 2026-12-22   |      123.42   |              6 |          20 | +7.28%  |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-22    | 2026-12-23   |      170.51   |              5 |          20 | -2.18%  |
| insider_buy_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-21    | 2026-12-22   |       63.01   |              6 |         120 | +4.59%  |
| early_rally_beaten_down   | [MAA](https://www.tradingview.com/chart/?symbol=MAA)     | 2026-12-22    | 2026-12-23   |      119.7    |              5 |          20 | +0.18%  |
| jev_pick                  | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-22    | 2026-12-23   |       65.46   |              5 |          20 | +0.67%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-12-22    | 2026-12-23   |      138.34   |              5 |          20 | +1.13%  |
| jev_skip                  | [TAP](https://www.tradingview.com/chart/?symbol=TAP)     | 2026-12-22    | 2026-12-23   |       36.24   |              5 |          20 | -2.15%  |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-23    | 2026-12-24   |      171.74   |              4 |          20 | -2.88%  |
| jev_pick                  | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-23    | 2026-12-24   |       30.51   |              4 |          20 | +2.59%  |
| jev_pick                  | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-23    | 2026-12-24   |       55.67   |              4 |          20 | -3.32%  |
| early_rally_beaten_down   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-12-28    | 2026-12-29   |       25.19   |              2 |          20 | -4.88%  |
| early_rally_beaten_down   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-12-28    | 2026-12-29   |      141.86   |              2 |          20 | -3.66%  |
| early_rally_beaten_down   | [UNH](https://www.tradingview.com/chart/?symbol=UNH)     | 2026-12-28    | 2026-12-29   |      355.39   |              2 |          20 | -1.66%  |
| early_rally_beaten_down   | [LULU](https://www.tradingview.com/chart/?symbol=LULU)   | 2026-12-28    | 2026-12-29   |       98.98   |              2 |          20 | -1.13%  |
| early_rally_beaten_down   | [FRT](https://www.tradingview.com/chart/?symbol=FRT)     | 2026-12-28    | 2026-12-29   |      110.75   |              2 |          20 | -1.21%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-12-29    | 2026-12-30   |       19.2    |              1 |          20 | -2.19%  |
| jev_pick                  | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-29    | 2026-12-30   |      169.47   |              1 |          20 | -1.58%  |
| jev_pick                  | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-29    | 2026-12-30   |      279.44   |              1 |          20 | +0.40%  |
| jev_pick                  | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-12-29    | 2026-12-30   |      444.23   |              1 |          20 | -0.89%  |
| jev_pick                  | [PCG](https://www.tradingview.com/chart/?symbol=PCG)     | 2026-12-29    | 2026-12-30   |       14.93   |              1 |          20 | -2.08%  |
| falling_wedge_beaten_down | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-29    | 2026-12-30   |       62.25   |              1 |          20 | -0.37%  |
| jev_pick                  | [UNH](https://www.tradingview.com/chart/?symbol=UNH)     | 2026-12-29    | 2026-12-30   |      353.74   |              1 |          20 | -1.20%  |
| jev_pick                  | [EBAY](https://www.tradingview.com/chart/?symbol=EBAY)   | 2026-12-29    | 2026-12-30   |       98.59   |              1 |          20 | -3.30%  |
| jev_skip                  | [ARE](https://www.tradingview.com/chart/?symbol=ARE)     | 2026-12-29    | 2026-12-30   |       40.25   |              1 |          20 | -0.87%  |
| jev_skip                  | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-12-29    | 2026-12-30   |       33.35   |              1 |          20 | -2.64%  |
| early_rally_beaten_down   | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-12-30    |              |               |            nan |          20 |         |