# Forward-test journal - 2026-12-23

Data through 2026-12-23; 518 of 518 symbols loaded.

## New signals today (1)

| rule                      | symbol                                               | signal_date   |   ref_price |   hold_bars | note                                  |
|:--------------------------|:-----------------------------------------------------|:--------------|------------:|------------:|:--------------------------------------|
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF) | 2026-12-23    |      170.83 |          20 | score 0.61, stop 158.27, level 169.02 |

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      213 |      137 | +3.82% | 66%   | +5.61%   | +0.55%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       50 |       39 | +3.12% | 62%   | +4.71%   | -0.46%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       28 |        0 | +3.06% | 64%   | +3.58%   | +0.35%             |
| jev_pick                  | untested (forward test only)                     |      129 |       78 | +1.87% | 61%   | +2.77%   | -0.33%             |
| jev_skip                  | untested; a fall is the success case             |       19 |       16 | +0.14% | 56%   | +3.35%   | -0.32%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       58 |        8 | +0.39% | 55%   | +2.79%   | -3.40%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 213, closed: 137, open: 76
- closed trades: mean +4.89%, median +5.79%, hit 74%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean +1.85%, hit 52%
- SPY over the same holding periods: mean -1.79% (excess +5.61%)
- beaten-down basket over the same holding periods: mean +3.27% (excess +0.55%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 50, closed: 39, open: 11
- closed trades: mean +2.76%, median +3.72%, hit 62%, best +29.2%, worst -22.2%
- open trades mark-to-market: mean +4.69%, hit 67%
- SPY over the same holding periods: mean -1.59% (excess +4.71%)
- beaten-down basket over the same holding periods: mean +3.58% (excess -0.46%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 28, closed: 0, open: 28
- open trades mark-to-market: mean +3.06%, hit 64%
- SPY over the same holding periods: mean -0.52% (excess +3.58%)
- beaten-down basket over the same holding periods: mean +2.71% (excess +0.35%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 129, closed: 78, open: 51
- closed trades: mean +1.97%, median +1.90%, hit 55%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean +1.72%, hit 71%
- SPY over the same holding periods: mean -0.89% (excess +2.77%)
- beaten-down basket over the same holding periods: mean +2.21% (excess -0.33%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 19, closed: 16, open: 3
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -9.83%, hit 0%
- SPY over the same holding periods: mean -3.21% (excess +3.35%)
- beaten-down basket over the same holding periods: mean +0.46% (excess -0.32%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 58, closed: 8, open: 50
- closed trades: mean -3.07%, median -1.63%, hit 38%, best +12.5%, worst -24.5%
- open trades mark-to-market: mean +0.95%, hit 58%
- SPY over the same holding periods: mean -2.40% (excess +2.79%)
- beaten-down basket over the same holding periods: mean +3.79% (excess -3.40%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             74 |         120 | +21.61% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             69 |         120 | +8.77%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             72 |         120 | -16.13% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-09-29    | 2026-09-30   |      602.02   |             59 |          60 | +3.86%  |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-10-01    | 2026-10-02   |       12.3087 |             57 |          60 | -37.69% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-10-01    | 2026-10-02   |      614      |             57 |          60 | +1.83%  |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-10-02    | 2026-10-05   |       33.4377 |             56 |          60 | -1.28%  |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.22   |             55 |          60 | +5.10%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             51 |          60 | +14.09% |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             51 |          60 | +8.63%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             48 |          60 | -9.26%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             47 |          60 | -14.50% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             46 |         120 | +7.88%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             41 |          60 | +2.89%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             40 |          60 | -10.92% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             39 |          60 | +7.46%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             40 |          60 | -0.02%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             38 |          60 | +8.38%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             38 |          60 | +11.29% |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             38 |          60 | -21.39% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             38 |          60 | +13.25% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             37 |          60 | +0.02%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             37 |          60 | +3.03%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             37 |          60 | +2.16%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             37 |          60 | +0.57%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             36 |          60 | +25.21% |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             36 |          60 | -11.31% |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             37 |         120 | +6.16%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             33 |          60 | +32.80% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.3258 |             33 |          60 | -16.11% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.86   |             33 |          60 | +26.58% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             33 |          60 | +5.26%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             33 |          60 | -25.70% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             34 |         120 | -8.93%  |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             34 |         120 | +1.92%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             34 |         120 | -3.78%  |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             32 |          60 | -22.24% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             32 |          60 | +23.23% |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             32 |          60 | +39.48% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             32 |          60 | +2.37%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             32 |          60 | -1.63%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      104.997  |             32 |          60 | +9.58%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             32 |          60 | +4.39%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             32 |          60 | -2.95%  |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             33 |         120 | +2.64%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             31 |          60 | +32.78% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             32 |         120 | +4.37%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             32 |         120 | -5.16%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             30 |          60 | +3.44%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             30 |          60 | -18.93% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             30 |         120 | +3.15%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             30 |         120 | -11.37% |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             27 |          60 | -16.99% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             27 |          60 | -15.29% |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             27 |         120 | +13.92% |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             27 |         120 | +8.53%  |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             26 |         120 | +37.98% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             24 |          60 | -6.06%  |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             26 |         120 | -7.68%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             25 |         120 | -16.57% |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             23 |          60 | -1.60%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             24 |         120 | -0.52%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             22 |          60 | +3.20%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             21 |          60 | +1.82%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      122.61   |             22 |         120 | +7.41%  |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             20 |          60 | +7.76%  |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             21 |         120 | -1.31%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             20 |         120 | -4.78%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       64.5702 |             20 |         120 | +14.34% |
| early_rally_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-24    | 2026-11-25   |      164.43   |             19 |          20 | +5.05%  |
| early_rally_beaten_down   | [F](https://www.tradingview.com/chart/?symbol=F)         | 2026-11-24    | 2026-11-25   |       11.91   |             19 |          20 | +5.71%  |
| falling_wedge_beaten_down | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             18 |          20 | -2.68%  |
| early_rally_beaten_down   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-11-25    | 2026-11-27   |      352      |             18 |          20 | +0.07%  |
| early_rally_beaten_down   | [JBHT](https://www.tradingview.com/chart/?symbol=JBHT)   | 2026-11-25    | 2026-11-27   |      231.59   |             18 |          20 | -3.02%  |
| early_rally_beaten_down   | [CARR](https://www.tradingview.com/chart/?symbol=CARR)   | 2026-11-25    | 2026-11-27   |       54.57   |             18 |          20 | -7.35%  |
| early_rally_beaten_down   | [MOS](https://www.tradingview.com/chart/?symbol=MOS)     | 2026-11-25    | 2026-11-27   |       20.5414 |             18 |          20 | +9.63%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-25    | 2026-11-27   |       20.3917 |             18 |          20 | -5.80%  |
| jev_pick                  | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             18 |          20 | -2.68%  |
| jev_pick                  | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-25    | 2026-11-27   |      139.45   |             18 |          20 | +0.80%  |
| early_rally_beaten_down   | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-27    | 2026-11-30   |      175.731  |             17 |          20 | -2.11%  |
| early_rally_beaten_down   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-27    | 2026-11-30   |      364.07   |             17 |          20 | +16.44% |
| early_rally_beaten_down   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-27    | 2026-11-30   |       36.5323 |             17 |          20 | -9.64%  |
| early_rally_beaten_down   | [ARE](https://www.tradingview.com/chart/?symbol=ARE)     | 2026-11-27    | 2026-11-30   |       43      |             17 |          20 | -8.37%  |
| jev_pick                  | [PNR](https://www.tradingview.com/chart/?symbol=PNR)     | 2026-11-27    | 2026-11-30   |       73.67   |             17 |          20 | -10.71% |
| falling_wedge_beaten_down | [AMAT](https://www.tradingview.com/chart/?symbol=AMAT)   | 2026-11-30    | 2026-12-01   |      339.23   |             16 |          20 | -10.94% |
| falling_wedge_beaten_down | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-30    | 2026-12-01   |      251.4    |             16 |          20 | +20.39% |
| falling_wedge_beaten_down | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-30    | 2026-12-01   |      149.98   |             16 |          20 | -6.27%  |
| early_rally_beaten_down   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-11-30    | 2026-12-01   |      291.542  |             16 |          20 | -2.07%  |
| early_rally_beaten_down   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-11-30    | 2026-12-01   |      295.062  |             16 |          20 | -1.91%  |
| early_rally_beaten_down   | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-11-30    | 2026-12-01   |       81.16   |             16 |          20 | +1.20%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      339.414  |             15 |          20 | +17.75% |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |             16 |         120 | +3.19%  |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |             15 |          20 | -5.22%  |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |             15 |          20 | -0.75%  |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      339.414  |             15 |          20 | +17.75% |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |             15 |          20 | +2.41%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |             15 |          20 | -4.91%  |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |             15 |          20 | +7.02%  |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |             15 |          20 | -5.92%  |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |             15 |          20 | +5.27%  |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |             15 |          20 | +18.49% |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.8    |             15 |          20 | -6.16%  |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |             15 |          20 | -2.64%  |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |             15 |          20 | -7.52%  |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |             15 |          20 | +29.54% |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |             15 |          20 | +35.18% |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |             15 |          20 | -7.21%  |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.84   |             15 |          20 | +13.05% |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |             15 |          20 | -3.59%  |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |             15 |          20 | +5.70%  |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |             15 |          20 | -0.48%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       79.5579 |             14 |          20 | -0.99%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |             14 |          20 | +1.29%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |             14 |          20 | -5.77%  |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |             14 |          20 | +7.42%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |             13 |          60 | -12.67% |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |             13 |          60 | -6.19%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |             13 |          20 | +10.33% |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |             13 |          20 | +0.56%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.5    |             13 |          20 | +7.16%  |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |             13 |          20 | +1.47%  |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |             13 |          20 | -8.20%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |             13 |          20 | -3.50%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |             13 |          20 | -0.91%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |             12 |          20 | -6.88%  |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |             12 |          20 | -2.24%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       98.616  |             12 |          20 | +1.59%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |             11 |          20 | +5.92%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |             11 |          20 | +10.89% |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |             10 |          20 | +18.05% |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |             10 |          20 | -0.21%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |             10 |          20 | -6.08%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |             10 |          20 | +3.37%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |             10 |          20 | -0.12%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |             10 |          20 | +0.81%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |             10 |          20 | -9.37%  |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      103.581  |             10 |          20 | +11.08% |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |             10 |          20 | +5.23%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |             10 |          20 | -18.18% |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.57   |              9 |          20 | +8.70%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |              9 |          20 | -0.45%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |              9 |          20 | +1.08%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      739.71   |              9 |          20 | +7.12%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |              9 |          20 | -9.06%  |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      338.4    |              9 |          20 | +7.16%  |
| early_rally_beaten_down   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-11    | 2026-12-14   |       62.22   |              7 |          20 | +4.07%  |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-12-11    | 2026-12-14   |      233      |              7 |          20 | +6.27%  |
| jev_pick                  | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-12-11    | 2026-12-14   |      109.46   |              7 |          20 | +7.33%  |
| jev_pick                  | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-11    | 2026-12-14   |       80.5    |              7 |          20 | -1.44%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-11    | 2026-12-14   |       62.5    |              7 |          20 | -1.84%  |
| jev_pick                  | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-11    | 2026-12-14   |      765.26   |              7 |          20 | +0.75%  |
| jev_pick                  | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-11    | 2026-12-14   |      299      |              7 |          20 | -6.80%  |
| jev_pick                  | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-11    | 2026-12-14   |       94.86   |              7 |          20 | +8.63%  |
| jev_pick                  | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-11    | 2026-12-14   |       49.68   |              7 |          20 | +3.72%  |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-11    | 2026-12-14   |      336.87   |              7 |          20 | +7.64%  |
| jev_pick                  | [CEG](https://www.tradingview.com/chart/?symbol=CEG)     | 2026-12-11    | 2026-12-14   |      225.755  |              7 |          20 | +24.76% |
| jev_pick                  | [OXY](https://www.tradingview.com/chart/?symbol=OXY)     | 2026-12-11    | 2026-12-14   |       50.37   |              7 |          20 | +3.10%  |
| falling_wedge_beaten_down | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-15    | 2026-12-16   |      106.62   |              5 |          20 | +7.92%  |
| insider_buy_beaten_down   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-12-10    | 2026-12-11   |     1443.77   |              8 |         120 | +5.10%  |
| newsday                   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-16    | 2026-12-17   |      291      |              4 |          60 | +4.00%  |
| insider_buy_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-15    | 2026-12-16   |      737      |              5 |         120 | +10.55% |
| early_rally_beaten_down   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-16    | 2026-12-17   |      111.53   |              4 |          20 | +3.17%  |
| early_rally_beaten_down   | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-16    | 2026-12-17   |      165.11   |              4 |          20 | -0.32%  |
| early_rally_beaten_down   | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-16    | 2026-12-17   |      116.85   |              4 |          20 | +0.83%  |
| early_rally_beaten_down   | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-16    | 2026-12-17   |      654.18   |              4 |          20 | -1.56%  |
| early_rally_beaten_down   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-16    | 2026-12-17   |      106.39   |              4 |          20 | +2.26%  |
| newsday                   | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-17    | 2026-12-18   |       66.25   |              3 |          60 | -4.42%  |
| falling_wedge_beaten_down | [BAC](https://www.tradingview.com/chart/?symbol=BAC)     | 2026-12-17    | 2026-12-18   |       46.24   |              3 |          20 | +1.41%  |
| insider_buy_beaten_down   | [NTRS](https://www.tradingview.com/chart/?symbol=NTRS)   | 2026-12-16    | 2026-12-17   |      152.24   |              4 |         120 | +2.30%  |
| early_rally_beaten_down   | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-17    | 2026-12-18   |      232.78   |              3 |          20 | -8.94%  |
| early_rally_beaten_down   | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-17    | 2026-12-18   |      186.5    |              3 |          20 | +0.59%  |
| early_rally_beaten_down   | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-17    | 2026-12-18   |       69.97   |              3 |          20 | -0.93%  |
| early_rally_beaten_down   | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-17    | 2026-12-18   |      250.28   |              3 |          20 | -9.55%  |
| early_rally_beaten_down   | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-17    | 2026-12-18   |     1393.92   |              3 |          20 | -2.07%  |
| early_rally_beaten_down   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-12-17    | 2026-12-18   |      166.17   |              3 |          20 | -1.19%  |
| early_rally_beaten_down   | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              3 |          20 | +9.69%  |
| early_rally_beaten_down   | [DELL](https://www.tradingview.com/chart/?symbol=DELL)   | 2026-12-17    | 2026-12-18   |      344.39   |              3 |          20 | +4.76%  |
| jev_pick                  | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-12-17    | 2026-12-18   |      280.5    |              3 |          20 | -6.69%  |
| jev_pick                  | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-17    | 2026-12-18   |      119.06   |              3 |          20 | -1.04%  |
| jev_pick                  | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              3 |          20 | +9.69%  |
| jev_skip                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-17    | 2026-12-18   |      307.22   |              3 |          20 | -1.49%  |
| early_rally_beaten_down   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-12-18    | 2026-12-21   |      437.85   |              3 |          20 | +1.18%  |
| early_rally_beaten_down   | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-18    | 2026-12-21   |      172.5    |              2 |          20 | +0.73%  |
| early_rally_beaten_down   | [BKNG](https://www.tradingview.com/chart/?symbol=BKNG)   | 2026-12-18    | 2026-12-21   |      152.41   |              2 |          20 | -0.78%  |
| early_rally_beaten_down   | [ALB](https://www.tradingview.com/chart/?symbol=ALB)     | 2026-12-21    | 2026-12-23   |       83.76   |              1 |          20 | -1.46%  |
| early_rally_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-23   |      572      |              1 |          20 | +2.52%  |
| early_rally_beaten_down   | [APTV](https://www.tradingview.com/chart/?symbol=APTV)   | 2026-12-21    | 2026-12-23   |       36.92   |              1 |          20 | +1.06%  |
| early_rally_beaten_down   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-12-21    | 2026-12-23   |      152.519  |              1 |          20 | -1.19%  |
| jev_pick                  | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-12-21    | 2026-12-23   |      172.36   |              1 |          20 | +0.22%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-21    | 2026-12-23   |      398.24   |              1 |          20 | +1.17%  |
| jev_pick                  | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-21    | 2026-12-23   |      795.96   |              1 |          20 | +2.36%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-12-21    | 2026-12-23   |      130.15   |              1 |          20 | +1.19%  |
| jev_pick                  | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-23   |      572      |              1 |          20 | +2.52%  |
| jev_pick                  | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-21    | 2026-12-23   |      114.245  |              1 |          20 | +1.06%  |
| jev_pick                  | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-21    | 2026-12-23   |       63.52   |              1 |          20 | +1.94%  |
| jev_pick                  | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-21    | 2026-12-23   |      269.15   |              1 |          20 | +1.94%  |
| jev_pick                  | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-21    | 2026-12-23   |     1167.81   |              1 |          20 | +3.43%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-21    | 2026-12-23   |      184.22   |              1 |          20 | +1.83%  |
| jev_pick                  | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-21    | 2026-12-23   |      148.22   |              1 |          20 | -0.20%  |
| jev_pick                  | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-12-21    | 2026-12-23   |       82.3    |              1 |          20 | -0.21%  |
| jev_pick                  | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-21    | 2026-12-23   |      171.11   |              1 |          20 | +1.55%  |
| jev_pick                  | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-21    | 2026-12-23   |      204.25   |              1 |          20 | +3.78%  |
| jev_pick                  | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-21    | 2026-12-23   |       67.25   |              1 |          20 | +3.08%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-12-21    | 2026-12-23   |      584.15   |              1 |          20 | +3.76%  |
| jev_pick                  | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-21    | 2026-12-23   |       83.71   |              1 |          20 | +1.86%  |
| jev_pick                  | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-21    | 2026-12-23   |      619.045  |              1 |          20 | +4.03%  |
| jev_pick                  | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-21    | 2026-12-23   |      158.01   |              1 |          20 | +4.16%  |
| jev_pick                  | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-21    | 2026-12-23   |      105.23   |              1 |          20 | +3.68%  |
| jev_pick                  | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-21    | 2026-12-23   |      219.17   |              1 |          20 | +3.29%  |
| jev_pick                  | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-21    | 2026-12-23   |      107.85   |              1 |          20 | +0.87%  |
| jev_pick                  | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-21    | 2026-12-23   |      677      |              1 |          20 | +2.21%  |
| jev_pick                  | [TPR](https://www.tradingview.com/chart/?symbol=TPR)     | 2026-12-21    | 2026-12-23   |      122      |              1 |          20 | +0.62%  |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-22    | nan          |      nan      |            nan |          20 |         |
| insider_buy_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-21    | 2026-12-23   |       65.46   |              1 |         120 | +2.12%  |
| early_rally_beaten_down   | [MAA](https://www.tradingview.com/chart/?symbol=MAA)     | 2026-12-22    | nan          |      nan      |            nan |          20 |         |
| jev_pick                  | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-22    | nan          |      nan      |            nan |          20 |         |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-12-22    | nan          |      nan      |            nan |          20 |         |
| jev_skip                  | [TAP](https://www.tradingview.com/chart/?symbol=TAP)     | 2026-12-22    | nan          |      nan      |            nan |          20 |         |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-23    |              |               |            nan |          20 |         |