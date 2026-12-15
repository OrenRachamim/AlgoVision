"""Command-line interface.

    python -m algovision scan     --universe sp500 --mode current --report out/scan.html
    python -m algovision analyze  AAPL MSFT --period 3y --mode all --charts out/charts
    python -m algovision history  NVDA --period 5y --patterns cup,hs
    python -m algovision demo     --out out/demo
    python -m algovision patterns
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import List, Optional

from algovision.core.types import DetectorConfig
from algovision.data.provider import DataProvider
from algovision.data.universe import UNIVERSES, get_universe
from algovision.patterns import ALIASES, ALL_PATTERNS, resolve_patterns
from algovision.scanner import Scanner, ScanResult


def _parse_patterns(value: Optional[str]) -> Optional[List[str]]:
    if not value:
        return None
    return resolve_patterns([p for p in value.replace(";", ",").split(",") if p.strip()])


def _provider(args) -> DataProvider:
    return DataProvider(cache_dir=None if args.no_cache else Path(args.cache_dir) if args.cache_dir else DataProvider.__init__.__defaults__[0],
                        csv_dir=Path(args.csv_dir) if args.csv_dir else None,
                        max_age_hours=args.max_age, offline=args.offline, workers=args.workers)


def _config(args) -> DetectorConfig:
    cfg = DetectorConfig()
    if getattr(args, "recent_bars", None) is not None:
        cfg.recent_bars = args.recent_bars
    if getattr(args, "min_score", None) is not None:
        cfg.min_score = args.min_score
    if getattr(args, "beaten_down", False):
        cfg.filter_max_ret_126 = -0.08
        cfg.filter_below_ma200 = True
    if getattr(args, "max_6m_return", None) is not None:
        cfg.filter_max_ret_126 = args.max_6m_return
    if getattr(args, "below_ma200", False):
        cfg.filter_below_ma200 = True
    if getattr(args, "min_atr_pct", None) is not None:
        cfg.filter_min_atr_pct = args.min_atr_pct
    if getattr(args, "config", None):
        with open(args.config, "r", encoding="utf-8") as fh:
            for k, v in json.load(fh).items():
                if not hasattr(cfg, k):
                    raise SystemExit(f"unknown config key {k!r}")
                setattr(cfg, k, tuple(v) if isinstance(getattr(cfg, k), tuple) else v)
    return cfg


def _emit(result: ScanResult, args, title: str) -> None:
    matches = result.matches
    if args.top:
        matches = matches[: args.top]
    if not matches:
        print("No patterns matched.")
    else:
        df = result.to_frame().head(len(matches))
        show = df.drop(columns=["why"])
        try:
            import pandas as pd
            with pd.option_context("display.max_rows", None, "display.width", 200, "display.max_columns", None):
                print(show.to_string(index=False))
        except Exception:  # pragma: no cover
            print(show)
        if args.explain:
            print()
            for m in matches:
                print(m.explanation())
                print()
    if args.csv:
        result.to_frame().to_csv(args.csv, index=False)
        print(f"wrote {args.csv}")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump([m.to_dict() for m in result.matches], fh, indent=1, default=str)
        print(f"wrote {args.json}")
    if args.charts:
        from algovision.plotting import plot_matches
        paths = plot_matches(result.frames, matches, args.charts, context=args.context)
        print(f"wrote {len(paths)} chart(s) to {args.charts}")
    if args.report:
        from algovision.report import write_report
        p = write_report(result.frames, matches, args.report, title=title, context=args.context)
        print(f"wrote report {p}")
    if result.errors:
        print(f"{len(result.errors)} symbol(s) skipped: " + ", ".join(sorted(result.errors)[:15])
              + (" ..." if len(result.errors) > 15 else ""), file=sys.stderr)


def _add_common(p: argparse.ArgumentParser, default_mode: str) -> None:
    p.add_argument("--period", default="2y", help="history window: 6mo, 1y, 2y, 5y, 10y, max (default 2y)")
    p.add_argument("--interval", default="1d", help="bar interval: 1d, 1wk (default 1d)")
    p.add_argument("--mode", choices=("current", "history", "all"), default=default_mode,
                   help="current = forming / just-confirmed setups; history = past occurrences with outcomes")
    p.add_argument("--patterns", "-p", default=None, help="comma list, e.g. 'hs,cup,double-top' (default all)")
    p.add_argument("--min-score", type=float, default=None, help="minimum confidence 0-1 (default 0.60)")
    p.add_argument("--recent-bars", type=int, default=None, help="bars back that still count as 'current' (default 15)")
    p.add_argument("--config", default=None, help="JSON file overriding DetectorConfig fields")
    p.add_argument("--beaten-down", action="store_true",
                   help="only stocks down >8%% over 6 months AND below their 200-day MA (the regime where "
                        "bottom-reversal patterns showed an edge; see docs/research_falling_wedge.md)")
    p.add_argument("--max-6m-return", type=float, default=None, help="keep only matches with 6-month return below this fraction, e.g. -0.08")
    p.add_argument("--below-ma200", action="store_true", help="keep only matches with price below the 200-day MA")
    p.add_argument("--min-atr-pct", type=float, default=None, help="keep only matches with ATR/price above this, e.g. 0.02")
    p.add_argument("--top", type=int, default=0, help="only print/plot the N best matches")
    p.add_argument("--explain", action="store_true", help="print the full 'why' for every match")
    p.add_argument("--csv", default=None, help="write results table to CSV")
    p.add_argument("--json", default=None, help="write full match objects to JSON")
    p.add_argument("--charts", default=None, help="directory for one PNG per match")
    p.add_argument("--report", default=None, help="write a self-contained HTML report with charts")
    p.add_argument("--context", type=int, default=25, help="extra bars drawn around each pattern")
    # data
    p.add_argument("--csv-dir", default=None, help="read SYMBOL.csv files from this directory instead of the network")
    p.add_argument("--cache-dir", default=None, help="price cache directory (default ~/.algovision/cache)")
    p.add_argument("--no-cache", action="store_true")
    p.add_argument("--max-age", type=float, default=12.0, help="hours before cached prices are refreshed")
    p.add_argument("--offline", action="store_true", help="use cached prices only")
    p.add_argument("--workers", type=int, default=4, help="parallel downloads")
    p.add_argument("-v", "--verbose", action="store_true")


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="algovision", description="Visual chart-pattern scanner for US stocks.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("scan", help="scan an index universe")
    s.add_argument("--universe", "-u", default="sp500", choices=UNIVERSES)
    s.add_argument("--symbols", default=None, help="comma list overriding the universe")
    s.add_argument("--limit", type=int, default=0, help="only the first N symbols (testing)")
    s.add_argument("--refresh-universe", action="store_true", help="re-download constituent lists")
    _add_common(s, "current")

    a = sub.add_parser("analyze", help="analyse specific symbols")
    a.add_argument("symbols", nargs="+")
    _add_common(a, "all")

    h = sub.add_parser("history", help="all past occurrences for symbols, with outcomes")
    h.add_argument("symbols", nargs="+")
    _add_common(h, "history")

    d = sub.add_parser("demo", help="run the detectors on synthetic textbook patterns (no network)")
    d.add_argument("--out", default="out/demo", help="output directory for charts + report")
    d.add_argument("--explain", action="store_true")

    r = sub.add_parser("research", help="event study: can the setups be trusted? (hindsight + walk-forward)")
    r.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    r.add_argument("--symbols", default=None, help="comma list overriding the universe")
    r.add_argument("--limit", type=int, default=0)
    r.add_argument("--period", default="10y")
    r.add_argument("--interval", default="1d")
    r.add_argument("--benchmark", default="SPY")
    r.add_argument("--out", default="out/research")
    r.add_argument("--min-score", type=float, default=None)
    r.add_argument("--config", default=None)
    r.add_argument("--workers", type=int, default=4)
    r.add_argument("--wf-symbols", type=int, default=60, help="walk-forward validation sample size (0 = skip)")
    r.add_argument("--wf-bars", type=int, default=1000, help="walk-forward: last N bars per symbol")
    r.add_argument("--wf-window", type=int, default=400, help="walk-forward: detection window in bars")
    r.add_argument("--wf-step", type=int, default=1)
    r.add_argument("--seed", type=int, default=42)
    r.add_argument("--short-term", action="store_true", help="also run the short-horizon exit study (hold 1-5 bars, take-profit)")
    r.add_argument("--cache-dir", default=None)
    r.add_argument("--csv-dir", default=None)
    r.add_argument("--offline", action="store_true")
    r.add_argument("--no-cache", action="store_true")
    r.add_argument("--max-age", type=float, default=12.0)
    r.add_argument("-v", "--verbose", action="store_true")

    dd = sub.add_parser("deepdive", help="deep dive on one pattern: features, filters, exits, entries, portfolio (train/test split)")
    dd.add_argument("--pattern", required=True, help="e.g. 'Falling Wedge' or alias 'falling-wedge'")
    dd.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    dd.add_argument("--symbols", default=None)
    dd.add_argument("--limit", type=int, default=0)
    dd.add_argument("--period", default="10y")
    dd.add_argument("--interval", default="1d")
    dd.add_argument("--split", default="2023-01-01", help="test period starts here")
    dd.add_argument("--out", default=None, help="default out/deepdive/<pattern>")
    dd.add_argument("--min-score", type=float, default=None)
    dd.add_argument("--config", default=None)
    dd.add_argument("--workers", type=int, default=4)
    dd.add_argument("--cache-dir", default=None)
    dd.add_argument("--csv-dir", default=None)
    dd.add_argument("--offline", action="store_true")
    dd.add_argument("--no-cache", action="store_true")
    dd.add_argument("--max-age", type=float, default=12.0)
    dd.add_argument("-v", "--verbose", action="store_true")

    rg = sub.add_parser("research-groups", help="groups as one stock: does the peer group confirm a wedge signal, and is the basket itself a signal? (docs/research_groups.md)")
    rg.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    rg.add_argument("--limit", type=int, default=0)
    rg.add_argument("--period", default="10y")
    rg.add_argument("--split", default="2023-01-01")
    rg.add_argument("--out", default="docs/research/groups")
    rg.add_argument("--doc", default="docs/research_groups.md")
    rg.add_argument("--workers", type=int, default=4)
    rg.add_argument("--cache-dir", default=None)
    rg.add_argument("--offline", action="store_true")

    rr = sub.add_parser("research-rally", help="early-rally study: is the start of an up-move (MA cross, base breakout, higher high, thrust, RSI turn) a tradeable short-hold entry? (docs/research_rally.md)")
    rr.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    rr.add_argument("--limit", type=int, default=0)
    rr.add_argument("--period", default="10y")
    rr.add_argument("--split", default="2023-01-01")
    rr.add_argument("--out", default="docs/research/rally")
    rr.add_argument("--doc", default="docs/research_rally.md")
    rr.add_argument("--workers", type=int, default=4)
    rr.add_argument("--cache-dir", default=None)
    rr.add_argument("--offline", action="store_true")

    rf = sub.add_parser("research-filters", help="backtest the filters the forward test suggested (regime gate, flags, market-driven decline, late entry) on the wedge, news-day and rally events (docs/research_filters.md)")
    rf.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    rf.add_argument("--period", default="10y")
    rf.add_argument("--split", default="2023-01-01")
    rf.add_argument("--out", default="docs/research/filters")
    rf.add_argument("--doc", default="docs/research_filters.md")
    rf.add_argument("--cache-dir", default=None)
    rf.add_argument("--offline", action="store_true")
    rf.add_argument("--workers", type=int, default=4)
    rf.add_argument("--limit", type=int, default=0)

    rv = sub.add_parser("research-volume", help="backtest volume around the turn (signal-day volume, climax, capitulation at the low, accumulation) on the wedge, news-day and rally events (docs/research_volume.md)")
    rv.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    rv.add_argument("--period", default="10y")
    rv.add_argument("--split", default="2023-01-01")
    rv.add_argument("--out", default="docs/research/volume")
    rv.add_argument("--doc", default="docs/research_volume.md")
    rv.add_argument("--cache-dir", default=None)
    rv.add_argument("--offline", action="store_true")
    rv.add_argument("--workers", type=int, default=4)
    rv.add_argument("--limit", type=int, default=0)

    rm = sub.add_parser("research-ma200", help="backtest the cross back above the 200-day MA after a long run below it (docs/research_ma200.md)")
    rm.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    rm.add_argument("--period", default="10y")
    rm.add_argument("--split", default="2023-01-01")
    rm.add_argument("--out", default="docs/research/ma200")
    rm.add_argument("--doc", default="docs/research_ma200.md")
    rm.add_argument("--cache-dir", default=None)
    rm.add_argument("--offline", action="store_true")
    rm.add_argument("--workers", type=int, default=4)
    rm.add_argument("--limit", type=int, default=0)

    rd = sub.add_parser("research-doji", help="side study: a doji candle on the 10-day MA, returns at 1/5/21 bars (docs/research_doji_ma10.md)")
    rd.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    rd.add_argument("--period", default="10y")
    rd.add_argument("--window", type=int, default=252, help="main window: the last N bars (default one year: 252 daily or 52 weekly bars)")
    rd.add_argument("--weekly", action="store_true", help="weekly bars (Monday-Friday aggregates of the daily cache): MA10 = 10 weeks, horizons 1/4/12 weeks")
    rd.add_argument("--split", default="2023-01-01")
    rd.add_argument("--out", default="docs/research/doji_ma10")
    rd.add_argument("--doc", default="docs/research_doji_ma10.md")
    rd.add_argument("--cache-dir", default=None)
    rd.add_argument("--offline", action="store_true")
    rd.add_argument("--workers", type=int, default=4)
    rd.add_argument("--limit", type=int, default=0)

    fa = sub.add_parser("factors", help="classic anomalies on the universe: cross-sectional momentum, trend filter, short-term reversal")
    fa.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    fa.add_argument("--symbols", default=None)
    fa.add_argument("--limit", type=int, default=0)
    fa.add_argument("--period", default="10y")
    fa.add_argument("--interval", default="1d")
    fa.add_argument("--split", default="2023-01-01")
    fa.add_argument("--out", default="out/factors")
    fa.add_argument("--cost-bps", type=float, default=10.0, help="per-side cost on turnover for ranked portfolios")
    fa.add_argument("--workers", type=int, default=4)
    fa.add_argument("--cache-dir", default=None)
    fa.add_argument("--csv-dir", default=None)
    fa.add_argument("--offline", action="store_true")
    fa.add_argument("--no-cache", action="store_true")
    fa.add_argument("--max-age", type=float, default=12.0)
    fa.add_argument("-v", "--verbose", action="store_true")

    nd = sub.add_parser("newsday", help="live scan: big news-gap days in beaten-down stocks (docs/research_anomalies.md)")
    nd.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    nd.add_argument("--symbols", default=None)
    nd.add_argument("--period", default="2y")
    nd.add_argument("--max-age", type=int, default=5, help="news day within the last N bars")
    nd.add_argument("--gap-min", type=float, default=0.04)
    nd.add_argument("--vol-mult", type=float, default=3.0)
    nd.add_argument("--any-below-ma200", action="store_true", help="drop the 'down >8%% over 6 months' requirement")
    nd.add_argument("--csv", default=None)
    nd.add_argument("--cache-dir", default=None)
    nd.add_argument("--csv-dir", default=None)
    nd.add_argument("--offline", action="store_true")
    nd.add_argument("--no-cache", action="store_true")
    nd.add_argument("--max-age-hours", type=float, default=12.0, dest="max_age_hours")
    nd.add_argument("--workers", type=int, default=4)
    nd.add_argument("-v", "--verbose", action="store_true")

    jo = sub.add_parser("journal", help="daily forward test: log live signals and mark previous ones to market")
    jo.add_argument("--out", default="journal")
    jo.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    jo.add_argument("--period", default="2y")
    jo.add_argument("--cache-dir", default=None)
    jo.add_argument("--max-age", type=float, default=0.5, help="hours; prices older than this are re-downloaded")
    jo.add_argument("--workers", type=int, default=4)
    jo.add_argument("--date", default=None, help="log date (default today)")

    it = sub.add_parser("intraday", help="collect intraday bars (Yahoo, raw, regular session) into per-day parquet files; minute history accumulates run by run")
    it.add_argument("--out", default=None, help="data root (default ~/.algovision/intraday); one folder per interval, one parquet per trading day")
    it.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    it.add_argument("--interval", action="append", default=None, help="1m, 2m, 5m, 15m, 30m, 1h (repeatable; default 1m)")
    it.add_argument("--period", default=None, help="how far back each call reaches (default: the most Yahoo allows for the interval, 7d for 1m)")
    it.add_argument("--backfill", action="store_true", help="also pull 5m for 60 days and 1h for 730 days")
    it.add_argument("--workers", type=int, default=4)

    gr = sub.add_parser("growth", help="long-horizon growth screen: growth + quality + momentum + valuation ranks with explanations")
    gr.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    gr.add_argument("--top", type=int, default=20)
    gr.add_argument("--csv", default=None)
    gr.add_argument("--explain", action="store_true")
    gr.add_argument("--max-per-sector", type=int, default=0, help="cap names per sector in the printed list (0 = no cap)")
    gr.add_argument("--cache-dir", default=None)
    gr.add_argument("--offline", action="store_true")
    gr.add_argument("--max-age", type=float, default=12.0)
    gr.add_argument("--workers", type=int, default=4)

    ins = sub.add_parser("insiders", help="live scan: officer/director open-market purchases (SEC Form 4, EDGAR daily index)")
    ins.add_argument("--days", type=int, default=45, help="look back this many calendar days of filings")
    ins.add_argument("--min-value", type=float, default=100_000)
    ins.add_argument("--any-regime", action="store_true", help="also show purchases in stocks that are not beaten-down")
    ins.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    ins.add_argument("--csv", default=None)
    ins.add_argument("--cache-dir", default=None)
    ins.add_argument("--offline", action="store_true")
    ins.add_argument("--max-age", type=float, default=12.0)
    ins.add_argument("--workers", type=int, default=4)

    dr = sub.add_parser("daily-report", help="write the one-file daily report (insiders, signals, journal results) from cache")
    dr.add_argument("--out", default="journal")
    dr.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    dr.add_argument("--insider-days", type=int, default=45)
    dr.add_argument("--top", type=int, default=15, help="ignored (kept for compatibility; the growth screen is no longer part of the report)")
    dr.add_argument("--cache-dir", default=None)
    dr.add_argument("--workers", type=int, default=4)
    dr.add_argument("--date", default=None)
    dr.add_argument("--no-briefs", action="store_true", help="skip the per-stock research briefs (no network needed then)")

    lb = sub.add_parser("lookback", help="what has worked so far: every name the dated reports listed, measured forward vs SPY and vs the beaten-down basket")
    lb.add_argument("--out", default="journal")
    lb.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    lb.add_argument("--cache-dir", default=None)
    lb.add_argument("--workers", type=int, default=4)
    lb.add_argument("--he", action="store_true", help="Hebrew")
    lb.add_argument("--csv", default=None, help="also write the per-name rows here")

    rv2 = sub.add_parser("review", help="the periodic review: what in the daily report has worked so far, what has not, what is too early (journal/review_<date>.md, en + he)")
    rv2.add_argument("--out", default="journal")
    rv2.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    rv2.add_argument("--cache-dir", default=None)
    rv2.add_argument("--workers", type=int, default=4)
    rv2.add_argument("--today", default=None)
    rv2.add_argument("--he", action="store_true", help="print the Hebrew file instead of the English one")

    wr = sub.add_parser("wedge-report", help="write the one-rule Hebrew file for the falling wedge (wedge_<date>.md) from cache")
    wr.add_argument("--out", default="journal")
    wr.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    wr.add_argument("--cache-dir", default=None)
    wr.add_argument("--workers", type=int, default=4)
    wr.add_argument("--date", default=None)
    wr.add_argument("--offline", action="store_true", help="use the cached brief data whatever its age (no network)")

    pe = sub.add_parser("peers", help="peer group and 20-day divergence from it for the given symbols (from cached prices)")
    pe.add_argument("symbols", nargs="+")
    pe.add_argument("--universe", "-u", default="all", choices=UNIVERSES)
    pe.add_argument("--cache-dir", default=None)
    pe.add_argument("--workers", type=int, default=4)
    pe.add_argument("--refresh", action="store_true", help="rebuild the groups even if the weekly cache is fresh")
    pe.add_argument("--he", action="store_true", help="Hebrew")

    de = sub.add_parser("decide", help="ask the Jev decision model (OpenRouter) about the briefs in a briefs file; prints the table")
    de.add_argument("symbols", nargs="*")
    de.add_argument("--file", default="journal/briefs_latest.md")
    de.add_argument("--he", action="store_true", help="Hebrew labels")
    de.add_argument("--json", action="store_true", help="print the compact JSON instead of the table")

    st = sub.add_parser("story", help="the stock's story along the time axis (5y / 2y / 1y / 6m / 1m chapters from the chart, earnings, 8-Ks, headlines)")
    st.add_argument("symbols", nargs="+")
    st.add_argument("--he", action="store_true", help="Hebrew")
    st.add_argument("--json", action="store_true", help="print the story data instead of the text")
    st.add_argument("--cache-dir", default=None)
    st.add_argument("--offline", action="store_true")

    no = sub.add_parser("notify", help="send a report file to Telegram / e-mail (configured by environment variables, see algovision/notify.py)")
    no.add_argument("--file", default="journal/report_latest.md")
    no.add_argument("--subject", default=None)
    no.add_argument("--summary", default=None, help="'what is new' note sent as the message text (default: new_latest.md next to --file)")
    no.add_argument("--doc-name", default=None, help="file name of the attached document; {date} = the date in the file's title")
    no.add_argument("--caption", default=None, help="caption of the attached document; {date} = the date in the file's title")
    no.add_argument("--bottom-line", action="store_true", help="send the file's own 'השורה התחתונה' section as the message (the Hebrew review)")
    no.add_argument("--no-telegram", action="store_true")
    no.add_argument("--no-email", action="store_true")

    sub.add_parser("patterns", help="list supported patterns")
    sub.add_parser("universe", help="print the bundled universes").add_argument("--name", default="sp500", choices=UNIVERSES)
    return ap


def cmd_scan(args) -> int:
    if args.symbols:
        symbols = [s.strip().upper() for s in args.symbols.split(",") if s.strip()]
    else:
        symbols = get_universe(args.universe, refresh=args.refresh_universe)
    if args.limit:
        symbols = symbols[: args.limit]
    scanner = Scanner(_provider(args), _config(args), _parse_patterns(args.patterns), args.period, args.interval,
                      min_score=args.min_score)
    print(f"scanning {len(symbols)} symbols ({args.universe if not args.symbols else 'custom'}), "
          f"mode={args.mode}, period={args.period}, patterns={len(scanner.patterns)}", file=sys.stderr)

    def progress(sym, done, total, found):
        if args.verbose or done % 25 == 0 or done == total:
            print(f"  [{done}/{total}] {sym}: {found} match(es)", file=sys.stderr)

    result = scanner.scan(symbols, mode=args.mode, progress=progress)
    _emit(result, args, f"AlgoVision {args.universe} scan - {args.mode}")
    return 0


def cmd_analyze(args) -> int:
    symbols = [s.upper() for s in args.symbols]
    scanner = Scanner(_provider(args), _config(args), _parse_patterns(args.patterns), args.period, args.interval,
                      min_score=args.min_score)
    result = scanner.scan(symbols, mode=args.mode)
    result.matches.sort(key=lambda m: (m.symbol, m.end_idx))
    _emit(result, args, f"AlgoVision analysis - {', '.join(symbols)}")
    return 0


def cmd_demo(args) -> int:
    import pandas as pd

    from algovision.data.synthetic import GENERATORS
    from algovision.report import write_report

    result = ScanResult()
    scanner = Scanner(provider=DataProvider(cache_dir=None, offline=True))
    for name, gen in GENERATORS.items():
        df, meta = gen()
        sym = "SYN-" + name.upper().replace(" ", "-")[:18]
        ms = scanner.analyse_frame(sym, df, mode="all")
        ms = [m for m in ms if m.pattern == name] or ms[:1]
        result.frames[sym] = df
        result.matches.extend(ms)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    frame = result.to_frame().drop(columns=["why"])
    with pd.option_context("display.max_rows", None, "display.width", 200, "display.max_columns", None):
        print(frame.to_string(index=False))
    if args.explain:
        for m in result.matches:
            print()
            print(m.explanation())
    p = write_report(result.frames, result.matches, out / "demo.html", title="AlgoVision demo - synthetic patterns")
    print(f"\nwrote {p} (charts in {out / 'charts'})")
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if getattr(args, "verbose", False) else logging.WARNING,
                        format="%(levelname)s %(name)s: %(message)s")
    if args.cmd == "patterns":
        for p in ALL_PATTERNS:
            al = [k for k, v in ALIASES.items() if v == p]
            print(f"{p:28s} aliases: {', '.join(al)}")
        return 0
    if args.cmd == "universe":
        for s in get_universe(args.name):
            print(s)
        return 0
    if args.cmd == "demo":
        return cmd_demo(args)
    if args.cmd == "research":
        from algovision.research.cli import cmd_research
        return cmd_research(args)
    if args.cmd == "deepdive":
        from algovision.research.cli import cmd_deepdive
        return cmd_deepdive(args)
    if args.cmd == "research-groups":
        from algovision.research.cli import cmd_groups
        return cmd_groups(args)
    if args.cmd == "research-rally":
        from algovision.research.cli import cmd_rally
        return cmd_rally(args)
    if args.cmd == "research-filters":
        from algovision.research.cli import cmd_filters
        return cmd_filters(args)
    if args.cmd == "research-volume":
        from algovision.research.cli import cmd_volume
        return cmd_volume(args)
    if args.cmd == "research-ma200":
        from algovision.research.cli import cmd_ma200
        return cmd_ma200(args)
    if args.cmd == "research-doji":
        from algovision.research.cli import cmd_doji
        return cmd_doji(args)
    if args.cmd == "story":
        import json as _json

        from algovision.briefs import fetch_sources
        from algovision.data.briefs_data import BriefsProvider
        from algovision.data.provider import _DEFAULT_CACHE
        from algovision.story import build_story, story_markdown

        cache = Path(args.cache_dir) if args.cache_dir else _DEFAULT_CACHE
        provider = DataProvider(cache_dir=cache, offline=args.offline)
        bench = provider.get("SPY", "2y", "1d")
        bp = BriefsProvider(cache_dir=cache, offline=args.offline)
        for s in args.symbols:
            s = s.upper()
            df = provider.get(s, "2y", "1d")
            data = bp.get(s)
            name = ((data.get("profile") or {}).get("price") or {}).get("longName") or ""
            src = fetch_sources(s, name, cache, args.offline)
            st_ = build_story(s, df, data, bench, cache, args.offline, headlines_around=src["around"])
            if args.json:
                print(_json.dumps(st_, ensure_ascii=False, indent=1, default=str))
            else:
                print(f"# {s} {name}\n" + "\n".join(story_markdown(st_, "he" if args.he else "en")))
        return 0
    if args.cmd == "factors":
        from algovision.research.cli import cmd_factors
        return cmd_factors(args)
    if args.cmd == "notify":
        from algovision.notify import deliver
        for ch, st in deliver(Path(args.file), args.subject, telegram=not args.no_telegram, email=not args.no_email,
                              summary=Path(args.summary) if args.summary else None, doc_name=args.doc_name,
                              caption=args.caption, use_bottom_line=args.bottom_line).items():
            print(f"{ch}: {st}")
        return 0
    if args.cmd == "wedge-report":
        import datetime as _dt
        from algovision.data.universe import load_snapshot
        from algovision.wedge_report import build_wedge_report, wedge_matches
        symbols = get_universe(args.universe)
        cache = Path(args.cache_dir) if args.cache_dir else DataProvider.__init__.__defaults__[0]
        provider = DataProvider(cache_dir=cache, offline=True, workers=args.workers)
        frames = provider.get_many(symbols, "2y", "1d")
        sectors = {x["symbol"]: x["sector"] for x in load_snapshot()["sp500"]}
        p = build_wedge_report(Path(args.out), args.date or _dt.date.today().isoformat(), frames, wedge_matches(frames, symbols), sectors,
                               cache_dir=cache, workers=args.workers, bench=provider.get_many(["SPY"], "2y", "1d").get("SPY"), offline=args.offline)
        print(p)
        return 0
    if args.cmd == "decide":
        from algovision import decide
        if not decide.available():
            print("no OpenRouter API key: set OPENROUTER_API_KEY or write it to ~/.algovision/openrouter.key", file=sys.stderr)
            return 1
        out = decide.decide_file(Path(args.file), symbols=args.symbols or None,
                                 progress=lambda i, n: print(f"  [{i}/{n}]", file=sys.stderr))
        if args.json:
            print(decide.summary_json(out))
        else:
            print(decide.decisions_table(out))
            cost = sum(d.get("cost") or 0 for d in out.values())
            print(f"{len(out)} decisions, ${cost:.4f}", file=sys.stderr)
        return 0
    if args.cmd == "peers":
        from algovision.peers import load_peers, peers_markdown
        symbols = get_universe(args.universe)
        cache = Path(args.cache_dir) if args.cache_dir else DataProvider.__init__.__defaults__[0]
        frames = DataProvider(cache_dir=cache, offline=True, workers=args.workers).get_many(symbols, "2y", "1d")
        want = [x.upper() for x in args.symbols]
        ctx = load_peers(frames, cache, symbols=want, refresh=args.refresh)
        for x in want:
            print(f"## {x}")
            print("\n".join(peers_markdown(ctx[x], "he" if args.he else "en")) if x in ctx else "no peer data (not in the cached universe)")
        return 0
    if args.cmd == "review":
        from algovision.review import write_review
        symbols = get_universe(args.universe)
        cache = Path(args.cache_dir) if args.cache_dir else DataProvider.__init__.__defaults__[0]
        provider = DataProvider(cache_dir=cache, offline=True, workers=args.workers)
        frames = provider.get_many(symbols, "2y", "1d")
        bench = provider.get_many(["SPY"], "2y", "1d").get("SPY")
        en, he, _ = write_review(Path(args.out), frames, bench, args.today)
        print((he if args.he else en).read_text(encoding="utf-8"))
        print(f"wrote {en} and {he}", file=sys.stderr)
        return 0
    if args.cmd == "lookback":
        from algovision.lookback import lookback_markdown, run_lookback
        symbols = get_universe(args.universe)
        cache = Path(args.cache_dir) if args.cache_dir else DataProvider.__init__.__defaults__[0]
        provider = DataProvider(cache_dir=cache, offline=True, workers=args.workers)
        frames = provider.get_many(symbols, "2y", "1d")
        bench = provider.get_many(["SPY"], "2y", "1d").get("SPY")
        res = run_lookback(Path(args.out), frames, bench)
        print("\n".join(lookback_markdown(res["rows"], res["forward"], "he" if args.he else "en")))
        if args.csv and len(res["forward"]):
            res["forward"].to_csv(args.csv, index=False)
            print(f"wrote {args.csv}", file=sys.stderr)
        return 0
    if args.cmd == "daily-report":
        from algovision.daily_report import build_report
        p = build_report(Path(args.out), args.universe, Path(args.cache_dir) if args.cache_dir else None, args.insider_days,
                         args.top, args.date, args.workers, briefs=not args.no_briefs)
        print(p.read_text(encoding="utf-8"))
        return 0
    if args.cmd == "insiders":
        from algovision.insiders_scan import insider_signals, format_signals
        symbols = get_universe(args.universe)
        cache = Path(args.cache_dir) if args.cache_dir else DataProvider.__init__.__defaults__[0]
        frames = DataProvider(cache_dir=cache, max_age_hours=args.max_age, offline=args.offline, workers=args.workers).get_many(symbols, "2y", "1d")
        sig, tx = insider_signals(frames, symbols, days=args.days, min_value=args.min_value, require_beaten=not args.any_regime,
                                  cache_dir=cache, progress=lambda i, n, k: print(f"  EDGAR day {i}/{n}, {k} trades", file=sys.stderr) if i % 10 == 0 or i == n else None)
        print(format_signals(sig, tx))
        if args.csv:
            sig.to_csv(args.csv, index=False)
        return 0
    if args.cmd == "growth":
        from algovision.growth import format_table, price_features, score, top_table
        from algovision.data.fundamentals import FundamentalsProvider
        from algovision.data.universe import load_snapshot
        import pandas as pd
        symbols = get_universe(args.universe)
        cache = Path(args.cache_dir) if args.cache_dir else DataProvider.__init__.__defaults__[0]
        frames = DataProvider(cache_dir=cache, max_age_hours=args.max_age, offline=args.offline, workers=args.workers).get_many(symbols, "2y", "1d")
        fund = FundamentalsProvider(cache_dir=cache, max_age_hours=max(args.max_age, 24), workers=args.workers, offline=args.offline).feature_table(symbols)
        sectors = {x["symbol"]: x["sector"] for x in load_snapshot()["sp500"]}
        sc = score(fund, price_features(frames), sectors)
        from algovision.growth import diversified_top
        t = top_table(diversified_top(sc, args.top, args.max_per_sector) if args.max_per_sector else sc, args.top)
        with pd.option_context("display.width", 250, "display.max_columns", None):
            print(format_table(t))
        if args.explain:
            for sym, r in t.iterrows():
                print(f"\n{sym}: {r['why']}")
        print(f"\n{len(sc)} of {len(fund)} symbols pass the filters (revenue growing yoy, positive FCF or operating profit).")
        if args.csv:
            sc.to_csv(args.csv)
            print(f"wrote {args.csv}")
        return 0
    if args.cmd == "journal":
        from algovision.journal import run as run_journal
        p = run_journal(Path(args.out), args.universe, args.period, Path(args.cache_dir) if args.cache_dir else None,
                        args.max_age, args.workers, args.date)
        print(p.read_text())
        return 0
    if args.cmd == "intraday":
        import json as _json
        from algovision.intraday import DEFAULT_ROOT, run as run_intraday
        res = run_intraday(Path(args.out) if args.out else DEFAULT_ROOT, args.universe, args.interval or ["1m"], args.period,
                           args.workers, args.backfill)
        for r in res:
            print(_json.dumps({k: v for k, v in r.items() if k != "days_touched"}, indent=1))
            print("days:", ", ".join(f"{d} {v['before']}->{v['after']}" for d, v in r["days_touched"].items()))
        return 0
    if args.cmd == "newsday":
        from algovision.research.cli import cmd_newsday
        return cmd_newsday(args)
    if args.cmd == "scan":
        return cmd_scan(args)
    return cmd_analyze(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
