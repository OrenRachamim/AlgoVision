"""Intraday bar collector: Yahoo chart endpoint, one parquet file per US trading day and interval.

Why a collector and not a fetch-on-demand cache: Yahoo keeps only 30 days of 1-minute bars (7 days per request),
60 days of 5-minute bars and 730 days of hourly bars, so minute history has to be accumulated day by day. Every run
pulls the last ``period`` for every symbol and merges it into the per-day files (duplicates on (symbol, ts) are
dropped, the later pull wins), so a run can be repeated or missed for up to a week without losing anything.

Layout (``out_dir`` is the data root, kept apart from the daily price cache and from the journal):

    <out_dir>/<interval>/<YYYY-MM-DD>.parquet     columns: symbol, ts (UTC), open, high, low, close, volume
    <out_dir>/manifest.json                        per interval: last run, days, rows, symbols, failures

Bars are stored exactly as served: raw (unadjusted) prices, regular session only (no pre/post market), UTC
timestamps; the trading date is the New York calendar date of the bar. Nothing here touches the daily report.
"""

from __future__ import annotations

import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

import numpy as np
import pandas as pd

log = logging.getLogger("algovision.intraday")

from algovision.data.provider import _UA  # the header set Yahoo accepts from this client (a browser-like one gets 429)
COLUMNS = ["symbol", "ts", "open", "high", "low", "close", "volume"]
DEFAULT_ROOT = Path.home() / ".algovision" / "intraday"
# what one call can cover; longer periods are refused by Yahoo
MAX_PERIOD = {"1m": "7d", "2m": "60d", "5m": "60d", "15m": "60d", "30m": "60d", "60m": "730d", "1h": "730d"}
BACKFILL = (("5m", "60d"), ("1h", "730d"))
_SHORTER = {"730d": "1y", "1y": "6mo", "6mo": "3mo", "60d": "1mo", "1mo": "7d"}   # ladder for HTTP 422 on young listings


def fetch_intraday(symbol: str, interval: str = "1m", period: str = "7d", timeout: int = 30, retries: int = 4) -> pd.DataFrame:
    """Raw regular-session bars for one symbol: DataFrame with COLUMNS, ts tz-aware UTC. Empty frame when Yahoo has nothing."""
    import requests

    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
    params = {"range": period, "interval": interval, "includePrePost": "false", "events": ""}
    last_exc: Optional[Exception] = None
    for attempt in range(retries):
        try:
            r = requests.get(url, params=params, headers=_UA, timeout=timeout)
            if r.status_code == 429:
                last_exc = RuntimeError("HTTP 429 Too Many Requests")
                time.sleep(3.0 * (attempt + 1))
                continue
            if r.status_code == 422 and params["range"] in _SHORTER:
                # a range longer than the listing history is refused outright: step down and try again
                params["range"] = _SHORTER[params["range"]]
                continue
            r.raise_for_status()
            payload = r.json()["chart"]
            if payload.get("error"):
                raise RuntimeError(str(payload["error"]))
            res = payload["result"][0]
            ts = res.get("timestamp")
            if not ts:
                return pd.DataFrame(columns=COLUMNS)
            q = res["indicators"]["quote"][0]
            df = pd.DataFrame({"ts": pd.to_datetime(ts, unit="s", utc=True),
                               "open": q["open"], "high": q["high"], "low": q["low"], "close": q["close"], "volume": q["volume"]})
            df = df.dropna(subset=["open", "high", "low", "close"])
            df["symbol"] = symbol
            df["volume"] = df["volume"].fillna(0).astype("int64")
            for c in ("open", "high", "low", "close"):
                df[c] = df[c].astype("float64")
            return df[COLUMNS].reset_index(drop=True)
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"{symbol} {interval}/{period}: {last_exc}")


def _trading_date(ts: pd.Series) -> pd.Series:
    return ts.dt.tz_convert("America/New_York").dt.strftime("%Y-%m-%d")


def _merge_day(path: Path, new: pd.DataFrame) -> Tuple[int, int]:
    """Merge ``new`` (one trading day) into ``path``; returns (rows before, rows after)."""
    before = 0
    if path.exists():
        old = pd.read_parquet(path)
        before = len(old)
        new = pd.concat([old, new], ignore_index=True)
    new = new.drop_duplicates(subset=["symbol", "ts"], keep="last").sort_values(["symbol", "ts"]).reset_index(drop=True)
    tmp = path.with_suffix(".parquet.tmp")
    new.to_parquet(tmp, index=False, compression="zstd")
    tmp.replace(path)
    return before, len(new)


