"""The Yahoo crumb handshake and the cache fallback of the briefs data (no network: a fake HTTP session)."""

import json
import os
import time
from datetime import datetime, timedelta, timezone

import pandas as pd
import pytest

from algovision import briefs as B
from algovision.data import briefs_data as BD
from algovision.data.synthetic import random_walk


class _Resp:
    def __init__(self, status, text="", payload=None):
        self.status_code, self.text, self._payload = status, text, payload

    def json(self):
        return self._payload if self._payload is not None else json.loads(self.text)


class FakeYahoo:
    """getcrumb answers with ``crumb_codes`` in turn (the last one repeats); quoteSummary and news always work."""

    def __init__(self, crumb_codes=(429,)):
        self.crumb_codes = list(crumb_codes)
        self.crumb_calls = 0
        self.summary_calls = 0

    def get(self, url, params=None, timeout=None, headers=None):
        if "getcrumb" in url:
            code = self.crumb_codes[min(self.crumb_calls, len(self.crumb_calls_list()) - 1)]
            self.crumb_calls += 1
            return _Resp(code, "AbC.crumb9" if code == 200 else "Too Many Requests")
        if "quoteSummary" in url:
            self.summary_calls += 1
            return _Resp(200, payload={"quoteSummary": {"result": [{"financialData": {"currentPrice": {"raw": 10.0},
                                                                                       "targetMeanPrice": {"raw": 13.0}}}]}})
        if "rss" in url:
            return _Resp(200, "<rss><item><title>Fake Corp news</title><pubDate>Tue, 15 Dec 2026 10:00:00 GMT</pubDate>"
                              "<description>x</description><link>https://example.com/a</link></item></rss>")
        if "search" in url:
            return _Resp(200, payload={"news": []})
        return _Resp(404, "")

    def crumb_calls_list(self):
        return self.crumb_codes


@pytest.fixture(autouse=True)
def _no_sec(monkeypatch):
    monkeypatch.setattr(BD, "edgar_8k", lambda *a, **k: [])
    monkeypatch.setattr(BD, "sec_cik", lambda *a, **k: "1")


def _session(fake, waits=(0, 5, 10)):
    slept = []
    s = BD.YahooSession(waits=list(waits), sleep=slept.append, session_factory=lambda: (fake, "fake"))
    return s, slept


def test_blocked_crumb_is_tried_a_few_times_then_never_again(tmp_path):
    fake = FakeYahoo((429,))
    s, slept = _session(fake)
    prov = BD.BriefsProvider(cache_dir=tmp_path, workers=4, session=s)
    out = prov.get_many([f"S{i}" for i in range(40)])
    assert len(out) == 40                                    # every stock still gets a record (news, filings)
    assert fake.crumb_calls == 6                              # 3 rounds x 2 hosts, not one burst per stock
    assert slept[:2] == [5, 10] and fake.summary_calls == 0
    rec = out["S0"]
    assert rec["profile"] == {} and rec["profile_ok"] is False and "429" in rec["profile_error"] and rec["news"]
    assert BD.yahoo_status(out) == {"fresh": 0, "cached": 0, "missing": 40}


def test_crumb_recovers_after_a_refusal(tmp_path):
    fake = FakeYahoo((429, 429, 200))
    s, slept = _session(fake)
    rec = BD.BriefsProvider(cache_dir=tmp_path, session=s).get("AAA")
    assert rec["profile_ok"] and rec["profile"]["financialData"]["currentPrice"] == 10.0 and slept == [5]


def _write_cache(tmp_path, symbol, fetched_days_ago, mtime_days_ago, ok=True):
    d = tmp_path / "briefs"
    d.mkdir(parents=True, exist_ok=True)
    when = (datetime.now(timezone.utc) - timedelta(days=fetched_days_ago)).isoformat(timespec="seconds")
    rec = {"symbol": symbol, "fetched": when, "profile": {"financialData": {"currentPrice": 9.0}}, "news": [], "filings": [], "filings_cik": "1"}
    if not ok:
        rec.update(profile_ok=False)
    p = d / f"{symbol}.json"
    p.write_text(json.dumps(rec))
    t = time.time() - mtime_days_ago * 86400
    os.utime(p, (t, t))
    return when


