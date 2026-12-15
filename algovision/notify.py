"""Deliver a report file to Telegram and/or e-mail.

Configuration is by environment variables only (never stored in the repo):

* Telegram, direct: ``TELEGRAM_BOT_TOKEN`` (from @BotFather) and ``TELEGRAM_CHAT_ID`` (your chat with the bot).
* Telegram, relay (legacy; Val Town shuts down 2027-01-10): ``TELEGRAM_RELAY_URL`` and ``TELEGRAM_RELAY_SECRET`` - an HTTPS endpoint that holds the bot
  credentials itself and accepts ``POST {"text", "secret"}`` or ``POST {"filename", "content", "caption", "secret"}``
  (the existing Val Town relay used by the other routines). Used when the direct variables are absent.
* E-mail (SMTP): ``SMTP_HOST`` (default smtp.gmail.com), ``SMTP_PORT`` (default 587), ``SMTP_USER``,
  ``SMTP_PASSWORD`` (for Gmail: an app password), ``REPORT_EMAIL_TO`` (default = SMTP_USER).

Channels whose variables are missing are skipped with a note, so the same command works everywhere.

Delivery format (both channels): a short "what is new" text (``new_latest.md`` next to the report, written by
``daily-report``) and the full report as an attached ``.md`` file. The report body itself is never sent as text.
"""

from __future__ import annotations

import os
import re
import smtplib
from email.message import EmailMessage
from pathlib import Path
from typing import Dict, List, Optional

TELEGRAM_LIMIT = 4000


def _chunks(text: str, limit: int = TELEGRAM_LIMIT) -> List[str]:
    out, cur = [], ""
    for line in text.splitlines(keepends=True):
        if len(cur) + len(line) > limit and cur:
            out.append(cur)
            cur = ""
        while len(line) > limit:                       # a single over-long line
            out.append(line[:limit])
            line = line[limit:]
        cur += line
    if cur:
        out.append(cur)
    return out


def _relay() -> Optional[Dict[str, str]]:
    url, secret = os.environ.get("TELEGRAM_RELAY_URL"), os.environ.get("TELEGRAM_RELAY_SECRET")
    return {"url": url, "secret": secret} if url and secret else None


def _relay_post(payload: Dict[str, str], timeout: int) -> Dict:
    import requests

    relay = _relay()
    if not relay:
        raise RuntimeError("TELEGRAM_RELAY_URL / TELEGRAM_RELAY_SECRET not set")
    r = requests.post(relay["url"], json={**payload, "secret": relay["secret"]}, timeout=timeout)
    body = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
    if not r.ok or not body.get("ok", False):
        raise RuntimeError(f"relay returned {r.status_code}: {body.get('error') or body.get('telegram') or r.text[:200]}")
    return body


_MD_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def telegram_html(text: str) -> str:
    """Markdown links -> <a>, everything else HTML-escaped (Telegram parse_mode=HTML); leading '# ' becomes bold."""
    import html as _html

    out = []
    for line in text.splitlines():
        parts, pos = [], 0
        for m in _MD_LINK.finditer(line):
            parts.append(_html.escape(line[pos:m.start()]))
            parts.append(f'<a href="{_html.escape(m.group(2), quote=True)}">{_html.escape(m.group(1))}</a>')
            pos = m.end()
        parts.append(_html.escape(line[pos:]))
        joined = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", "".join(parts))
        if line.startswith("# "):
            joined = "<b>" + joined[2:] + "</b>"
        elif line.startswith("## "):
            joined = "<b>" + joined[3:] + "</b>"
        out.append(joined)
    return "\n".join(out)


def send_telegram(text: str, token: Optional[str] = None, chat_id: Optional[str] = None, timeout: int = 30,
                  html: bool = False) -> int:
    """Send ``text`` as one or more plain-text messages; returns the number of messages sent.

    Uses the bot API directly when ``TELEGRAM_BOT_TOKEN``/``TELEGRAM_CHAT_ID`` are set, otherwise the relay.
    """
    import requests

    token = token or os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = chat_id or os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        if _relay():
            return int(_relay_post({"text": text, **({"parse_mode": "HTML"} if html else {})}, timeout=max(timeout, 60)).get("sent", 1))
        raise RuntimeError("TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID (or TELEGRAM_RELAY_URL / TELEGRAM_RELAY_SECRET) not set")
    n = 0
    for part in _chunks(text):
        payload = {"chat_id": chat_id, "text": part, "disable_web_page_preview": True}
        if html:
            payload["parse_mode"] = "HTML"
        r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", json=payload, timeout=timeout)
        if not r.ok:  # never echo the URL: it holds the token
            raise RuntimeError(f"telegram sendMessage failed ({r.status_code}): {r.text[:200]}")
        n += 1
    return n


