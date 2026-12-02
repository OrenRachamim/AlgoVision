# Forward-test journal - 2026-12-02

Data through 2026-12-02; 518 of 518 symbols loaded.

## New signals today (4)

| rule                    | symbol                                                 | signal_date   |   ref_price |   hold_bars | note                                                             |
|:------------------------|:-------------------------------------------------------|:--------------|------------:|------------:|:-----------------------------------------------------------------|
| early_rally_beaten_down | [SRE](https://www.tradingview.com/chart/?symbol=SRE)   | 2026-12-02    |       80.56 |          20 | ma50_cross, rsi_turn; day +1.1%, 10d +3.9%, 6m -9%, vs MA200 -8% |
| early_rally_beaten_down | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG) | 2026-12-02    |      188    |          20 | thrust; day +1.7%, 10d +13.8%, 6m -25%, vs MA200 -8%             |
| early_rally_beaten_down | [SLB](https://www.tradingview.com/chart/?symbol=SLB)   | 2026-12-02    |       49.91 |          20 | rsi_turn; day +0.7%, 10d +2.0%, 6m -12%, vs MA200 -3%            |
| early_rally_beaten_down | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD) | 2026-12-02    |       75.42 |          20 | thrust; day +2.2%, 10d +9.0%, 6m -9%, vs MA200 -17%              |

## Running results

Expectation vs realised (all logged trades, closed and open marked to market; 'vs beaten basket' = minus the equal-weight return of the stocks that were beaten down on the signal date over the same window):

| rule                      | research expected                                |   logged |   closed | mean   | hit   | vs SPY   | vs beaten basket   |
|:--------------------------|:-------------------------------------------------|---------:|---------:|:-------|:------|:---------|:-------------------|
| early_rally_beaten_down   | +2-3% net at 20 bars, hit ~58-61%, ~0 vs SPY     |      173 |      115 | +4.04% | 73%   | +6.39%   | +0.11%             |
| falling_wedge_beaten_down | +3% vs random at 20 bars, hit ~60%               |       44 |       35 | +2.01% | 64%   | +3.68%   | -1.89%             |
| insider_buy_beaten_down   | +10% vs random at 60 bars, +15% at 120, hit ~68% |       24 |        0 | +3.48% | 71%   | +4.51%   | +1.24%             |
| jev_pick                  | untested (forward test only)                     |       82 |       48 | +1.54% | 59%   | +3.16%   | -1.28%             |
| jev_skip                  | untested; a fall is the success case             |       16 |       11 | +2.46% | 56%   | +6.08%   | +2.03%             |
| newsday                   | +6-7% vs random at 60 bars, hit ~62%             |       54 |        3 | -0.07% | 59%   | +2.23%   | -4.06%             |

**early_rally_beaten_down** (expected: +2-3% net, hit ~58-61%, +3.5-4% vs random entry in the same stock, ~0 vs SPY at 20 bars (docs/research_rally.md))
- logged: 173, closed: 115, open: 58
- closed trades: mean +5.08%, median +5.92%, hit 77%, best +34.5%, worst -27.9%
- open trades mark-to-market: mean +1.81%, hit 65%
- SPY over the same holding periods: mean -2.36% (excess +6.39%)
- beaten-down basket over the same holding periods: mean +3.92% (excess +0.11%; the fair benchmark for a rule that only buys beaten-down stocks)

**falling_wedge_beaten_down** (expected: +3% vs random, hit ~60% (docs/research_falling_wedge.md))
- logged: 44, closed: 35, open: 9
- closed trades: mean +2.10%, median +3.72%, hit 63%, best +15.9%, worst -22.2%
- open trades mark-to-market: mean +1.67%, hit 67%
- SPY over the same holding periods: mean -1.67% (excess +3.68%)
- beaten-down basket over the same holding periods: mean +3.91% (excess -1.89%; the fair benchmark for a rule that only buys beaten-down stocks)