def test_blocked_crumb_falls_back_to_the_last_good_copy(tmp_path):
    when = _write_cache(tmp_path, "OLD", fetched_days_ago=3, mtime_days_ago=3)
    _write_cache(tmp_path, "ANCIENT", fetched_days_ago=30, mtime_days_ago=30)
    s, _ = _session(FakeYahoo((429,)), waits=(0,))
    prov = BD.BriefsProvider(cache_dir=tmp_path, session=s)
    out = prov.get_many(["OLD", "ANCIENT", "NEW"])
    assert out["OLD"]["profile"]["financialData"]["currentPrice"] == 9.0 and out["OLD"]["profile_from"] == when[:10]
    assert out["ANCIENT"]["profile"] == {} and "profile_from" not in out["ANCIENT"]
    assert BD.yahoo_status(out) == {"fresh": 0, "cached": 1, "missing": 2}
    # the fallback record keeps the original date, so the staleness limit still counts from the last good fetch
    again = json.loads((tmp_path / "briefs" / "OLD.json").read_text())
    assert again["profile_fetched"] == when and again["profile_ok"] is False


def test_a_failed_record_is_retried_on_the_rerun(tmp_path):
    _write_cache(tmp_path, "RRR", fetched_days_ago=0, mtime_days_ago=0, ok=False)
    fake = FakeYahoo((200,))
    s, _ = _session(fake)
    rec = BD.BriefsProvider(cache_dir=tmp_path, session=s).get("RRR")
    assert fake.summary_calls == 1 and rec["profile_ok"]
    # a good fresh record is served from the cache
    rec2 = BD.BriefsProvider(cache_dir=tmp_path, session=s).get("RRR")
    assert fake.summary_calls == 1 and rec2["profile_ok"]


def test_offline_still_reads_failed_records(tmp_path):
    _write_cache(tmp_path, "OFF", fetched_days_ago=0, mtime_days_ago=0, ok=False)
    assert BD.BriefsProvider(cache_dir=tmp_path, offline=True).get("OFF")["symbol"] == "OFF"


def test_briefs_file_discloses_missing_yahoo_data(tmp_path, monkeypatch):
    df = random_walk(400, seed=5)
    datas = {"FRESH": {"profile": {"financialData": {"currentPrice": 10.0}}, "news": [], "profile_ok": True},
             "CACH": {"profile": {"financialData": {"currentPrice": 10.0}}, "news": [], "profile_ok": False, "profile_from": "2026-12-12"},
             "NONE": {"profile": {}, "news": [], "profile_ok": False}}

    class FakeProvider:
        def __init__(self, *a, **k):
            pass

        def get_many(self, symbols, progress=None):
            return {s: datas[s] for s in symbols}

    monkeypatch.setattr("algovision.data.briefs_data.BriefsProvider", FakeProvider)
    monkeypatch.setattr("algovision.data.newsfeed.google_news", lambda *a, **k: [])
    monkeypatch.setattr("algovision.data.newsfeed.stocktwits", lambda *a, **k: {})
    frames = {s: df for s in datas}
    path, rows = B.write_briefs(tmp_path, "2026-12-17", list(datas), frames, {s: ["news-day"] for s in datas}, cache_dir=tmp_path)
    text = path.read_text()
    assert len(rows) == 3 and "no data" not in text                       # a refused crumb no longer empties the brief
    assert "Yahoo refused today's analyst / estimate request" in text and "1 have today's analyst data" in text
    assert "from Yahoo data of 2026-12-12" in text and "are missing: Yahoo refused" in text
    assert {r["symbol"]: r["yahoo"] for r in rows} == {"FRESH": "fresh", "CACH": "cached 2026-12-12", "NONE": "missing"}
    from algovision.daily_he import yahoo_note_he
    assert yahoo_note_he(rows) and "Yahoo סירב" in yahoo_note_he(rows)[0]
    assert B.yahoo_summary([r for r in rows if r["yahoo"] == "fresh"]) == ""
