# Forward-test journal - 2026-12-21

Data through 2026-12-21; 518 of 518 symbols loaded.

## New signals today (4)

| rule                    | symbol                                                 | signal_date   |   ref_price |   hold_bars | note                                                   |
|:------------------------|:-------------------------------------------------------|:--------------|------------:|------------:|:-------------------------------------------------------|
| early_rally_beaten_down | [ALB](https://www.tradingview.com/chart/?symbol=ALB)   | 2026-12-21    |       84.24 |          20 | rsi_turn; day +3.6%, 10d +0.3%, 6m -43%, vs MA200 -37% |
| early_rally_beaten_down | [CAT](https://www.tradingview.com/chart/?symbol=CAT)   | 2026-12-21    |      581.44 |          20 | rsi_turn; day +1.8%, 10d +3.1%, 6m -41%, vs MA200 -26% |
| early_rally_beaten_down | [APTV](https://www.tradingview.com/chart/?symbol=APTV) | 2026-12-21    |       37.59 |          20 | rsi_turn; day +3.7%, 10d +2.2%, 6m -39%, vs MA200 -29% |
| early_rally_beaten_down | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR) | 2026-12-21    |      153.15 |          20 | rsi_turn; day +2.4%, 10d +4.1%, 6m -39%, vs MA200 -25% |

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      212 |      136 | +4.20% | 68%   | +6.19%   | +0.67%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       48 |       38 | +3.36% | 62%   | +5.04%   | -0.36%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       27 |        0 | +2.91% | 63%   | +3.88%   | -0.18%             |
| jev_pick                  | untested (forward test only)                     |      103 |       76 | +2.00% | 56%   | +3.40%   | -0.61%             |
| jev_skip                  | untested; a fall is the success case             |       18 |       16 | +0.27% | 61%   | +3.52%   | -0.24%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       58 |        8 | +0.29% | 55%   | +3.03%   | -3.54%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 212, closed: 136, open: 76
- closed trades: mean +4.93%, median +5.81%, hit 74%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean +2.83%, hit 57%
- SPY over the same holding periods: mean -1.98% (excess +6.19%)
- beaten-down basket over the same holding periods: mean +3.54% (excess +0.67%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 48, closed: 38, open: 10
- closed trades: mean +2.55%, median +3.50%, hit 61%, best +29.2%, worst -22.2%
- open trades mark-to-market: mean +6.45%, hit 70%
- SPY over the same holding periods: mean -1.68% (excess +5.04%)
- beaten-down basket over the same holding periods: mean +3.72% (excess -0.36%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 27, closed: 0, open: 27
- open trades mark-to-market: mean +2.91%, hit 63%
- SPY over the same holding periods: mean -0.97% (excess +3.88%)
- beaten-down basket over the same holding periods: mean +3.09% (excess -0.18%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 103, closed: 76, open: 27
- closed trades: mean +1.96%, median +1.90%, hit 55%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean +2.10%, hit 59%
- SPY over the same holding periods: mean -1.40% (excess +3.40%)
- beaten-down basket over the same holding periods: mean +2.60% (excess -0.61%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 18, closed: 16, open: 2
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -8.68%, hit 50%
- SPY over the same holding periods: mean -3.25% (excess +3.52%)
- beaten-down basket over the same holding periods: mean +0.51% (excess -0.24%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 58, closed: 8, open: 50
- closed trades: mean -3.07%, median -1.63%, hit 38%, best +12.5%, worst -24.5%
- open trades mark-to-market: mean +0.83%, hit 58%
- SPY over the same holding periods: mean -2.74% (excess +3.03%)
- beaten-down basket over the same holding periods: mean +3.83% (excess -3.54%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             73 |         120 | +19.91% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             68 |         120 | +6.66%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             71 |         120 | -17.22% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-09-29    | 2026-09-30   |      602.02   |             58 |          60 | +2.00%  |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-10-01    | 2026-10-02   |       12.3087 |             56 |          60 | -36.96% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-10-01    | 2026-10-02   |      614      |             56 |          60 | +0.01%  |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-10-02    | 2026-10-05   |       33.4377 |             55 |          60 | -3.13%  |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.22   |             54 |          60 | +2.80%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             50 |          60 | +13.46% |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             50 |          60 | +5.88%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             47 |          60 | -10.70% |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             46 |          60 | -15.85% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             45 |         120 | +5.67%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             40 |          60 | +3.70%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             39 |          60 | -12.60% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             38 |          60 | +6.09%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             38 |          60 | -0.68%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             37 |          60 | +7.07%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             37 |          60 | +8.92%  |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             37 |          60 | -17.98% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             37 |          60 | +19.65% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             36 |          60 | +0.33%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             36 |          60 | +3.30%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             36 |          60 | +2.29%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             36 |          60 | +0.78%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             35 |          60 | +23.02% |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             35 |          60 | -9.48%  |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             36 |         120 | +4.81%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             32 |          60 | +33.15% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.3258 |             32 |          60 | -16.29% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.86   |             32 |          60 | +27.42% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             32 |          60 | +5.02%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             32 |          60 | -24.50% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             33 |         120 | -8.94%  |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             33 |         120 | +2.73%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             33 |         120 | -4.60%  |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             31 |          60 | -18.20% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             31 |          60 | +22.82% |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             31 |          60 | +39.39% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             31 |          60 | +2.97%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             31 |          60 | -3.48%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      104.997  |             31 |          60 | +6.83%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             31 |          60 | +3.13%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             31 |          60 | -1.45%  |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             32 |         120 | +4.76%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             30 |          60 | +39.61% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             31 |         120 | +3.94%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             31 |         120 | -5.79%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             29 |          60 | +5.30%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             29 |          60 | -18.57% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             29 |         120 | +1.91%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             29 |         120 | -11.60% |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             26 |          60 | -16.62% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             26 |          60 | -14.29% |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             26 |         120 | +23.85% |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             26 |         120 | +8.86%  |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             25 |         120 | +40.17% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             23 |          60 | -7.82%  |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             25 |         120 | -10.03% |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             24 |         120 | -15.59% |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             22 |          60 | -2.22%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             23 |         120 | -0.17%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             21 |          60 | +0.75%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             20 |          60 | +0.89%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      122.61   |             21 |         120 | +5.02%  |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             19 |          60 | +7.90%  |
| falling_wedge_beaten_down | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-23    | 2026-11-24   |      169.09   |             19 |          20 | +16.62% |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             20 |         120 | -3.16%  |
| early_rally_beaten_down   | [APO](https://www.tradingview.com/chart/?symbol=APO)     | 2026-11-23    | 2026-11-24   |      116.18   |             19 |          20 | -0.14%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-23    | 2026-11-24   |      139.38   |             19 |          20 | -2.19%  |
| jev_pick                  | [STLD](https://www.tradingview.com/chart/?symbol=STLD)   | 2026-11-23    | 2026-11-24   |      211.71   |             19 |          20 | +1.79%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             19 |         120 | -4.68%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       64.5702 |             19 |         120 | +14.11% |
| early_rally_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-24    | 2026-11-25   |      164.43   |             18 |          20 | +5.38%  |
| early_rally_beaten_down   | [F](https://www.tradingview.com/chart/?symbol=F)         | 2026-11-24    | 2026-11-25   |       11.91   |             18 |          20 | +4.95%  |
| falling_wedge_beaten_down | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             17 |          20 | -4.13%  |
| early_rally_beaten_down   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-11-25    | 2026-11-27   |      352      |             17 |          20 | -1.14%  |
| early_rally_beaten_down   | [JBHT](https://www.tradingview.com/chart/?symbol=JBHT)   | 2026-11-25    | 2026-11-27   |      231.59   |             17 |          20 | -4.67%  |
| early_rally_beaten_down   | [CARR](https://www.tradingview.com/chart/?symbol=CARR)   | 2026-11-25    | 2026-11-27   |       54.57   |             17 |          20 | -9.35%  |
| early_rally_beaten_down   | [MOS](https://www.tradingview.com/chart/?symbol=MOS)     | 2026-11-25    | 2026-11-27   |       20.5414 |             17 |          20 | +7.00%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-25    | 2026-11-27   |       20.3917 |             17 |          20 | -8.20%  |
| jev_pick                  | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      176.76   |             17 |          20 | -4.13%  |
| jev_pick                  | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-25    | 2026-11-27   |      139.45   |             17 |          20 | +5.44%  |
| early_rally_beaten_down   | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-27    | 2026-11-30   |      175.731  |             16 |          20 | -3.57%  |
| early_rally_beaten_down   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-27    | 2026-11-30   |      364.07   |             16 |          20 | +22.44% |
| early_rally_beaten_down   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-27    | 2026-11-30   |       36.5323 |             16 |          20 | -11.34% |
| early_rally_beaten_down   | [ARE](https://www.tradingview.com/chart/?symbol=ARE)     | 2026-11-27    | 2026-11-30   |       43      |             16 |          20 | -8.42%  |
| jev_pick                  | [PNR](https://www.tradingview.com/chart/?symbol=PNR)     | 2026-11-27    | 2026-11-30   |       73.67   |             16 |          20 | -10.91% |
| falling_wedge_beaten_down | [AMAT](https://www.tradingview.com/chart/?symbol=AMAT)   | 2026-11-30    | 2026-12-01   |      339.23   |             15 |          20 | -6.33%  |
| falling_wedge_beaten_down | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-30    | 2026-12-01   |      251.4    |             15 |          20 | +23.89% |
| falling_wedge_beaten_down | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-30    | 2026-12-01   |      149.98   |             15 |          20 | -1.96%  |
| early_rally_beaten_down   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-11-30    | 2026-12-01   |      291.542  |             15 |          20 | -1.95%  |
| early_rally_beaten_down   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-11-30    | 2026-12-01   |      295.062  |             15 |          20 | -1.66%  |
| early_rally_beaten_down   | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-11-30    | 2026-12-01   |       81.16   |             15 |          20 | +2.30%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |             14 |          20 | +17.57% |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |             15 |         120 | +2.22%  |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |             14 |          20 | -3.81%  |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |             14 |          20 | +0.04%  |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.04   |             14 |          20 | +17.57% |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |             14 |          20 | +2.17%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |             14 |          20 | +1.73%  |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |             14 |          20 | +9.83%  |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |             14 |          20 | -1.84%  |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |             14 |          20 | +2.25%  |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |             14 |          20 | +21.94% |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.8    |             14 |          20 | -1.84%  |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |             14 |          20 | -3.04%  |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |             14 |          20 | -7.52%  |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |             14 |          20 | +29.94% |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |             14 |          20 | +36.84% |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |             14 |          20 | -8.58%  |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.84   |             14 |          20 | +13.80% |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |             14 |          20 | -3.26%  |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |             14 |          20 | +11.19% |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |             14 |          20 | -1.68%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       79.5579 |             13 |          20 | -1.90%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |             13 |          20 | +5.93%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |             13 |          20 | -7.03%  |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |             13 |          20 | +6.42%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |             12 |          60 | -17.55% |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |             12 |          60 | -6.64%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |             12 |          20 | +8.59%  |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |             12 |          20 | -2.15%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.5    |             12 |          20 | +11.19% |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |             12 |          20 | +2.39%  |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |             12 |          20 | -8.47%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |             12 |          20 | -4.73%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |             12 |          20 | -2.00%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |             11 |          20 | -2.04%  |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |             11 |          20 | -2.24%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       98.616  |             11 |          20 | -0.90%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |             10 |          20 | +6.31%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |             10 |          20 | +9.89%  |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |              9 |          20 | +15.98% |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |              9 |          20 | -0.10%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |              9 |          20 | -6.70%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |              9 |          20 | +3.72%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |              9 |          20 | -2.50%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |              9 |          20 | -1.24%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |              9 |          20 | -8.03%  |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      103.581  |              9 |          20 | +8.29%  |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |              9 |          20 | +8.58%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |              9 |          20 | -18.75% |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.57   |              8 |          20 | +5.88%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |              8 |          20 | +6.01%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |              8 |          20 | +1.21%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      739.71   |              8 |          20 | +2.47%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |              8 |          20 | +5.20%  |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      338.4    |              8 |          20 | +8.81%  |
| early_rally_beaten_down   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-11    | 2026-12-14   |       62.22   |              6 |          20 | +1.37%  |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-12-11    | 2026-12-14   |      233      |              6 |          20 | +5.80%  |
| jev_pick                  | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-12-11    | 2026-12-14   |      109.46   |              6 |          20 | +9.03%  |
| jev_pick                  | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-11    | 2026-12-14   |       80.5    |              6 |          20 | -1.73%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-11    | 2026-12-14   |       62.5    |              6 |          20 | -2.10%  |
| jev_pick                  | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-11    | 2026-12-14   |      765.26   |              6 |          20 | +4.54%  |
| jev_pick                  | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-11    | 2026-12-14   |      299      |              6 |          20 | +7.83%  |
| jev_pick                  | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-11    | 2026-12-14   |       94.86   |              6 |          20 | +7.65%  |
| jev_pick                  | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-11    | 2026-12-14   |       49.68   |              6 |          20 | +3.72%  |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-11    | 2026-12-14   |      336.87   |              6 |          20 | +9.31%  |
| jev_pick                  | [CEG](https://www.tradingview.com/chart/?symbol=CEG)     | 2026-12-11    | 2026-12-14   |      225.755  |              6 |          20 | +24.35% |
| jev_pick                  | [OXY](https://www.tradingview.com/chart/?symbol=OXY)     | 2026-12-11    | 2026-12-14   |       50.37   |              6 |          20 | +1.21%  |
| falling_wedge_beaten_down | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-15    | 2026-12-16   |      106.62   |              4 |          20 | +5.21%  |
| insider_buy_beaten_down   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-12-10    | 2026-12-11   |     1443.77   |              7 |         120 | +3.12%  |
| newsday                   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-16    | 2026-12-17   |      291      |              3 |          60 | +7.03%  |
| insider_buy_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-15    | 2026-12-16   |      737      |              4 |         120 | +11.56% |
| early_rally_beaten_down   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-16    | 2026-12-17   |      111.53   |              3 |          20 | +0.57%  |
| early_rally_beaten_down   | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-16    | 2026-12-17   |      165.11   |              3 |          20 | +5.93%  |
| early_rally_beaten_down   | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-16    | 2026-12-17   |      116.85   |              3 |          20 | +3.53%  |
| early_rally_beaten_down   | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-16    | 2026-12-17   |      654.18   |              3 |          20 | +5.29%  |
| early_rally_beaten_down   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-16    | 2026-12-17   |      106.39   |              3 |          20 | +2.53%  |
| newsday                   | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-17    | 2026-12-18   |       66.25   |              2 |          60 | -5.09%  |
| falling_wedge_beaten_down | [BAC](https://www.tradingview.com/chart/?symbol=BAC)     | 2026-12-17    | 2026-12-18   |       46.24   |              2 |          20 | +1.43%  |
| insider_buy_beaten_down   | [NTRS](https://www.tradingview.com/chart/?symbol=NTRS)   | 2026-12-16    | 2026-12-17   |      152.24   |              3 |         120 | +1.13%  |
| early_rally_beaten_down   | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-17    | 2026-12-18   |      232.78   |              2 |          20 | -3.56%  |
| early_rally_beaten_down   | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-17    | 2026-12-18   |      186.5    |              2 |          20 | +5.74%  |
| early_rally_beaten_down   | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-17    | 2026-12-18   |       69.97   |              2 |          20 | +1.57%  |
| early_rally_beaten_down   | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-17    | 2026-12-18   |      250.28   |              2 |          20 | -2.39%  |
| early_rally_beaten_down   | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-17    | 2026-12-18   |     1393.92   |              2 |          20 | +1.05%  |
| early_rally_beaten_down   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-12-17    | 2026-12-18   |      166.17   |              2 |          20 | -0.61%  |
| early_rally_beaten_down   | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              2 |          20 | +5.88%  |
| early_rally_beaten_down   | [DELL](https://www.tradingview.com/chart/?symbol=DELL)   | 2026-12-17    | 2026-12-18   |      344.39   |              2 |          20 | +3.28%  |
| jev_pick                  | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-12-17    | 2026-12-18   |      280.5    |              2 |          20 | +1.44%  |
| jev_pick                  | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-17    | 2026-12-18   |      119.06   |              2 |          20 | +1.61%  |
| jev_pick                  | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              2 |          20 | +5.88%  |
| jev_skip                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-17    | 2026-12-18   |      307.22   |              2 |          20 | +1.38%  |
| early_rally_beaten_down   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-12-18    | 2026-12-21   |      437.85   |              1 |          20 | +0.52%  |
| early_rally_beaten_down   | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-18    | 2026-12-21   |      172.5    |              1 |          20 | -0.05%  |
| early_rally_beaten_down   | [BKNG](https://www.tradingview.com/chart/?symbol=BKNG)   | 2026-12-18    | 2026-12-21   |      152.41   |              1 |          20 | -0.76%  |
| early_rally_beaten_down   | [ALB](https://www.tradingview.com/chart/?symbol=ALB)     | 2026-12-21    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [APTV](https://www.tradingview.com/chart/?symbol=APTV)   | 2026-12-21    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-12-21    |              |               |            nan |          20 |         |