**insider_buy_beaten_down** (expected: +10% vs random at 60 bars, +15% at 120, hit ~68% (docs/research_insiders.md))
- logged: 24, closed: 0, open: 24
- open trades mark-to-market: mean +3.48%, hit 71%
- SPY over the same holding periods: mean -1.03% (excess +4.51%)
- beaten-down basket over the same holding periods: mean +2.24% (excess +1.24%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_pick** (expected: untested: the Jev decision model's 'buy' (P >= 0.6) on a listed stock, logged by daily-report (algovision/decide.py))
- logged: 82, closed: 48, open: 34
- closed trades: mean +0.80%, median +0.62%, hit 52%, best +26.9%, worst -20.3%
- open trades mark-to-market: mean +2.59%, hit 68%
- SPY over the same holding periods: mean -1.62% (excess +3.16%)
- beaten-down basket over the same holding periods: mean +2.82% (excess -1.28%; the fair benchmark for a rule that only buys beaten-down stocks)

**jev_skip** (expected: untested: the model's 'skip' (P(skip) >= 0.5); the call is right when the stock falls, so a NEGATIVE return is the success case)
- logged: 16, closed: 11, open: 5
- closed trades: mean +4.19%, median +3.50%, hit 73%, best +28.5%, worst -8.4%
- open trades mark-to-market: mean -1.36%, hit 20%
- SPY over the same holding periods: mean -3.63% (excess +6.08%)
- beaten-down basket over the same holding periods: mean +0.43% (excess +2.03%; the fair benchmark for a rule that only buys beaten-down stocks)

**newsday** (expected: +6-7% vs random, hit ~62% (docs/research_anomalies.md))
- logged: 54, closed: 3, open: 51
- closed trades: mean -7.72%, median -1.99%, hit 33%, best +3.3%, worst -24.5%
- open trades mark-to-market: mean +0.37%, hit 61%
- SPY over the same holding periods: mean -2.31% (excess +2.23%)
- beaten-down basket over the same holding periods: mean +3.99% (excess -4.06%; the fair benchmark for a rule that only buys beaten-down stocks)


## Open positions

| rule                      | symbol                                                   | signal_date   | entry_date   |   entry_price |   bars_elapsed |   hold_bars | ret     |
|:--------------------------|:---------------------------------------------------------|:--------------|:-------------|--------------:|---------------:|------------:|:--------|
| newsday                   | [CASY](https://www.tradingview.com/chart/?symbol=CASY)   | 2026-09-09    | 2026-09-10   |      631.394  |             59 |          60 | +11.16% |
| insider_buy_beaten_down   | [TSN](https://www.tradingview.com/chart/?symbol=TSN)     | 2026-09-08    | 2026-09-09   |       51.8868 |             60 |         120 | +21.17% |
| newsday                   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-10    | 2026-09-11   |       54.66   |             58 |          60 | +8.93%  |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-09-15    | 2026-09-16   |      441.33   |             55 |          60 | -19.57% |
| insider_buy_beaten_down   | [COO](https://www.tradingview.com/chart/?symbol=COO)     | 2026-09-15    | 2026-09-16   |       54.37   |             55 |         120 | +9.51%  |
| insider_buy_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-09-10    | 2026-09-11   |       72.99   |             58 |         120 | -9.40%  |
| newsday                   | [NFLX](https://www.tradingview.com/chart/?symbol=NFLX)   | 2026-09-18    | 2026-09-21   |       71.82   |             52 |          60 | -16.18% |
| newsday                   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-09-24    | 2026-09-25   |       33.99   |             48 |          60 | -1.68%  |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-09-29    | 2026-09-30   |      602.02   |             45 |          60 | +13.71% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-10-01    | 2026-10-02   |       12.3087 |             43 |          60 | -33.71% |
| newsday                   | [FICO](https://www.tradingview.com/chart/?symbol=FICO)   | 2026-10-01    | 2026-10-02   |      614      |             43 |          60 | +11.49% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-10-02    | 2026-10-05   |       33.4377 |             42 |          60 | +6.05%  |
| newsday                   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-10-05    | 2026-10-06   |      140.83   |             41 |          60 | +2.42%  |
| newsday                   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-10-09    | 2026-10-12   |      148.554  |             37 |          60 | +16.87% |
| newsday                   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-10-09    | 2026-10-12   |       22.26   |             37 |          60 | +3.55%  |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-14    | 2026-10-15   |       61.43   |             34 |          60 | -15.17% |
| newsday                   | [CRWV](https://www.tradingview.com/chart/?symbol=CRWV)   | 2026-10-15    | 2026-10-16   |       65.195  |             33 |          60 | -20.07% |
| insider_buy_beaten_down   | [PEP](https://www.tradingview.com/chart/?symbol=PEP)     | 2026-10-16    | 2026-10-19   |      130.88   |             32 |         120 | +8.01%  |
| newsday                   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-10-23    | 2026-10-26   |     1174      |             27 |          60 | +5.92%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-10-26    | 2026-10-27   |     1703.28   |             26 |          60 | -10.52% |
| newsday                   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-27    | 2026-10-28   |       90.5956 |             25 |          60 | +8.33%  |
| newsday                   | [HUBB](https://www.tradingview.com/chart/?symbol=HUBB)   | 2026-10-27    | 2026-10-28   |      443.123  |             25 |          60 | +1.27%  |
| newsday                   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-10-28    | 2026-10-29   |      325.01   |             24 |          60 | +9.00%  |
| newsday                   | [BSX](https://www.tradingview.com/chart/?symbol=BSX)     | 2026-10-28    | 2026-10-29   |       41.81   |             24 |          60 | +5.45%  |
| newsday                   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-10-28    | 2026-10-29   |      237.832  |             24 |          60 | -14.66% |
| newsday                   | [CSGP](https://www.tradingview.com/chart/?symbol=CSGP)   | 2026-10-28    | 2026-10-29   |       27.69   |             24 |          60 | +17.55% |
| newsday                   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-10-29    | 2026-10-30   |      172.7    |             23 |          60 | -4.66%  |
| newsday                   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-10-29    | 2026-10-30   |      281.12   |             23 |          60 | +3.74%  |
| newsday                   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-10-29    | 2026-10-30   |      279.69   |             23 |          60 | +3.15%  |
| newsday                   | [HII](https://www.tradingview.com/chart/?symbol=HII)     | 2026-10-29    | 2026-10-30   |      315.507  |             23 |          60 | -2.85%  |
| newsday                   | [RDDT](https://www.tradingview.com/chart/?symbol=RDDT)   | 2026-10-30    | 2026-11-02   |       92.21   |             22 |          60 | +5.39%  |
| newsday                   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-10-30    | 2026-11-02   |       65.4    |             22 |          60 | -7.49%  |
| insider_buy_beaten_down   | [XYL](https://www.tradingview.com/chart/?symbol=XYL)     | 2026-10-29    | 2026-10-30   |       91.7006 |             23 |         120 | +7.02%  |
| newsday                   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-04    | 2026-11-05   |       81.92   |             19 |          60 | +24.24% |
| newsday                   | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-04    | 2026-11-05   |       29.9    |             19 |          60 | -10.00% |
| newsday                   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-11-04    | 2026-11-05   |      116.86   |             19 |          60 | +14.79% |
| newsday                   | [TRMB](https://www.tradingview.com/chart/?symbol=TRMB)   | 2026-11-04    | 2026-11-05   |       53.6    |             19 |          60 | +3.19%  |
| newsday                   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             19 |          60 | -25.16% |
| insider_buy_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-11-03    | 2026-11-04   |      177      |             20 |         120 | -2.32%  |
| insider_buy_beaten_down   | [MGM](https://www.tradingview.com/chart/?symbol=MGM)     | 2026-11-03    | 2026-11-04   |       32.25   |             20 |         120 | +3.63%  |
| insider_buy_beaten_down   | [CAT](https://www.tradingview.com/chart/?symbol=CAT)     | 2026-11-03    | 2026-11-04   |      609.45   |             20 |         120 | -3.82%  |
| early_rally_beaten_down   | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-04    | 2026-11-05   |      202.85   |             19 |          20 | -25.16% |
| early_rally_beaten_down   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-04    | 2026-11-05   |      349.83   |             19 |          20 | +20.74% |
| early_rally_beaten_down   | [UBER](https://www.tradingview.com/chart/?symbol=UBER)   | 2026-11-04    | 2026-11-05   |       70.77   |             19 |          20 | -6.56%  |
| jev_pick                  | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-11-04    | 2026-11-05   |       33.4    |             19 |          20 | -3.41%  |
| jev_skip                  | [NEE](https://www.tradingview.com/chart/?symbol=NEE)     | 2026-11-04    | 2026-11-05   |       89.2939 |             19 |          20 | -2.04%  |
| jev_skip                  | [FISV](https://www.tradingview.com/chart/?symbol=FISV)   | 2026-11-04    | 2026-11-05   |       62.27   |             19 |          20 | -8.14%  |
| jev_skip                  | [MCD](https://www.tradingview.com/chart/?symbol=MCD)     | 2026-11-04    | 2026-11-05   |      279.052  |             19 |          20 | -0.16%  |
| newsday                   | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             11 |          60 | -19.78% |
| newsday                   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             18 |          60 | +26.00% |
| newsday                   | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-05    | 2026-11-06   |      355.95   |             18 |          60 | +18.66% |
| newsday                   | [QCOM](https://www.tradingview.com/chart/?symbol=QCOM)   | 2026-11-05    | 2026-11-06   |      161.28   |             18 |          60 | +3.30%  |
| newsday                   | [MELI](https://www.tradingview.com/chart/?symbol=MELI)   | 2026-11-05    | 2026-11-06   |     1542.5    |             18 |          60 | -1.20%  |
| newsday                   | [IRM](https://www.tradingview.com/chart/?symbol=IRM)     | 2026-11-05    | 2026-11-06   |      106.03   |             18 |          60 | +1.15%  |
| newsday                   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-05    | 2026-11-06   |      385.935  |             18 |          60 | +3.79%  |
| newsday                   | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      374.81   |             18 |          60 | -6.15%  |
| insider_buy_beaten_down   | [INTC](https://www.tradingview.com/chart/?symbol=INTC)   | 2026-11-04    | 2026-11-05   |       56.51   |             19 |         120 | +7.06%  |
| jev_pick                  | [SNDK](https://www.tradingview.com/chart/?symbol=SNDK)   | 2026-11-05    | 2026-11-06   |      112.284  |             11 |          20 | -19.78% |
| jev_pick                  | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-05    | 2026-11-06   |      539.5    |             18 |          20 | +26.00% |
| jev_pick                  | [ADI](https://www.tradingview.com/chart/?symbol=ADI)     | 2026-11-05    | 2026-11-06   |      374.81   |             18 |          20 | -6.15%  |
| jev_pick                  | [FSLR](https://www.tradingview.com/chart/?symbol=FSLR)   | 2026-11-05    | 2026-11-06   |      196.05   |             18 |          20 | -22.56% |
| jev_pick                  | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-11-05    | 2026-11-06   |      618.62   |             18 |          20 | +11.05% |
| newsday                   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-06    | 2026-11-09   |      319.28   |             17 |          60 | +11.17% |
| insider_buy_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-05    | 2026-11-06   |       46.2594 |             18 |         120 | +6.36%  |
| insider_buy_beaten_down   | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-05    | 2026-11-06   |       92.4744 |             18 |         120 | +1.50%  |
| early_rally_beaten_down   | [ALB](https://www.tradingview.com/chart/?symbol=ALB)     | 2026-11-06    | 2026-11-09   |       97.46   |             17 |          20 | -14.11% |
| early_rally_beaten_down   | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-11-06    | 2026-11-09   |      210.21   |             17 |          20 | +8.43%  |
| early_rally_beaten_down   | [TMUS](https://www.tradingview.com/chart/?symbol=TMUS)   | 2026-11-06    | 2026-11-09   |      161.671  |             17 |          20 | +7.39%  |
| jev_pick                  | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-11-06    | 2026-11-09   |       48.1006 |             17 |          20 | +2.29%  |
| jev_pick                  | [CRH](https://www.tradingview.com/chart/?symbol=CRH)     | 2026-11-06    | 2026-11-09   |       96.896  |             17 |          20 | -3.13%  |
| jev_pick                  | [HWM](https://www.tradingview.com/chart/?symbol=HWM)     | 2026-11-06    | 2026-11-09   |      210.21   |             17 |          20 | +8.43%  |
| jev_pick                  | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-06    | 2026-11-09   |       80.99   |             17 |          20 | +7.27%  |
| jev_pick                  | [DPZ](https://www.tradingview.com/chart/?symbol=DPZ)     | 2026-11-06    | 2026-11-09   |      334.28   |             17 |          20 | +5.08%  |
| jev_skip                  | [APP](https://www.tradingview.com/chart/?symbol=APP)     | 2026-11-06    | 2026-11-09   |      387.71   |             17 |          20 | +8.94%  |
| newsday                   | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-09    | 2026-11-10   |       14.52   |             16 |          60 | +0.41%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-09    | 2026-11-10   |      173.97   |             16 |          60 | -12.79% |
| early_rally_beaten_down   | [RKLB](https://www.tradingview.com/chart/?symbol=RKLB)   | 2026-11-09    | 2026-11-10   |       54.99   |             16 |          20 | +6.49%  |
| early_rally_beaten_down   | [NRG](https://www.tradingview.com/chart/?symbol=NRG)     | 2026-11-09    | 2026-11-10   |       94.89   |             16 |          20 | +7.26%  |
| early_rally_beaten_down   | [EXE](https://www.tradingview.com/chart/?symbol=EXE)     | 2026-11-09    | 2026-11-10   |       84.538  |             16 |          20 | +3.69%  |
| early_rally_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-09    | 2026-11-10   |      129.79   |             16 |          20 | -1.39%  |
| jev_skip                  | [FIS](https://www.tradingview.com/chart/?symbol=FIS)     | 2026-11-09    | 2026-11-10   |       28.44   |             16 |          20 | -5.38%  |
| insider_buy_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-09    | 2026-11-10   |      390.578  |             16 |         120 | +2.56%  |
| insider_buy_beaten_down   | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-09    | 2026-11-10   |       69.218  |             16 |         120 | -2.76%  |
| jev_pick                  | [ADM](https://www.tradingview.com/chart/?symbol=ADM)     | 2026-11-10    | 2026-11-11   |       69.1584 |             15 |          20 | -2.67%  |
| falling_wedge_beaten_down | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-11-11    | 2026-11-12   |      659.81   |             14 |          20 | +4.12%  |
| early_rally_beaten_down   | [ON](https://www.tradingview.com/chart/?symbol=ON)       | 2026-11-11    | 2026-11-12   |       71.43   |             14 |          20 | -2.34%  |
| early_rally_beaten_down   | [PWR](https://www.tradingview.com/chart/?symbol=PWR)     | 2026-11-11    | 2026-11-12   |      598.63   |             14 |          20 | +13.55% |
| jev_pick                  | [TSCO](https://www.tradingview.com/chart/?symbol=TSCO)   | 2026-11-11    | 2026-11-12   |       36.8386 |             14 |          20 | +2.42%  |
| newsday                   | [NVDA](https://www.tradingview.com/chart/?symbol=NVDA)   | 2026-11-12    | 2026-11-13   |      169.91   |             13 |          60 | -10.71% |
| newsday                   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-12    | 2026-11-13   |        9.0539 |             13 |          60 | -9.87%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-11-12    | 2026-11-13   |      356.54   |             13 |          20 | -4.54%  |
| jev_pick                  | [TTD](https://www.tradingview.com/chart/?symbol=TTD)     | 2026-11-12    | 2026-11-13   |       15.63   |             13 |          20 | -6.72%  |
| insider_buy_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-12    | 2026-11-13   |      229.75   |             13 |         120 | +13.45% |
| insider_buy_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-12    | 2026-11-13   |      159.17   |             13 |         120 | +3.45%  |
| early_rally_beaten_down   | [PCG](https://www.tradingview.com/chart/?symbol=PCG)     | 2026-11-13    | 2026-11-16   |       13.37   |             12 |          20 | +9.50%  |
| jev_pick                  | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-13    | 2026-11-16   |      201.36   |             12 |          20 | +29.44% |
| insider_buy_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-13    | 2026-11-16   |       85.14   |             12 |         120 | +11.55% |
| early_rally_beaten_down   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-16    | 2026-11-17   |      215.69   |             11 |          20 | +11.41% |
| jev_pick                  | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-16    | 2026-11-17   |      215.69   |             11 |          20 | +11.41% |
| newsday                   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-17    | 2026-11-18   |       35.1383 |             10 |          60 | +0.92%  |
| falling_wedge_beaten_down | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-17    | 2026-11-18   |       85.44   |             10 |          20 | +11.15% |
| insider_buy_beaten_down   | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-13    | 2026-11-16   |       21.02   |             12 |         120 | -1.95%  |
| insider_buy_beaten_down   | [CTVA](https://www.tradingview.com/chart/?symbol=CTVA)   | 2026-11-16    | 2026-11-17   |        9.193  |             11 |         120 | -11.24% |
| early_rally_beaten_down   | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      137.09   |             10 |          20 | +5.22%  |
| jev_pick                  | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-11-17    | 2026-11-18   |      348.71   |             10 |          20 | -2.39%  |
| jev_pick                  | [CHRW](https://www.tradingview.com/chart/?symbol=CHRW)   | 2026-11-17    | 2026-11-18   |      137.09   |             10 |          20 | +5.22%  |
| newsday                   | [TTWO](https://www.tradingview.com/chart/?symbol=TTWO)   | 2026-11-18    | 2026-11-19   |      214.73   |              9 |          60 | +11.90% |
| insider_buy_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-11-17    | 2026-11-18   |      337.63   |             10 |         120 | +4.29%  |
| early_rally_beaten_down   | [COHR](https://www.tradingview.com/chart/?symbol=COHR)   | 2026-11-18    | 2026-11-19   |      230.5    |              9 |          20 | +13.08% |
| early_rally_beaten_down   | [AKAM](https://www.tradingview.com/chart/?symbol=AKAM)   | 2026-11-18    | 2026-11-19   |       93.34   |              9 |          20 | +1.75%  |
| early_rally_beaten_down   | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |              9 |          20 | +8.96%  |
| jev_pick                  | [GNRC](https://www.tradingview.com/chart/?symbol=GNRC)   | 2026-11-18    | 2026-11-19   |      211.04   |              9 |          20 | +8.96%  |
| newsday                   | [PDD](https://www.tradingview.com/chart/?symbol=PDD)     | 2026-11-19    | 2026-11-20   |       87.09   |              8 |          60 | -0.24%  |
| early_rally_beaten_down   | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-19    | 2026-11-20   |      287.01   |              8 |          20 | +12.61% |
| early_rally_beaten_down   | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-19    | 2026-11-20   |      505.18   |              8 |          20 | +14.29% |
| jev_pick                  | [SNPS](https://www.tradingview.com/chart/?symbol=SNPS)   | 2026-11-19    | 2026-11-20   |      425      |              8 |          20 | +0.55%  |
| newsday                   | [INTU](https://www.tradingview.com/chart/?symbol=INTU)   | 2026-11-20    | 2026-11-23   |      274.02   |              7 |          60 | +0.92%  |
| insider_buy_beaten_down   | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-19    | 2026-11-20   |      123.65   |              8 |         120 | +3.51%  |
| early_rally_beaten_down   | [T](https://www.tradingview.com/chart/?symbol=T)         | 2026-11-20    | 2026-11-23   |       22.06   |              7 |          20 | +4.49%  |
| jev_pick                  | [KMI](https://www.tradingview.com/chart/?symbol=KMI)     | 2026-11-20    | 2026-11-23   |       30.71   |              7 |          20 | +9.08%  |
| jev_pick                  | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-11-20    | 2026-11-23   |      387.33   |              7 |          20 | +3.42%  |
| jev_pick                  | [PLD](https://www.tradingview.com/chart/?symbol=PLD)     | 2026-11-20    | 2026-11-23   |      125      |              7 |          20 | +2.39%  |
| jev_pick                  | [WDC](https://www.tradingview.com/chart/?symbol=WDC)     | 2026-11-20    | 2026-11-23   |      303.58   |              7 |          20 | +6.46%  |
| jev_pick                  | [STX](https://www.tradingview.com/chart/?symbol=STX)     | 2026-11-20    | 2026-11-23   |      553      |              7 |          20 | +4.41%  |
| jev_pick                  | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-20    | 2026-11-23   |      246.81   |              7 |          20 | +3.75%  |
| jev_pick                  | [TT](https://www.tradingview.com/chart/?symbol=TT)       | 2026-11-20    | 2026-11-23   |      408.02   |              7 |          20 | +4.97%  |
| jev_pick                  | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-20    | 2026-11-23   |      183.02   |              7 |          20 | -5.03%  |
| newsday                   | [TPL](https://www.tradingview.com/chart/?symbol=TPL)     | 2026-11-23    | 2026-11-24   |      255.925  |              6 |          60 | +7.14%  |
| falling_wedge_beaten_down | [ARM](https://www.tradingview.com/chart/?symbol=ARM)     | 2026-11-23    | 2026-11-24   |      169.09   |              6 |          20 | +2.80%  |
| insider_buy_beaten_down   | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-20    | 2026-11-23   |      140.78   |              7 |         120 | -2.95%  |
| early_rally_beaten_down   | [APO](https://www.tradingview.com/chart/?symbol=APO)     | 2026-11-23    | 2026-11-24   |      116.18   |              6 |          20 | +5.69%  |
| jev_pick                  | [TJX](https://www.tradingview.com/chart/?symbol=TJX)     | 2026-11-23    | 2026-11-24   |      139.38   |              6 |          20 | -1.98%  |
| jev_pick                  | [STLD](https://www.tradingview.com/chart/?symbol=STLD)   | 2026-11-23    | 2026-11-24   |      211.71   |              6 |          20 | +4.63%  |
| insider_buy_beaten_down   | [BG](https://www.tradingview.com/chart/?symbol=BG)       | 2026-11-23    | 2026-11-24   |       91.8    |              6 |         120 | +1.02%  |
| insider_buy_beaten_down   | [WMB](https://www.tradingview.com/chart/?symbol=WMB)     | 2026-11-23    | 2026-11-24   |       65.05   |              6 |         120 | +11.13% |
| early_rally_beaten_down   | [ALNY](https://www.tradingview.com/chart/?symbol=ALNY)   | 2026-11-24    | 2026-11-25   |      164.43   |              5 |          20 | +0.14%  |
| early_rally_beaten_down   | [F](https://www.tradingview.com/chart/?symbol=F)         | 2026-11-24    | 2026-11-25   |       11.91   |              5 |          20 | -3.69%  |
| falling_wedge_beaten_down | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      177.04   |              4 |          20 | +3.97%  |
| early_rally_beaten_down   | [LII](https://www.tradingview.com/chart/?symbol=LII)     | 2026-11-25    | 2026-11-27   |      352      |              4 |          20 | +0.64%  |
| early_rally_beaten_down   | [JBHT](https://www.tradingview.com/chart/?symbol=JBHT)   | 2026-11-25    | 2026-11-27   |      231.59   |              4 |          20 | +2.55%  |
| early_rally_beaten_down   | [CARR](https://www.tradingview.com/chart/?symbol=CARR)   | 2026-11-25    | 2026-11-27   |       54.57   |              4 |          20 | +0.11%  |
| early_rally_beaten_down   | [MOS](https://www.tradingview.com/chart/?symbol=MOS)     | 2026-11-25    | 2026-11-27   |       20.75   |              4 |          20 | +5.45%  |
| jev_pick                  | [WY](https://www.tradingview.com/chart/?symbol=WY)       | 2026-11-25    | 2026-11-27   |       20.6    |              4 |          20 | +0.05%  |
| jev_pick                  | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-25    | 2026-11-27   |      177.04   |              4 |          20 | +3.97%  |
| jev_pick                  | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-25    | 2026-11-27   |      139.45   |              4 |          20 | +5.39%  |
| early_rally_beaten_down   | [ODFL](https://www.tradingview.com/chart/?symbol=ODFL)   | 2026-11-27    | 2026-11-30   |      176.01   |              3 |          20 | +4.58%  |
| early_rally_beaten_down   | [AXON](https://www.tradingview.com/chart/?symbol=AXON)   | 2026-11-27    | 2026-11-30   |      364.07   |              3 |          20 | -2.51%  |
| early_rally_beaten_down   | [NKE](https://www.tradingview.com/chart/?symbol=NKE)     | 2026-11-27    | 2026-11-30   |       36.5323 |              3 |          20 | -2.94%  |
| early_rally_beaten_down   | [ARE](https://www.tradingview.com/chart/?symbol=ARE)     | 2026-11-27    | 2026-11-30   |       43      |              3 |          20 | -6.63%  |
| jev_pick                  | [PNR](https://www.tradingview.com/chart/?symbol=PNR)     | 2026-11-27    | 2026-11-30   |       73.67   |              3 |          20 | -4.75%  |
| falling_wedge_beaten_down | [AMAT](https://www.tradingview.com/chart/?symbol=AMAT)   | 2026-11-30    | 2026-12-01   |      339.23   |              2 |          20 | -2.36%  |
| falling_wedge_beaten_down | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-11-30    | 2026-12-01   |      251.4    |              2 |          20 | +1.85%  |
| falling_wedge_beaten_down | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-11-30    | 2026-12-01   |      149.98   |              2 |          20 | -2.01%  |
| early_rally_beaten_down   | [GOOG](https://www.tradingview.com/chart/?symbol=GOOG)   | 2026-11-30    | 2026-12-01   |      291.77   |              2 |          20 | -1.12%  |
| early_rally_beaten_down   | [GOOGL](https://www.tradingview.com/chart/?symbol=GOOGL) | 2026-11-30    | 2026-12-01   |      295.29   |              2 |          20 | -1.24%  |
| early_rally_beaten_down   | [IBKR](https://www.tradingview.com/chart/?symbol=IBKR)   | 2026-11-30    | 2026-12-01   |       81.16   |              2 |          20 | -5.61%  |
| falling_wedge_beaten_down | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.255  |              1 |          20 | +0.03%  |
| insider_buy_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-11-30    | 2026-12-01   |       73.42   |              2 |         120 | +2.72%  |
| early_rally_beaten_down   | [GLW](https://www.tradingview.com/chart/?symbol=GLW)     | 2026-12-01    | 2026-12-02   |      115.11   |              1 |          20 | +0.54%  |
| early_rally_beaten_down   | [FIX](https://www.tradingview.com/chart/?symbol=FIX)     | 2026-12-01    | 2026-12-02   |     1216.95   |              1 |          20 | +2.18%  |
| early_rally_beaten_down   | [AVGO](https://www.tradingview.com/chart/?symbol=AVGO)   | 2026-12-01    | 2026-12-02   |      340.255  |              1 |          20 | +0.03%  |
| early_rally_beaten_down   | [EME](https://www.tradingview.com/chart/?symbol=EME)     | 2026-12-01    | 2026-12-02   |      675.67   |              1 |          20 | +1.68%  |
| early_rally_beaten_down   | [CIEN](https://www.tradingview.com/chart/?symbol=CIEN)   | 2026-12-01    | 2026-12-02   |      288.56   |              1 |          20 | +0.96%  |
| early_rally_beaten_down   | [FLEX](https://www.tradingview.com/chart/?symbol=FLEX)   | 2026-12-01    | 2026-12-02   |       79.68   |              1 |          20 | -0.79%  |
| early_rally_beaten_down   | [VRT](https://www.tradingview.com/chart/?symbol=VRT)     | 2026-12-01    | 2026-12-02   |      198.74   |              1 |          20 | +2.13%  |
| early_rally_beaten_down   | [MCHP](https://www.tradingview.com/chart/?symbol=MCHP)   | 2026-12-01    | 2026-12-02   |       63.5    |              1 |          20 | -2.63%  |
| early_rally_beaten_down   | [JBL](https://www.tradingview.com/chart/?symbol=JBL)     | 2026-12-01    | 2026-12-02   |      255.42   |              1 |          20 | +0.25%  |
| early_rally_beaten_down   | [KLAC](https://www.tradingview.com/chart/?symbol=KLAC)   | 2026-12-01    | 2026-12-02   |      149.73   |              1 |          20 | -1.85%  |
| early_rally_beaten_down   | [BKR](https://www.tradingview.com/chart/?symbol=BKR)     | 2026-12-01    | 2026-12-02   |       49.59   |              1 |          20 | -0.79%  |
| early_rally_beaten_down   | [BA](https://www.tradingview.com/chart/?symbol=BA)       | 2026-12-01    | 2026-12-02   |      174.29   |              1 |          20 | -0.80%  |
| early_rally_beaten_down   | [CSCO](https://www.tradingview.com/chart/?symbol=CSCO)   | 2026-12-01    | 2026-12-02   |      101.2    |              1 |          20 | +0.24%  |
| early_rally_beaten_down   | [FFIV](https://www.tradingview.com/chart/?symbol=FFIV)   | 2026-12-01    | 2026-12-02   |      331.45   |              1 |          20 | +0.08%  |
| early_rally_beaten_down   | [HAL](https://www.tradingview.com/chart/?symbol=HAL)     | 2026-12-01    | 2026-12-02   |       32.88   |              1 |          20 | -1.89%  |
| early_rally_beaten_down   | [VST](https://www.tradingview.com/chart/?symbol=VST)     | 2026-12-01    | 2026-12-02   |      130.84   |              1 |          20 | +2.52%  |
| early_rally_beaten_down   | [ETN](https://www.tradingview.com/chart/?symbol=ETN)     | 2026-12-01    | 2026-12-02   |      348.38   |              1 |          20 | +1.07%  |
| early_rally_beaten_down   | [KEYS](https://www.tradingview.com/chart/?symbol=KEYS)   | 2026-12-01    | 2026-12-02   |      296      |              1 |          20 | +0.97%  |
| early_rally_beaten_down   | [ROK](https://www.tradingview.com/chart/?symbol=ROK)     | 2026-12-01    | 2026-12-02   |      404.84   |              1 |          20 | -1.05%  |
| early_rally_beaten_down   | [SRE](https://www.tradingview.com/chart/?symbol=SRE)     | 2026-12-02    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [DDOG](https://www.tradingview.com/chart/?symbol=DDOG)   | 2026-12-02    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [SLB](https://www.tradingview.com/chart/?symbol=SLB)     | 2026-12-02    |              |               |            nan |          20 |         |
| early_rally_beaten_down   | [HOOD](https://www.tradingview.com/chart/?symbol=HOOD)   | 2026-12-02    |              |               |            nan |          20 |         |