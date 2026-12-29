# Forward-test journal - 2026-12-29

Data through 2026-12-28; 518 of 518 symbols loaded.

## New signals today (5)

| rule                    | symbol                                                 | signal_date   |   ref_price |   hold_bars | note                                                   |
|:------------------------|:-------------------------------------------------------|:--------------|------------:|------------:|:-------------------------------------------------------|
| early_rally_beaten_down | [FIS](https://www.tradingview.com/chart/?symbol=FIS)   | 2026-12-28    |       25.16 |          20 | thrust; day +0.6%, 10d +12.0%, 6m -33%, vs MA200 -33%  |
| early_rally_beaten_down | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA) | 2026-12-28    |      141.85 |          20 | thrust; day +0.0%, 10d +11.2%, 6m -27%, vs MA200 -28%  |
| early_rally_beaten_down | [UNH](https://www.tradingview.com/chart/?symbol=UNH)   | 2026-12-28    |      355.21 |          20 | rsi_turn; day +1.4%, 10d +4.0%, 6m -14%, vs MA200 -5%  |
| early_rally_beaten_down | [LULU](https://www.tradingview.com/chart/?symbol=LULU) | 2026-12-28    |       99.08 |          20 | rsi_turn; day +3.0%, 10d +3.6%, 6m -13%, vs MA200 -17% |
| early_rally_beaten_down | [FRT](https://www.tradingview.com/chart/?symbol=FRT)   | 2026-12-28    |      110.93 |          20 | rsi_turn; day +0.5%, 10d +1.1%, 6m -10%, vs MA200 -2%  |

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      218 |      147 | +3.82% | 68%   | +5.40%   | +0.41%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       50 |       40 | +3.07% | 62%   | +4.47%   | -0.47%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       28 |        0 | +3.67% | 64%   | +3.63%   | +0.45%             |
| jev_pick                  | untested (forward test only)                     |      131 |       82 | +1.72% | 60%   | +2.36%   | -0.63%             |
| jev_skip                  | untested; a fall is the success case             |       19 |       16 | +0.16% | 58%   | +3.07%   | -0.42%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       58 |       11 | +1.05% | 59%   | +2.98%   | -3.21%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 218, closed: 147, open: 71
- closed trades: mean +4.66%, median +5.71%, hit 72%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean +1.94%, hit 59%
- SPY over the same holding periods: mean -1.58% (excess +5.40%)
- beaten-down basket over the same holding periods: mean +3.41% (excess +0.41%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 50, closed: 40, open: 10
- closed trades: mean +2.62%, median +3.50%, hit 60%, best +29.2%, worst -22.2%
- open trades mark-to-market: mean +4.86%, hit 70%
- SPY over the same holding periods: mean -1.40% (excess +4.47%)
- beaten-down basket over the same holding periods: mean +3.54% (excess -0.47%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 28, closed: 0, open: 28
- open trades mark-to-market: mean +3.67%, hit 64%
- SPY over the same holding periods: mean +0.04% (excess +3.63%)
- beaten-down basket over the same holding periods: mean +3.22% (excess +0.45%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 131, closed: 82, open: 49
- closed trades: mean +1.63%, median +1.16%, hit 52%, best +26.9%, worst -23.7%
- open trades mark-to-market: mean +1.88%, hit 71%
- SPY over the same holding periods: mean -0.64% (excess +2.36%)
- beaten-down basket over the same holding periods: mean +2.35% (excess -0.63%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 19, closed: 16, open: 3
- closed trades: mean +1.39%, median +0.52%, hit 62%, best +28.5%, worst -11.5%
- open trades mark-to-market: mean -6.36%, hit 33%
- SPY over the same holding periods: mean -2.91% (excess +3.07%)
- beaten-down basket over the same holding periods: mean +0.58% (excess -0.42%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 58, closed: 11, open: 47
- closed trades: mean -4.86%, median -1.27%, hit 45%, best +12.5%, worst -37.0%
- open trades mark-to-market: mean +2.43%, hit 62%
- SPY over the same holding periods: mean -1.93% (excess +2.98%)
- beaten-down basket over the same holding periods: mean +4.26% (excess -3.21%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             77 |         120 | +23.50% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             72 |         120 | +7.69%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             75 |         120 | -16.62% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-10-02    | 2026-10-05   |       33.4377 |             59 |          60 | +0.75%  |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.22   |             58 |          60 | +5.15%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             54 |          60 | +15.28% |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             54 |          60 | +9.97%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             51 |          60 | -5.93%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             50 |          60 | -11.36% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      129.492  |             49 |         120 | +9.15%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             44 |          60 | +1.02%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             43 |          60 | -11.02% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             42 |          60 | +8.57%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             42 |          60 | +0.98%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             41 |          60 | +9.56%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             41 |          60 | +12.51% |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             41 |          60 | -21.13% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             41 |          60 | +14.99% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             40 |          60 | +0.75%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      280.903  |             40 |          60 | +3.30%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.472  |             40 |          60 | +2.25%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             40 |          60 | +1.38%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             39 |          60 | +21.55% |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             39 |          60 | -10.64% |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             40 |         120 | +7.26%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             36 |          60 | +31.49% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.3258 |             36 |          60 | -14.21% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.679  |             36 |          60 | +26.84% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             36 |          60 | +7.78%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             36 |          60 | -26.07% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             37 |         120 | -8.62%  |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             37 |         120 | +3.35%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             37 |         120 | -3.80%  |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             35 |          60 | -21.89% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             35 |          60 | +24.03% |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             35 |          60 | +40.21% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      160.389  |             35 |          60 | +2.51%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             35 |          60 | -1.74%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      104.997  |             35 |          60 | +10.36% |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             35 |          60 | +4.92%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      373.632  |             35 |          60 | -3.00%  |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             36 |         120 | +3.42%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             34 |          60 | +35.30% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             35 |         120 | +5.25%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             35 |         120 | -4.03%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             33 |          60 | +4.96%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.692  |             33 |          60 | -18.33% |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             33 |         120 | +3.68%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             33 |         120 | -9.36%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.639  |             30 |          60 | -16.38% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             30 |          60 | -14.40% |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             30 |         120 | +9.68%  |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             30 |         120 | +9.32%  |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             29 |         120 | +37.76% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             27 |          60 | -4.12%  |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       20.8075 |             29 |         120 | -6.33%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             28 |         120 | -15.70% |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |             26 |          60 | -2.11%  |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             27 |         120 | -0.46%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |             25 |          60 | +2.58%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |             24 |          60 | +2.15%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      122.61   |             25 |         120 | +8.65%  |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |             23 |          60 | +10.24% |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |             24 |         120 | -0.03%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |             23 |         120 | -2.95%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       64.5702 |             23 |         120 | +14.93% |
| falling_wedge_beaten_down | [AMAT](https://www.tradingview.com/chart/?symbol=AMAT)   | 2026-11-30    | 2026-12-01   |      339.23   |             19 |          20 | -10.39% |
| falling_wedge_beaten_down | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-30    | 2026-12-01   |      251.4    |             19 |          20 | +18.50% |
| falling_wedge_beaten_down | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-30    | 2026-12-01   |      149.98   |             19 |          20 | -5.48%  |
| early_rally_beaten_down   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-11-30    | 2026-12-01   |      291.542  |             19 |          20 | -1.98%  |
| early_rally_beaten_down   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-11-30    | 2026-12-01   |      295.062  |             19 |          20 | -1.66%  |
| early_rally_beaten_down   | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-11-30    | 2026-12-01   |       81.16   |             19 |          20 | +0.81%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      339.414  |             18 |          20 | +19.06% |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |             19 |         120 | +0.56%  |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |             18 |          20 | -6.98%  |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |             18 |          20 | -2.54%  |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      339.414  |             18 |          20 | +19.06% |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |             18 |          20 | +2.46%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |             18 |          20 | -7.71%  |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |             18 |          20 | +7.12%  |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |             18 |          20 | -5.62%  |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |             18 |          20 | +7.15%  |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |             18 |          20 | +16.63% |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.8    |             18 |          20 | -5.37%  |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |             18 |          20 | -1.81%  |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |             18 |          20 | -7.20%  |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |             18 |          20 | +30.63% |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |             18 |          20 | +35.39% |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |             18 |          20 | -5.20%  |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.637  |             18 |          20 | +13.28% |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |             18 |          20 | -3.53%  |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |             18 |          20 | +3.82%  |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |             18 |          20 | +0.02%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    | 2026-12-03   |       79.5579 |             17 |          20 | -0.49%  |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    | 2026-12-03   |      192.72   |             17 |          20 | +0.94%  |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    | 2026-12-03   |       49.22   |             17 |          20 | -3.70%  |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    | 2026-12-03   |       70.525  |             17 |          20 | +4.69%  |
| newsday                   | [MSTR](https://www.tradingview.com/chart/?symbol=MSTR)   | 2026-12-03    | 2026-12-04   |       70.32   |             16 |          60 | -9.56%  |
| newsday                   | [HRL](https://www.tradingview.com/chart/?symbol=HRL)     | 2026-12-03    | 2026-12-04   |       19.72   |             16 |          60 | -4.01%  |
| early_rally_beaten_down   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-03    | 2026-12-04   |       50.52   |             16 |          20 | +14.39% |
| early_rally_beaten_down   | [CMI](https://www.tradingview.com/chart/?symbol=CMI)     | 2026-12-03    | 2026-12-04   |      449.78   |             16 |          20 | +0.75%  |
| early_rally_beaten_down   | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-03    | 2026-12-04   |      719.358  |             16 |          20 | +3.74%  |
| early_rally_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-03    | 2026-12-04   |      802.98   |             16 |          20 | +1.63%  |
| early_rally_beaten_down   | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-03    | 2026-12-04   |       86.43   |             16 |          20 | -7.45%  |
| early_rally_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-12-03    | 2026-12-04   |      100.88   |             16 |          20 | -2.50%  |
| early_rally_beaten_down   | [EIX](https://www.tradingview.com/chart/?symbol=EIX)     | 2026-12-03    | 2026-12-04   |       64.95   |             16 |          20 | +0.05%  |
| early_rally_beaten_down   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-12-04    | 2026-12-07   |       93.765  |             15 |          20 | -6.47%  |
| early_rally_beaten_down   | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-04    | 2026-12-07   |       52.71   |             15 |          20 | -2.35%  |
| early_rally_beaten_down   | [CPT](https://www.tradingview.com/chart/?symbol=CPT)     | 2026-12-04    | 2026-12-07   |       98.616  |             15 |          20 | +3.40%  |
| falling_wedge_beaten_down | [PODD](https://www.tradingview.com/chart/?symbol=PODD)   | 2026-12-07    | 2026-12-08   |      133.92   |             14 |          20 | +7.42%  |
| early_rally_beaten_down   | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-07    | 2026-12-08   |       92.93   |             14 |          20 | +7.52%  |
| early_rally_beaten_down   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-08    | 2026-12-09   |       97.81   |             13 |          20 | +14.59% |
| jev_pick                  | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-12-08    | 2026-12-09   |       87.59   |             13 |          20 | +1.71%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-12-08    | 2026-12-09   |       93.38   |             13 |          20 | -4.96%  |
| jev_pick                  | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-08    | 2026-12-09   |      324.94   |             13 |          20 | +3.43%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-12-08    | 2026-12-09   |       89.99   |             13 |          20 | -0.72%  |
| jev_pick                  | [NOC](https://www.tradingview.com/chart/?symbol=NOC)     | 2026-12-08    | 2026-12-09   |      573.94   |             13 |          20 | +1.10%  |
| jev_pick                  | [DOW](https://www.tradingview.com/chart/?symbol=DOW)     | 2026-12-08    | 2026-12-09   |       28.39   |             13 |          20 | -6.16%  |
| jev_pick                  | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-08    | 2026-12-09   |      103.581  |             13 |          20 | +11.86% |
| jev_pick                  | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-08    | 2026-12-09   |     1297.2    |             13 |          20 | +8.09%  |
| jev_skip                  | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-08    | 2026-12-09   |       77.39   |             13 |          20 | -17.35% |
| falling_wedge_beaten_down | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-09    | 2026-12-10   |       59.57   |             12 |          20 | +8.44%  |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-12-09    | 2026-12-10   |       57.655  |             12 |          20 | -5.98%  |
| early_rally_beaten_down   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-12-09    | 2026-12-10   |      272.82   |             12 |          20 | +3.41%  |
| early_rally_beaten_down   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-12-09    | 2026-12-10   |      739.71   |             12 |          20 | +4.87%  |
| early_rally_beaten_down   | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-09    | 2026-12-10   |      306.46   |             12 |          20 | -9.15%  |
| early_rally_beaten_down   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-09    | 2026-12-10   |      338.4    |             12 |          20 | +7.10%  |
| early_rally_beaten_down   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-11    | 2026-12-14   |       62.22   |             10 |          20 | +3.83%  |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-12-11    | 2026-12-14   |      233      |             10 |          20 | +7.05%  |
| jev_pick                  | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-12-11    | 2026-12-14   |      109.46   |             10 |          20 | +7.15%  |
| jev_pick                  | [CVS](https://www.tradingview.com/chart/?symbol=CVS)     | 2026-12-11    | 2026-12-14   |       80.5    |             10 |          20 | -0.63%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-12-11    | 2026-12-14   |       62.5    |             10 |          20 | +0.38%  |
| jev_pick                  | [MU](https://www.tradingview.com/chart/?symbol=MU)       | 2026-12-11    | 2026-12-14   |      765.109  |             10 |          20 | -2.46%  |
| jev_pick                  | [CDNS](https://www.tradingview.com/chart/?symbol=CDNS)   | 2026-12-11    | 2026-12-14   |      299      |             10 |          20 | -6.88%  |
| jev_pick                  | [ECHO](https://www.tradingview.com/chart/?symbol=ECHO)   | 2026-12-11    | 2026-12-14   |       94.86   |             10 |          20 | +5.33%  |
| jev_pick                  | [FCX](https://www.tradingview.com/chart/?symbol=FCX)     | 2026-12-11    | 2026-12-14   |       49.68   |             10 |          20 | +3.60%  |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-12-11    | 2026-12-14   |      336.87   |             10 |          20 | +7.59%  |
| jev_pick                  | [CEG](https://www.tradingview.com/chart/?symbol=CEG)     | 2026-12-11    | 2026-12-14   |      225.755  |             10 |          20 | +21.84% |
| jev_pick                  | [OXY](https://www.tradingview.com/chart/?symbol=OXY)     | 2026-12-11    | 2026-12-14   |       50.37   |             10 |          20 | +5.34%  |
| falling_wedge_beaten_down | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-15    | 2026-12-16   |      106.62   |              8 |          20 | +8.68%  |
| insider_buy_beaten_down   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-12-10    | 2026-12-11   |     1443.77   |             11 |         120 | +4.97%  |
| newsday                   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-16    | 2026-12-17   |      291      |              7 |          60 | +2.37%  |
| insider_buy_beaten_down   | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-15    | 2026-12-16   |      737      |              8 |         120 | +10.73% |
| early_rally_beaten_down   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-12-16    | 2026-12-17   |      111.53   |              7 |          20 | +3.89%  |
| early_rally_beaten_down   | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-16    | 2026-12-17   |      165.11   |              7 |          20 | -1.94%  |
| early_rally_beaten_down   | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-16    | 2026-12-17   |      116.85   |              7 |          20 | +0.74%  |
| early_rally_beaten_down   | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-16    | 2026-12-17   |      654.18   |              7 |          20 | -3.16%  |
| early_rally_beaten_down   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-16    | 2026-12-17   |      106.39   |              7 |          20 | +1.25%  |
| newsday                   | [LEN](https://www.tradingview.com/chart/?symbol=LEN)     | 2026-12-17    | 2026-12-18   |       66.25   |              6 |          60 | -3.46%  |
| falling_wedge_beaten_down | [BAC](https://www.tradingview.com/chart/?symbol=BAC)     | 2026-12-17    | 2026-12-18   |       46.24   |              6 |          20 | +2.14%  |
| insider_buy_beaten_down   | [NTRS](https://www.tradingview.com/chart/?symbol=NTRS)   | 2026-12-16    | 2026-12-17   |      152.24   |              7 |         120 | +2.80%  |
| early_rally_beaten_down   | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-17    | 2026-12-18   |      232.78   |              6 |          20 | -10.28% |
| early_rally_beaten_down   | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-17    | 2026-12-18   |      186.5    |              6 |          20 | +0.33%  |
| early_rally_beaten_down   | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-17    | 2026-12-18   |       69.97   |              6 |          20 | -1.11%  |
| early_rally_beaten_down   | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-17    | 2026-12-18   |      250.28   |              6 |          20 | -8.88%  |
| early_rally_beaten_down   | [ASML](https://www.tradingview.com/chart/?symbol=ASML)   | 2026-12-17    | 2026-12-18   |     1393.92   |              6 |          20 | +0.59%  |
| early_rally_beaten_down   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-12-17    | 2026-12-18   |      166.17   |              6 |          20 | -1.06%  |
| early_rally_beaten_down   | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              6 |          20 | +7.01%  |
| early_rally_beaten_down   | [DELL](https://www.tradingview.com/chart/?symbol=DELL)   | 2026-12-17    | 2026-12-18   |      344.39   |              6 |          20 | +3.84%  |
| jev_pick                  | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-12-17    | 2026-12-18   |      280.5    |              6 |          20 | -10.16% |
| jev_pick                  | [ORCL](https://www.tradingview.com/chart/?symbol=ORCL)   | 2026-12-17    | 2026-12-18   |      119.06   |              6 |          20 | -1.13%  |
| jev_pick                  | [SMCI](https://www.tradingview.com/chart/?symbol=SMCI)   | 2026-12-17    | 2026-12-18   |       24.98   |              6 |          20 | +7.01%  |
| jev_skip                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-17    | 2026-12-18   |      307.22   |              6 |          20 | -3.03%  |
| early_rally_beaten_down   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-12-18    | 2026-12-21   |      437.85   |              5 |          20 | +2.20%  |
| early_rally_beaten_down   | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-18    | 2026-12-21   |      172.5    |              5 |          20 | +1.84%  |
| early_rally_beaten_down   | [BKNG](https://www.tradingview.com/chart/?symbol=BKNG)   | 2026-12-18    | 2026-12-21   |      152.41   |              5 |          20 | -0.54%  |
| early_rally_beaten_down   | [ALB](https://www.tradingview.com/chart/?symbol=ALB)     | 2026-12-21    | 2026-12-22   |       82.39   |              4 |          20 | +0.27%  |
| early_rally_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-22   |      568      |              4 |          20 | +3.22%  |
| early_rally_beaten_down   | [APTV](https://www.tradingview.com/chart/?symbol=APTV)   | 2026-12-21    | 2026-12-22   |       37.49   |              4 |          20 | +0.64%  |
| early_rally_beaten_down   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-12-21    | 2026-12-22   |      150.45   |              4 |          20 | -0.32%  |
| jev_pick                  | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-12-21    | 2026-12-22   |      173.35   |              4 |          20 | +0.37%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-21    | 2026-12-22   |      394.2    |              4 |          20 | +2.72%  |
| jev_pick                  | [GEV](https://www.tradingview.com/chart/?symbol=GEV)     | 2026-12-21    | 2026-12-22   |      791.09   |              4 |          20 | +3.16%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-12-21    | 2026-12-22   |      129.55   |              4 |          20 | +2.83%  |
| jev_pick                  | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-12-21    | 2026-12-22   |      568      |              4 |          20 | +3.22%  |
| jev_pick                  | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-12-21    | 2026-12-22   |      111.495  |              4 |          20 | +0.52%  |
| jev_pick                  | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-12-21    | 2026-12-22   |       63.33   |              4 |          20 | +2.01%  |
| jev_pick                  | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-21    | 2026-12-22   |      276.5    |              4 |          20 | -3.69%  |
| jev_pick                  | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-21    | 2026-12-22   |     1183.18   |              4 |          20 | +0.24%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-12-21    | 2026-12-22   |      186.36   |              4 |          20 | +0.41%  |
| jev_pick                  | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-21    | 2026-12-22   |      147.28   |              4 |          20 | +0.48%  |
| jev_pick                  | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-12-21    | 2026-12-22   |       82.27   |              4 |          20 | -0.55%  |
| jev_pick                  | [DLR](https://www.tradingview.com/chart/?symbol=DLR)     | 2026-12-21    | 2026-12-22   |      171.08   |              4 |          20 | +2.68%  |
| jev_pick                  | [ALAB](https://www.tradingview.com/chart/?symbol=ALAB)   | 2026-12-21    | 2026-12-22   |      209.05   |              4 |          20 | -0.10%  |
| jev_pick                  | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-12-21    | 2026-12-22   |       67.91   |              4 |          20 | +1.88%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-12-21    | 2026-12-22   |      578.133  |              4 |          20 | +4.91%  |
| jev_pick                  | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-21    | 2026-12-22   |       84.4    |              4 |          20 | +1.13%  |
| jev_pick                  | [LITE](https://www.tradingview.com/chart/?symbol=LITE)   | 2026-12-21    | 2026-12-22   |      645.5    |              4 |          20 | -1.85%  |
| jev_pick                  | [MRVL](https://www.tradingview.com/chart/?symbol=MRVL)   | 2026-12-21    | 2026-12-22   |      164.35   |              4 |          20 | -1.48%  |
| jev_pick                  | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-21    | 2026-12-22   |      104.81   |              4 |          20 | +2.16%  |
| jev_pick                  | [TER](https://www.tradingview.com/chart/?symbol=TER)     | 2026-12-21    | 2026-12-22   |      228.78   |              4 |          20 | -0.31%  |
| jev_pick                  | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-12-21    | 2026-12-22   |      107.2    |              4 |          20 | +0.49%  |
| jev_pick                  | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-21    | 2026-12-22   |      680.2    |              4 |          20 | +1.78%  |
| jev_pick                  | [TPR](https://www.tradingview.com/chart/?symbol=TPR)     | 2026-12-21    | 2026-12-22   |      123.42   |              4 |          20 | +6.01%  |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-22    | 2026-12-23   |      170.51   |              3 |          20 | +0.48%  |
| insider_buy_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-21    | 2026-12-22   |       63.01   |              4 |         120 | +7.98%  |
| early_rally_beaten_down   | [MAA](https://www.tradingview.com/chart/?symbol=MAA)     | 2026-12-22    | 2026-12-23   |      119.7    |              3 |          20 | +2.87%  |
| jev_pick                  | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-22    | 2026-12-23   |       65.46   |              3 |          20 | +3.94%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-12-22    | 2026-12-23   |      138.34   |              3 |          20 | +1.73%  |
| jev_skip                  | [TAP](https://www.tradingview.com/chart/?symbol=TAP)     | 2026-12-22    | 2026-12-23   |       36.24   |              3 |          20 | +1.30%  |
| falling_wedge_beaten_down | [COF](https://www.tradingview.com/chart/?symbol=COF)     | 2026-12-23    | 2026-12-24   |      171.74   |              2 |          20 | -0.24%  |
| jev_pick                  | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-23    | 2026-12-24   |       30.51   |              2 |          20 | +2.16%  |
| jev_pick                  | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-12-23    | 2026-12-24   |       55.67   |              2 |          20 | +3.81%  |
| early_rally_beaten_down   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-12-28    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-12-28    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [UNH](https://www.tradingview.com/chart/?symbol=UNH)     | 2026-12-28    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [LULU](https://www.tradingview.com/chart/?symbol=LULU)   | 2026-12-28    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [FRT](https://www.tradingview.com/chart/?symbol=FRT)     | 2026-12-28    |              |               |            nan |          20 |         |