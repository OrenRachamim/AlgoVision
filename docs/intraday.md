# Intraday bars: collection and access

`python -m algovision intraday` collects regular-session intraday bars from the Yahoo chart endpoint and keeps them
in parquet files, one per interval and US trading day. It is a collector, not a cache: Yahoo serves only the last
30 days of 1-minute bars (7 days per request), 60 days of 5-minute bars and 730 days of hourly bars, so minute
history exists only from the day collection starts and grows run by run. Every run pulls the full window the
interval allows and merges it into the day files (duplicates on symbol + timestamp dropped, the later pull wins),
so a run can be repeated, or missed for up to a week, without losing data.

## Layout

```
<root>/
  manifest.json              per interval: last run, number of days, first/last day, rows, failures
  1m/2026-12-04.parquet      one file per trading day (New York calendar date)
  5m/2026-12-04.parquet
  1h/2026-12-04.parquet
```

Columns: `symbol`, `ts` (UTC, tz-aware), `open`, `high`, `low`, `close` (raw, unadjusted), `volume`.
Pre- and post-market bars are not included. zstd compression; a 1-minute day of the whole universe (518 names +
SPY, about 190k bars) is about 4-5 MB, so a year of minute bars is roughly 1.2 GB.

The data root lives outside the code branch: the `intraday-data` branch of this repository is a data-only orphan
branch (README + the folders above), checked out as a separate worktree on the runner and pushed after each
collection. Clone just the data with
`git clone --branch intraday-data --single-branch <repo-url> AlgoVision-intraday`.

## Commands

```
python -m algovision intraday --out /path/to/AlgoVision-intraday                 # 1m, last 7 days, whole universe + SPY
python -m algovision intraday --out ... --backfill                               # also 5m for 60 days and 1h for 730 days
python -m algovision intraday --out ... --interval 5m --interval 1h              # chosen intervals only
python -m algovision intraday --out ... --universe sp500 --workers 4 --period 5d
```

Young listings that have less history than the requested range get HTTP 422 from Yahoo; the fetcher then steps the
range down (730d -> 1y -> 6mo -> 3mo, 60d -> 1mo -> 7d) and keeps what exists.

## Reading the data back

```python
from algovision.intraday import read, to_frames
bars = read("/path/to/AlgoVision-intraday", "1m", symbols=["AAPL", "SPY"], start="2026-12-01", end="2026-12-04")
frames = to_frames(bars)            # {"AAPL": OHLCV DataFrame indexed by New York time, ...}
```

`read()` takes an optional symbol list and an inclusive trading-date range; without arguments it loads every day of
the interval. `to_frames()` returns the project's usual per-symbol layout (capitalised OHLCV columns, `Date` index)
so the pattern code can run on intraday bars unchanged.

## Daily run

The collector is meant to run once per trading day after the US close (the daily report runs at 22:30 UTC, after
the 21:00 UTC close), with `--out` pointing at the `intraday-data` worktree, followed by a commit and push of that
branch. Nothing in the daily report reads these files; they are research input only until an intraday rule has
passed its own backtest against the beaten-down basket in two separate periods (docs/research_*.md standard).