def send_telegram_document(path: Path, token: Optional[str] = None, chat_id: Optional[str] = None, caption: str = "",
                           timeout: int = 60, filename: Optional[str] = None) -> None:
    import requests

    token = token or os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = chat_id or os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        if _relay():
            _relay_post({"filename": filename or Path(path).name, "content": Path(path).read_text(encoding="utf-8"),
                         "caption": caption[:1000]}, timeout=timeout)
            return
        raise RuntimeError("TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID (or TELEGRAM_RELAY_URL / TELEGRAM_RELAY_SECRET) not set")
    with open(path, "rb") as fh:
        r = requests.post(f"https://api.telegram.org/bot{token}/sendDocument", data={"chat_id": chat_id, "caption": caption[:1000]},
                          files={"document": (filename or Path(path).name, fh)}, timeout=timeout)
    if not r.ok:  # never echo the URL: it holds the token
        raise RuntimeError(f"telegram sendDocument failed ({r.status_code}): {r.text[:200]}")


def markdown_to_html(text: str) -> str:
    try:
        import markdown as _md
        body = _md.markdown(text, extensions=["tables"])
    except Exception:  # noqa: BLE001
        import html
        body = "<pre>" + html.escape(text) + "</pre>"
    return ("<html><body style='font-family:system-ui,Arial,sans-serif;font-size:14px'>"
            "<style>table{border-collapse:collapse;font-size:12px}td,th{border:1px solid #ddd;padding:3px 6px}</style>"
            + body + "</body></html>")


def send_email(subject: str, text: str, to: Optional[str] = None, html: Optional[str] = None,
               attachment: Optional[Path] = None) -> str:
    host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
    port = int(os.environ.get("SMTP_PORT", "587"))
    user, password = os.environ.get("SMTP_USER"), os.environ.get("SMTP_PASSWORD")
    to = to or os.environ.get("REPORT_EMAIL_TO") or user
    if not user or not password or not to:
        raise RuntimeError("SMTP_USER / SMTP_PASSWORD (and optionally REPORT_EMAIL_TO) not set")
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, user, to
    msg.set_content(text)
    if html:
        msg.add_alternative(html, subtype="html")
    if attachment is not None:
        msg.add_attachment(Path(attachment).read_bytes(), maintype="text", subtype="markdown", filename=Path(attachment).name)
    with smtplib.SMTP(host, port, timeout=60) as s:
        s.starttls()
        s.login(user, password)
        s.send_message(msg)
    return to


_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def bottom_line(md: str) -> str:
    """The title line plus the "השורה התחתונה" (bottom line) section of a Hebrew review, up to the next "## "."""
    lines = md.splitlines()
    title = lines[0] if lines else ""
    start = next((i for i, l in enumerate(lines) if l.startswith("## השורה התחתונה")), None)
    if start is None:
        return title
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join([title, ""] + lines[start:end]).strip()


def deliver(path: Path, subject: Optional[str] = None, telegram: bool = True, email: bool = True,
            summary: Optional[Path] = None, doc_name: Optional[str] = None, caption: Optional[str] = None,
            use_bottom_line: bool = False) -> Dict[str, str]:
    """Send the "what is new" note as text and the report as an attached file through every configured channel.

    ``summary`` defaults to ``new_latest.md`` next to the report; when it does not exist, a one-line note is used.
    ``use_bottom_line`` takes the note from the file's own "השורה התחתונה" section instead (the Hebrew review).
    ``doc_name`` / ``caption`` may hold ``{date}``, filled with the first YYYY-MM-DD in the file's title.
    Returns {channel: status}.
    """
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip() if text else path.name
    m = _DATE.search(title)
    date = m.group(0) if m else "latest"
    subject = subject or title
    if use_bottom_line:
        note = bottom_line(text)
    else:
        summary = Path(summary) if summary else path.with_name("new_latest.md")
        note = summary.read_text(encoding="utf-8") if summary.exists() else f"{subject}. Full report attached."
    doc_name = doc_name.replace("{date}", date) if doc_name else None
    caption = (caption or subject).replace("{date}", date)
    status: Dict[str, str] = {}
    if telegram:
        try:
            n = send_telegram(telegram_html(note), html=True)
            send_telegram_document(path, caption=caption[:1000], filename=doc_name)
            status["telegram"] = f"sent ({n} message(s) + file)"
        except Exception as exc:  # noqa: BLE001
            status["telegram"] = f"skipped: {exc}"
    if email:
        try:
            to = send_email(subject, note, html=markdown_to_html(note), attachment=path)
            status["email"] = f"sent to {to} (note + attachment)"
        except Exception as exc:  # noqa: BLE001
            status["email"] = f"skipped: {exc}"
    return status
