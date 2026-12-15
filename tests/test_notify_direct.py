"""Telegram delivery without Val Town: direct Bot API, document name/caption, the review's bottom line. No network."""
from pathlib import Path

import requests

from algovision import notify


class _Resp:
    ok = True
    status_code = 200
    text = ""
    headers = {"content-type": "application/json"}

    def json(self):
        return {"ok": True}


def _direct(monkeypatch):
    calls = []

    def fake_post(url, json=None, data=None, files=None, timeout=None):
        if files:
            name, fh = files["document"]
            calls.append((url, {"data": data, "name": name, "content": fh.read().decode("utf-8")}))
        else:
            calls.append((url, json))
        return _Resp()

    monkeypatch.setattr(requests, "post", fake_post)
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:abc")
    monkeypatch.setenv("TELEGRAM_CHAT_ID", "42")
    for k in ("TELEGRAM_RELAY_URL", "TELEGRAM_RELAY_SECRET", "SMTP_USER", "SMTP_PASSWORD"):
        monkeypatch.delenv(k, raising=False)
    return calls


def test_daily_goes_straight_to_bot_api(tmp_path, monkeypatch):
    calls = _direct(monkeypatch)
    daily = tmp_path / "daily_latest.md"
    daily.write_text("# AlgoVision: הדוח היומי בעברית - 2026-12-14\n\nטבלאות", encoding="utf-8")
    note = tmp_path / "new_he_latest.md"
    note.write_text("# AlgoVision 2026-12-14: מה חדש\n- [CASY](https://www.tradingview.com/chart/?symbol=CASY)\n", encoding="utf-8")
    st = notify.deliver(daily, summary=note, email=False, doc_name="algovision_daily_{date}.md",
                        caption="AlgoVision {date}: הקובץ היומי המלא")
    assert st["telegram"].startswith("sent")
    assert calls[0][0] == "https://api.telegram.org/bot123:abc/sendMessage"
    assert calls[0][1]["chat_id"] == "42" and calls[0][1]["parse_mode"] == "HTML"
    assert "<b>AlgoVision 2026-12-14: מה חדש</b>" in calls[0][1]["text"] and "טבלאות" not in calls[0][1]["text"]
    assert calls[1][0] == "https://api.telegram.org/bot123:abc/sendDocument"
    assert calls[1][1]["name"] == "algovision_daily_2026-12-14.md"
    assert calls[1][1]["data"]["caption"] == "AlgoVision 2026-12-14: הקובץ היומי המלא"
    assert "relay" not in "".join(u for u, _ in calls)


def test_review_sends_bottom_line_then_whole_file(tmp_path, monkeypatch):
    calls = _direct(monkeypatch)
    review = tmp_path / "review_he_latest.md"
    review.write_text("# AlgoVision: סקירת מסקנות - 2026-12-14\n\nמבוא\n\n## השורה התחתונה\n- **עבד**: טריז\n\n"
                      "## לפי טבלה (20 נרות)\n| a |\n", encoding="utf-8")
    st = notify.deliver(review, email=False, use_bottom_line=True, doc_name="algovision_review_{date}.md")
    assert st["telegram"].startswith("sent")
    text = calls[0][1]["text"]
    assert "<b>השורה התחתונה</b>" in text and "<b>עבד</b>" in text
    assert "מבוא" not in text and "לפי טבלה" not in text
    assert calls[1][1]["name"] == "algovision_review_2026-12-14.md" and "לפי טבלה" in calls[1][1]["content"]


def test_telegram_error_does_not_leak_token(tmp_path, monkeypatch):
    _direct(monkeypatch)

    class _Bad(_Resp):
        ok = False
        status_code = 400
        text = '{"ok":false,"description":"Bad Request: chat not found"}'

    monkeypatch.setattr(requests, "post", lambda *a, **k: _Bad())
    f = tmp_path / "r.md"
    f.write_text("# t - 2026-12-14\n", encoding="utf-8")
    st = notify.deliver(f, email=False)
    assert st["telegram"].startswith("skipped") and "123:abc" not in st["telegram"] and "chat not found" in st["telegram"]
