# Forward-test journal - 2026-12-29

Data through 2026-12-29; 518 of 518 symbols loaded.

## New signals today (1)

| rule                      | symbol                                               | signal_date   |   ref_price |   hold_bars | note                                |
|:--------------------------|:-----------------------------------------------------|:--------------|------------:|------------:|:------------------------------------|
| falling_wedge_beaten_down | [ADM](https://www.tradingview.com/chart/?symbol=ADM) | 2026-12-29    |       62.57 |          20 | score 0.74, stop 57.93, level 61.71 |

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      218 |      150 | +3.43% | 62%   | +5.08%   | +0.35%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       51 |       43 | +2.76% | 60%   | +4.23%   | -0.62%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       28 |        0 | +3.21% | 64%   | +3.48%   | +0.65%             |
| jev_pick                  | untested (forward test only)                     |      136 |       82 | +1.41% | 55%   | +2.18%   | -0.65%             |
| jev_skip                  | untested; a fall is the success case             |       19 |       16 | +0.11% | 58%   | +3.06%   | -0.35%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       58 |       12 | +0.27% | 55%   | +2.46%   | -3.45%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 218, closed: 150, open: 68
- closed trades: mean +4.53%, median +5.40%, hit 71%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean +1.02%, hit 43%
- SPY over the same holding periods: mean -1.65% (excess +5.08%)
- beaten-down basket over the same holding periods: mean +3.08% (excess +0.35%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 51, closed: 43, open: 8
- closed trades: mean +2.41%, median +3.28%, hit 58%, best +29.2%, worst -22.2%
- open trades mark-to-market: mean +4.96%, hit 71%
- SPY over the same holding periods: mean -1.47% (excess +4.23%)
- beaten-down basket over the same holding periods: mean +3.38% (excess -0.62%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 28, closed: 0, open: 28
- open trades mark-to-market: mean +3.21%, hit 64%
- SPY over the same holding periods: mean -0.27% (excess +3.48%)
- beaten-down basket over the same holding periods: mean +2.56% (excess +0.65%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 136, closed: 82, open: 54
- closed trades: mean +1.63%, median +1.16%, hit 52%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean +1.06%, hit 59%
- SPY over the same holding periods: mean -0.76% (excess +2.18%)
- beaten-down basket over the same holding periods: mean +2.06% (excess -0.65%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 19, closed: 16, open: 3
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -6.71%, hit 33%
- SPY over the same holding periods: mean -2.96% (excess +3.06%)
- beaten-down basket over the same holding periods: mean +0.46% (excess -0.35%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 58, closed: 12, open: 46
- closed trades: mean -4.46%, median -0.66%, hit 42%, best +12.5%, worst -37.0%
- open trades mark-to-market: mean +1.51%, hit 59%
- SPY over the same holding periods: mean -2.18% (excess +2.46%)
- beaten-down basket over the same holding periods: mean +3.73% (excess -3.45%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             78 |         120 | +24.41% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             73 |         120 | +6.79%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             76 |         120 | -19.36% |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.22   |             59 |          60 | +4.45%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             55 |          60 | +15.51% |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             55 |          60 | +9.66%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             52 |          60 | -8.09%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             51 |          60 | -13.40% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             50 |         120 | +9.54%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             45 |          60 | +0.83%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             44 |          60 | -12.31% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             43 |          60 | +8.38%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             43 |          60 | +0.52%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             42 |          60 | +8.69%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             42 |          60 | +10.05% |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             42 |          60 | -22.87% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             42 |          60 | +15.17% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             41 |          60 | -0.32%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             41 |          60 | +1.65%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             41 |          60 | +0.82%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             41 |          60 | +2.52%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             40 |          60 | +16.77% |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             40 |          60 | -12.08% |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             41 |         120 | +7.08%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             37 |          60 | +31.36% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.3258 |             37 |          60 | -14.92% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.679  |             37 |          60 | +25.82% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             37 |          60 | +7.82%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             37 |          60 | -26.25% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             38 |         120 | -9.11%  |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             38 |         120 | +2.60%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             38 |         120 | -4.18%  |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             36 |          60 | -22.95% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             36 |          60 | +24.04% |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             36 |          60 | +38.77% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             36 |          60 | +1.68%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             36 |          60 | -3.16%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      104.997  |             36 |          60 | +8.99%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             36 |          60 | +4.72%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             36 |          60 | -4.01%  |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             37 |         120 | +1.75%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             35 |          60 | +34.56% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             36 |         120 | +6.23%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             36 |         120 | -4.76%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             34 |          60 | +1.86%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             34 |          60 | -19.33% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             34 |         120 | +3.48%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             34 |         120 | -9.60%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             31 |          60 | -17.41% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             31 |          60 | -14.95% |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             31 |         120 | +8.03%  |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             31 |         120 | +8.15%  |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             30 |         120 | +43.29% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             28 |          60 | -4.89%  |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             30 |         120 | -7.15%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             29 |         120 | -16.24% |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             27 |          60 | -2.75%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             28 |         120 | -1.32%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             26 |          60 | +1.22%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             25 |          60 | +1.40%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      122.61   |             26 |         120 | +7.36%  |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             24 |          60 | +10.20% |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             25 |         120 | +0.28%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             24 |         120 | -3.80%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       64.5702 |             24 |         120 | +15.33% |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      339.414  |             19 |          20 | +17.26% |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |             20 |         120 | -1.84%  |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |             19 |          20 | -7.99%  |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |             19 |          20 | -2.73%  |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      339.414  |             19 |          20 | +17.26% |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |             19 |          20 | +1.84%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |             19 |          20 | -8.17%  |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |             19 |          20 | +9.68%  |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |             19 |          20 | -7.69%  |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |             19 |          20 | +6.09%  |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |             19 |          20 | +15.90% |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.8    |             19 |          20 | -6.92%  |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |             19 |          20 | -0.91%  |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |             19 |          20 | -7.70%  |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |             19 |          20 | +33.35% |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |             19 |          20 | +37.87% |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |             19 |          20 | -4.14%  |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.637  |             19 |          20 | +12.38% |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |             19 |          20 | -4.37%  |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |             19 |          20 | +2.15%  |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |             19 |          20 | -0.17%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       79.5579 |             18 |          20 | -0.86%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |             18 |          20 | +1.20%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |             18 |          20 | -3.17%  |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |             18 |          20 | +2.19%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |             17 |          60 | -10.96% |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |             17 |          60 | -4.61%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |             17 |          20 | +11.76% |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |             17 |          20 | +0.86%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.358  |             17 |          20 | -0.97%  |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |             17 |          20 | +0.79%  |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |             17 |          20 | -6.99%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |             17 |          20 | -2.67%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |             17 |          20 | -0.05%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |             16 |          20 | -7.73%  |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |             16 |          20 | -3.68%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       98.616  |             16 |          20 | +2.34%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |             15 |          20 | +4.09%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |             15 |          20 | +9.51%  |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |             14 |          20 | +10.08% |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |             14 |          20 | +0.82%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |             14 |          20 | -5.69%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |             14 |          20 | +2.53%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |             14 |          20 | -2.04%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |             14 |          20 | +1.54%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |             14 |          20 | -5.18%  |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      103.581  |             14 |          20 | +10.48% |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |             14 |          20 | +6.02%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |             14 |          20 | -18.22% |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.57   |             13 |          20 | +5.81%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |             13 |          20 | -6.91%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |             13 |          20 | +3.38%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      739.71   |             13 |          20 | +5.14%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |             13 |          20 | -8.95%  |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      338.4    |             13 |          20 | +5.98%  |
| early_rally_beaten_down   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-11    | 2026-12-14   |       62.22   |             11 |          20 | +1.30%  |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-12-11    | 2026-12-14   |      233      |             11 |          20 | +6.51%  |
| jev_pick                  | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-12-11    | 2026-12-14   |      109.46   |             11 |          20 | +11.46% |
| jev_pick                  | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-11    | 2026-12-14   |       80.5    |             11 |          20 | -0.14%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-11    | 2026-12-14   |       62.5    |             11 |          20 | +0.11%  |
| jev_pick                  | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-11    | 2026-12-14   |      765.109  |             11 |          20 | -6.90%  |
| jev_pick                  | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-11    | 2026-12-14   |      299      |             11 |          20 | -6.68%  |
| jev_pick                  | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-11    | 2026-12-14   |       94.86   |             11 |          20 | +7.28%  |
| jev_pick                  | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-11    | 2026-12-14   |       49.68   |             11 |          20 | +2.19%  |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-11    | 2026-12-14   |      336.87   |             11 |          20 | +6.46%  |
| jev_pick                  | [CEG](https://www.tradingview.com/chart/?symbol=CEG)     | 2026-12-11    | 2026-12-14   |      225.755  |             11 |          20 | +23.51% |
| jev_pick                  | [OXY](https://www.tradingview.com/chart/?symbol=OXY)     | 2026-12-11    | 2026-12-14   |       50.37   |             11 |          20 | +5.90%  |
| falling_wedge_beaten_down | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-15    | 2026-12-16   |      106.62   |              9 |          20 | +7.33%  |
| insider_buy_beaten_down   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-12-10    | 2026-12-11   |     1443.77   |             12 |         120 | +3.46%  |
| newsday                   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-16    | 2026-12-17   |      291      |              8 |          60 | +1.73%  |
| insider_buy_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-15    | 2026-12-16   |      737      |              9 |         120 | +9.81%  |
| early_rally_beaten_down   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-16    | 2026-12-17   |      111.53   |              8 |          20 | +2.61%  |
| early_rally_beaten_down   | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-16    | 2026-12-17   |      165.11   |              8 |          20 | -3.33%  |
| early_rally_beaten_down   | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-16    | 2026-12-17   |      116.85   |              8 |          20 | -1.36%  |
| early_rally_beaten_down   | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-16    | 2026-12-17   |      654.18   |              8 |          20 | -4.17%  |
| early_rally_beaten_down   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-16    | 2026-12-17   |      106.39   |              8 |          20 | +1.15%  |
| newsday                   | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-17    | 2026-12-18   |       66.25   |              7 |          60 | -4.47%  |
| falling_wedge_beaten_down | [BAC](https://www.tradingview.com/chart/?symbol=BAC)     | 2026-12-17    | 2026-12-18   |       46.24   |              7 |          20 | +2.05%  |
| insider_buy_beaten_down   | [NTRS](https://www.tradingview.com/chart/?symbol=NTRS)   | 2026-12-16    | 2026-12-17   |      152.24   |              8 |         120 | +2.66%  |
| early_rally_beaten_down   | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-17    | 2026-12-18   |      232.78   |              7 |          20 | -15.05% |
| early_rally_beaten_down   | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-17    | 2026-12-18   |      186.5    |              7 |          20 | -3.60%  |
| early_rally_beaten_down   | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-17    | 2026-12-18   |       69.97   |              7 |          20 | -3.46%  |
| early_rally_beaten_down   | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-17    | 2026-12-18   |      250.28   |              7 |          20 | -11.97% |
| early_rally_beaten_down   | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-17    | 2026-12-18   |     1393.92   |              7 |          20 | -1.34%  |
| early_rally_beaten_down   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-12-17    | 2026-12-18   |      166.17   |              7 |          20 | -1.86%  |
| early_rally_beaten_down   | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              7 |          20 | +5.44%  |
| early_rally_beaten_down   | [DELL](https://www.tradingview.com/chart/?symbol=DELL)   | 2026-12-17    | 2026-12-18   |      344.39   |              7 |          20 | +3.71%  |
| jev_pick                  | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-12-17    | 2026-12-18   |      280.5    |              7 |          20 | -11.52% |
| jev_pick                  | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-17    | 2026-12-18   |      119.06   |              7 |          20 | -3.19%  |
| jev_pick                  | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              7 |          20 | +5.44%  |
| jev_skip                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-17    | 2026-12-18   |      307.22   |              7 |          20 | -3.65%  |
| early_rally_beaten_down   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-12-18    | 2026-12-21   |      437.85   |              6 |          20 | +1.73%  |
| early_rally_beaten_down   | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-18    | 2026-12-21   |      172.5    |              6 |          20 | -0.53%  |
| early_rally_beaten_down   | [BKNG](https://www.tradingview.com/chart/?symbol=BKNG)   | 2026-12-18    | 2026-12-21   |      152.41   |              6 |          20 | -2.11%  |
| early_rally_beaten_down   | [ALB](https://www.tradingview.com/chart/?symbol=ALB)     | 2026-12-21    | 2026-12-22   |       82.39   |              5 |          20 | -0.95%  |
| early_rally_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-22   |      568      |              5 |          20 | +2.82%  |
| early_rally_beaten_down   | [APTV](https://www.tradingview.com/chart/?symbol=APTV)   | 2026-12-21    | 2026-12-22   |       37.49   |              5 |          20 | -0.29%  |
| early_rally_beaten_down   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-12-21    | 2026-12-22   |      150.45   |              5 |          20 | -0.56%  |
| jev_pick                  | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-12-21    | 2026-12-22   |      173.35   |              5 |          20 | -0.70%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-21    | 2026-12-22   |      394.2    |              5 |          20 | +2.53%  |
| jev_pick                  | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-21    | 2026-12-22   |      791.09   |              5 |          20 | +2.30%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-12-21    | 2026-12-22   |      129.55   |              5 |          20 | +1.61%  |
| jev_pick                  | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-22   |      568      |              5 |          20 | +2.82%  |
| jev_pick                  | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-21    | 2026-12-22   |      111.495  |              5 |          20 | -3.43%  |
| jev_pick                  | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-21    | 2026-12-22   |       63.33   |              5 |          20 | -0.47%  |
| jev_pick                  | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-21    | 2026-12-22   |      276.5    |              5 |          20 | -4.16%  |
| jev_pick                  | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-21    | 2026-12-22   |     1183.18   |              5 |          20 | +0.04%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-21    | 2026-12-22   |      186.36   |              5 |          20 | -3.53%  |
| jev_pick                  | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-21    | 2026-12-22   |      147.28   |              5 |          20 | -0.32%  |
| jev_pick                  | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-12-21    | 2026-12-22   |       82.27   |              5 |          20 | -0.74%  |
| jev_pick                  | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-21    | 2026-12-22   |      171.08   |              5 |          20 | +0.30%  |
| jev_pick                  | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-21    | 2026-12-22   |      209.05   |              5 |          20 | -5.41%  |
| jev_pick                  | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-21    | 2026-12-22   |       67.91   |              5 |          20 | -0.53%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-12-21    | 2026-12-22   |      578.133  |              5 |          20 | +4.26%  |
| jev_pick                  | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-21    | 2026-12-22   |       84.4    |              5 |          20 | +3.54%  |
| jev_pick                  | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-21    | 2026-12-22   |      645.5    |              5 |          20 | -2.88%  |
| jev_pick                  | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-21    | 2026-12-22   |      164.35   |              5 |          20 | -2.88%  |
| jev_pick                  | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-21    | 2026-12-22   |      104.81   |              5 |          20 | +1.05%  |
| jev_pick                  | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-21    | 2026-12-22   |      228.78   |              5 |          20 | -3.70%  |
| jev_pick                  | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-21    | 2026-12-22   |      107.2    |              5 |          20 | +0.38%  |
| jev_pick                  | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-21    | 2026-12-22   |      680.2    |              5 |          20 | +1.17%  |
| jev_pick                  | [TPR](https://www.tradingview.com/chart/?symbol=TPR)     | 2026-12-21    | 2026-12-22   |      123.42   |              5 |          20 | +8.43%  |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-22    | 2026-12-23   |      170.51   |              4 |          20 | -0.55%  |
| insider_buy_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-21    | 2026-12-22   |       63.01   |              5 |         120 | +6.92%  |
| early_rally_beaten_down   | [MAA](https://www.tradingview.com/chart/?symbol=MAA)     | 2026-12-22    | 2026-12-23   |      119.7    |              4 |          20 | +1.90%  |
| jev_pick                  | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-22    | 2026-12-23   |       65.46   |              4 |          20 | +2.92%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-12-22    | 2026-12-23   |      138.34   |              4 |          20 | +2.05%  |
| jev_skip                  | [TAP](https://www.tradingview.com/chart/?symbol=TAP)     | 2026-12-22    | 2026-12-23   |       36.24   |              4 |          20 | +1.74%  |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-23    | 2026-12-24   |      171.74   |              3 |          20 | -1.26%  |
| jev_pick                  | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-23    | 2026-12-24   |       30.51   |              3 |          20 | +3.31%  |
| jev_pick                  | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-23    | 2026-12-24   |       55.67   |              3 |          20 | +1.42%  |
| early_rally_beaten_down   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-12-28    | 2026-12-29   |       25.19   |              1 |          20 | -0.95%  |
| early_rally_beaten_down   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-12-28    | 2026-12-29   |      141.855  |              1 |          20 | -1.23%  |
| early_rally_beaten_down   | [UNH](https://www.tradingview.com/chart/?symbol=UNH)     | 2026-12-28    | 2026-12-29   |      355.39   |              1 |          20 | -0.43%  |
| early_rally_beaten_down   | [LULU](https://www.tradingview.com/chart/?symbol=LULU)   | 2026-12-28    | 2026-12-29   |       98.975  |              1 |          20 | -1.21%  |
| early_rally_beaten_down   | [FRT](https://www.tradingview.com/chart/?symbol=FRT)     | 2026-12-28    | 2026-12-29   |      110.75   |              1 |          20 | -0.05%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-12-29    | nan          |      nan      |            nan |          20 |         |
| jev_pick                  | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-29    | nan          |      nan      |            nan |          20 |         |
| jev_pick                  | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-29    | nan          |      nan      |            nan |          20 |         |
| jev_pick                  | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-12-29    | nan          |      nan      |            nan |          20 |         |
| jev_pick                  | [PCG](https://www.tradingview.com/chart/?symbol=PCG)     | 2026-12-29    | nan          |      nan      |            nan |          20 |         |
| falling_wedge_beaten_down | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-29    |              |               |            nan |          20 |         |