def collect(out_dir: Path, symbols: Sequence[str], interval: str = "1m", period: Optional[str] = None,
            workers: int = 4, progress: bool = True) -> Dict:
    """Fetch ``period`` of ``interval`` bars for every symbol and merge them into the per-day parquet files."""
    out_dir = Path(out_dir)
    period = period or MAX_PERIOD.get(interval, "7d")
    folder = out_dir / interval
    folder.mkdir(parents=True, exist_ok=True)
    frames: List[pd.DataFrame] = []
    failures: Dict[str, str] = {}
    t0 = time.time()
    syms = sorted({s.upper().replace(".", "-") for s in symbols})
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(fetch_intraday, s, interval, period): s for s in syms}
        for k, fut in enumerate(as_completed(futs), 1):
            s = futs[fut]
            try:
                df = fut.result()
                if len(df):
                    frames.append(df)
            except Exception as exc:  # noqa: BLE001
                failures[s] = str(exc)[:200]
            if progress and (k % 50 == 0 or k == len(syms)):
                print(f"  {interval}: {k}/{len(syms)} symbols, {sum(len(f) for f in frames)} bars, {len(failures)} failed, {time.time()-t0:.0f}s", flush=True)
    if not frames:
        raise RuntimeError(f"{interval}: nothing fetched ({len(failures)} failures)")
    allbars = pd.concat(frames, ignore_index=True)
    allbars["date"] = _trading_date(allbars["ts"])
    days: Dict[str, Tuple[int, int]] = {}
    for d, g in allbars.groupby("date"):
        days[d] = _merge_day(folder / f"{d}.parquet", g.drop(columns=["date"]))
    summary = {"interval": interval, "period": period, "run_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               "symbols_requested": len(syms), "symbols_ok": int(allbars["symbol"].nunique()), "bars_fetched": int(len(allbars)),
               "days_touched": {d: {"before": b, "after": a} for d, (b, a) in sorted(days.items())},
               "failures": failures, "seconds": round(time.time() - t0, 1)}
    _update_manifest(out_dir, summary)
    return summary


def _update_manifest(out_dir: Path, summary: Dict) -> None:
    path = out_dir / "manifest.json"
    man = json.loads(path.read_text()) if path.exists() else {"intervals": {}}
    folder = out_dir / summary["interval"]
    files = sorted(folder.glob("*.parquet"))
    rows = 0
    for f in files:
        try:
            import pyarrow.parquet as pq
            rows += pq.ParquetFile(f).metadata.num_rows
        except Exception:  # noqa: BLE001
            pass
    man["intervals"][summary["interval"]] = {
        "last_run_utc": summary["run_utc"], "last_period": summary["period"], "days": len(files),
        "first_day": files[0].stem if files else None, "last_day": files[-1].stem if files else None, "rows": rows,
        "last_symbols_ok": summary["symbols_ok"], "last_failures": len(summary["failures"]), "last_seconds": summary["seconds"]}
    man["updated_utc"] = summary["run_utc"]
    path.write_text(json.dumps(man, indent=1, sort_keys=True))


def read(out_dir: Path = DEFAULT_ROOT, interval: str = "1m", symbols: Optional[Iterable[str]] = None,
         start: Optional[str] = None, end: Optional[str] = None) -> pd.DataFrame:
    """Load bars back: optional symbol list and trading-date range (inclusive, YYYY-MM-DD). ts is UTC."""
    folder = Path(out_dir) / interval
    files = sorted(folder.glob("*.parquet"))
    files = [f for f in files if (start is None or f.stem >= start) and (end is None or f.stem <= end)]
    if not files:
        return pd.DataFrame(columns=COLUMNS)
    filt = [("symbol", "in", [s.upper().replace(".", "-") for s in symbols])] if symbols else None
    parts = [pd.read_parquet(f, filters=filt) for f in files]
    df = pd.concat(parts, ignore_index=True)
    return df.sort_values(["symbol", "ts"]).reset_index(drop=True)


def to_frames(df: pd.DataFrame, tz: str = "America/New_York") -> Dict[str, pd.DataFrame]:
    """Split a bars frame into the project's per-symbol OHLCV layout (Date index in ``tz``, capitalised columns)."""
    out: Dict[str, pd.DataFrame] = {}
    for s, g in df.groupby("symbol"):
        f = g.set_index(g["ts"].dt.tz_convert(tz))[["open", "high", "low", "close", "volume"]]
        f.columns = ["Open", "High", "Low", "Close", "Volume"]
        f.index.name = "Date"
        out[s] = f
    return out


def run(out_dir: Path, universe: str = "all", intervals: Sequence[str] = ("1m",), period: Optional[str] = None,
        workers: int = 4, backfill: bool = False, extra: Sequence[str] = ("SPY",)) -> List[Dict]:
    from algovision.data.universe import get_universe

    symbols = list(get_universe(universe)) + list(extra)
    jobs: List[Tuple[str, Optional[str]]] = [(iv, period) for iv in intervals]
    if backfill:
        jobs += [(iv, p) for iv, p in BACKFILL if iv not in intervals]
    results = []
    for iv, p in jobs:
        print(f"collecting {iv} ({p or MAX_PERIOD.get(iv)}) for {len(symbols)} symbols into {out_dir}/{iv}", flush=True)
        results.append(collect(out_dir, symbols, iv, p, workers))
    return results
