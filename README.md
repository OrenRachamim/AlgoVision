# AlgoVision intraday data

Yahoo intraday bars for the AlgoVision universe plus SPY, collected daily by `python -m algovision intraday`.
Layout: one folder per interval (1m, 5m, 1h), one zstd parquet per New York trading day (`YYYY-MM-DD.parquet`, columns symbol, ts UTC, open, high, low, close, volume), plus `manifest.json`.
Raw, unadjusted, regular session only. Read with `algovision.intraday.read(...)`; see docs/intraday.md on the working branch.
