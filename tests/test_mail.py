import imaplib
from typing import cast

import pytest

from weekly_ai_briefing.config import RECIPIENTS, SENDER_EMAIL
from weekly_ai_briefing.edition.sections import Section
from weekly_ai_briefing.publishing import mail as mailer


class FakeImap:
    def __init__(self, lines):
        self.lines = lines

    def list(self):
        return "OK", self.lines


def fake_imap(lines) -> imaplib.IMAP4_SSL:
    return cast(imaplib.IMAP4_SSL, FakeImap(lines))


GMAIL_LINES = [
    b'(\\HasNoChildren) "/" "INBOX"',
    b'(\\HasNoChildren \\Sent) "/" "[Gmail]/Sent Mail"',
    b'(\\HasNoChildren \\Trash) "/" [Gmail]/Trash',
    None,
]


def test_find_special_folder_quotes_name():
    imap = fake_imap(GMAIL_LINES)
    assert mailer.find_special_folder(imap, r"\Sent") == '"[Gmail]/Sent Mail"'
    assert mailer.find_special_folder(imap, r"\Trash") == '"[Gmail]/Trash"'


def test_find_special_folder_missing_raises():
    with pytest.raises(RuntimeError):
        mailer.find_special_folder(fake_imap(GMAIL_LINES[:1]), r"\Sent")


def test_build_message_addresses_all_recipients():
    message = mailer.build_message(SENDER_EMAIL, "Subj", "Body", "<p>Body</p>")
    assert message["Subject"] == "Subj"
    assert message["To"] == ", ".join(RECIPIENTS)
    assert message["Message-ID"].endswith("@gmail.com>")


def test_build_message_carries_text_and_html_alternatives():
    m = mailer.build_message(SENDER_EMAIL, "Subj", "Body", "<p>Body</p>")
    assert m.get_content_type() == "multipart/alternative"
    plain, html = m.get_body(("plain",)), m.get_body(("html",))
    assert plain is not None and html is not None
    assert plain.get_content() == "Body\n"
    assert "<p>Body</p>" in html.get_content()


def test_sender_is_recipient_ignores_case_and_display_name():
    assert mailer.sender_is_recipient(SENDER_EMAIL.upper())
    assert not mailer.sender_is_recipient("someone@else.com")


def test_send_email_requires_password(monkeypatch):
    monkeypatch.delenv("GMAIL_APP_PASSWORD", raising=False)
    with pytest.raises(RuntimeError, match="GMAIL_APP_PASSWORD"):
        mailer.send_email("s", "b", "<p>b</p>")


class FakeSmtp:
    sent: list = []

    def __init__(self, host, port):
        self.logged_in = None

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def login(self, user, password):
        self.logged_in = (user, password)

    def send_message(self, message):
        FakeSmtp.sent.append((self.logged_in, message))


@pytest.fixture
def deleted_copies(monkeypatch):
    FakeSmtp.sent = []
    monkeypatch.setattr(mailer.smtplib, "SMTP_SSL", FakeSmtp)
    monkeypatch.setenv("GMAIL_APP_PASSWORD", "secret")
    deleted = []
    monkeypatch.setattr(mailer, "delete_sent_copy", lambda *args: deleted.append(args))
    return deleted


def test_send_email_to_self_keeps_single_copy(deleted_copies, monkeypatch):
    monkeypatch.delenv("GMAIL_USER", raising=False)
    mailer.send_email("Subj", "Body", "<p>Body</p>")
    assert len(FakeSmtp.sent) == 1
    assert FakeSmtp.sent[0][0] == (SENDER_EMAIL, "secret")
    assert deleted_copies == []


def test_send_email_from_other_account_deletes_sent_copy(deleted_copies, monkeypatch):
    monkeypatch.setenv("GMAIL_USER", "other@example.com")
    mailer.send_email("Subj", "Body", "<p>Body</p>")
    ((sender, password, message_id),) = deleted_copies
    assert (sender, password) == ("other@example.com", "secret")
    assert message_id == FakeSmtp.sent[0][1]["Message-ID"]


def test_email_body_links_the_page_and_each_section():
    sections = [Section("Quantum Computing", "## Quantum Computing\n"), Section("Outlook", "## Outlook\n")]
    body = mailer.email_body("2026-10-17", "https://example.org/p.html", sections)
    assert "dated 2026-10-17" in body
    assert "1. Quantum Computing: https://example.org/p.html#section-1" in body
    assert "2. Outlook: https://example.org/p.html#section-2" in body


def test_email_html_links_each_section_and_escapes_titles():
    html = mailer.email_html(
        "2026-10-17",
        "https://example.org/p.html",
        [Section("Q & A", "## Q & A\n"), Section("Outlook", "## Outlook\n")],
    )
    assert '<a href="https://example.org/p.html">read and listen to</a>' in html
    assert '<a href="https://example.org/p.html#section-1">Q &amp; A</a>' in html
    assert '<a href="https://example.org/p.html#section-2">Outlook</a>' in html


@pytest.fixture
def latest_edition(tmp_path, monkeypatch):
    history = tmp_path / "history"
    history.mkdir()
    (history / "2026-10-17-ai-outlook-briefing.md").write_text(
        "## Orientation\n\nIntro.\n\n## Source Notes and Attribution\n\nSources.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(mailer, "MARKDOWN_FOLDER", history)
    emails = []
    monkeypatch.setattr(mailer, "send_email", lambda **kw: emails.append(kw))
    monkeypatch.setattr(mailer, "page_is_live", lambda url: True)
    return emails


def test_send_latest_edition_sends_one_link_message_when_page_is_live(latest_edition):
    mailer.send_latest_edition()
    (email,) = latest_edition
    assert email["subject"] == "AI Off-Consensus: The Entropy Brief - 2026-10-17"
    assert mailer.edition_page_url("2026-10-17-ai-outlook-briefing") in email["body"]
    assert set(email) == {"subject", "body", "html_body"}


def test_send_latest_edition_refuses_until_page_is_live(latest_edition, monkeypatch):
    monkeypatch.setattr(mailer, "page_is_live", lambda url: False)
    with pytest.raises(RuntimeError, match="not live"):
        mailer.send_latest_edition()
    assert latest_edition == []
