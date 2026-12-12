# Environment:
#   GMAIL_USER          optional; sending account (default: the recipient address)
#   GMAIL_APP_PASSWORD  required;
#        a Google app password for the sending account
#        see https://myaccount.google.com/apppasswords

import imaplib
import os
import smtplib
import time
from email.message import EmailMessage
from email.utils import make_msgid, parseaddr

from weekly_ai_briefing.config import (
    IMAP_HOST,
    MARKDOWN_FOLDER,
    RECIPIENTS,
    SENDER_EMAIL,
    SENT_COPY_ATTEMPTS,
    SENT_COPY_DELAY_SECONDS,
    SMTP_HOST,
    SMTP_PORT,
)
from weekly_ai_briefing.edition.bottom_matter import split_bottom_matter
from weekly_ai_briefing.edition.files import edition_page_url, latest_briefing, page_stem
from weekly_ai_briefing.edition.sections import Section, split_sections
from weekly_ai_briefing.publishing.site import page_is_live
from weekly_ai_briefing.rendering.templates import render_template


def email_subject(date: str) -> str:
    return f"AI Off-Consensus: The Entropy Brief - {date}"


def email_body(date: str, page_url: str, sections: list[Section]) -> str:
    lines = [
        "Hi Steve,",
        "",
        f"This week's AI briefing (dated {date}) is ready to read and listen to:",
        page_url,
        "",
        "Sections:",
        *(
            f"{number}. {section.title}: {page_url}#section-{number}"
            for number, section in enumerate(sections, start=1)
        ),
    ]
    return "\n".join(lines) + "\n"


def email_html(date: str, page_url: str, sections: list[Section]) -> str:
    """The HTML alternative of email_body: the same greeting, page link and section links."""
    return render_template(
        "email_base.html.j2",
        subject=email_subject(date),
        date=date,
        page_url=page_url,
        sections=sections,
    )


def find_special_folder(imap: imaplib.IMAP4_SSL, attribute: str) -> str:
    r"""Returns the quoted name of the mailbox flagged with attribute, e.g. \Sent.

    Gmail's folder names are localized ("[Gmail]/Sent Mail", "[Google Mail]/...")
    but the special-use attributes are not.
    """
    _, lines = imap.list()
    for line in lines:
        if not isinstance(line, bytes):
            continue
        flags = line.split(b")", 1)[0].split()
        if attribute.encode() in flags:
            name = line.decode().rsplit(' "/" ', 1)[1]
            return name if name.startswith('"') else f'"{name}"'
    raise RuntimeError(f"No {attribute} mailbox found")


def delete_sent_copy(sender: str, password: str, message_id: str) -> None:
    """Permanently deletes the copy Gmail saved in the sender's Sent folder."""
    with imaplib.IMAP4_SSL(IMAP_HOST) as imap:
        imap.login(sender, password)
        sent_folder = find_special_folder(imap, r"\Sent")
        trash_folder = find_special_folder(imap, r"\Trash")

        imap.select(sent_folder)
        for _ in range(SENT_COPY_ATTEMPTS):
            _, data = imap.uid("SEARCH", "HEADER", "Message-ID", message_id)
            uids = data[0]
            if isinstance(uids, bytes) and uids:
                break
            time.sleep(SENT_COPY_DELAY_SECONDS)
            imap.noop()
        else:
            print(f"  Sent copy of {message_id} not found; leaving it")
            return
        # In Gmail, expunging from Sent only removes the label; the message must
        # go through Trash to actually be deleted.
        imap.uid("MOVE", uids.decode().replace(" ", ","), trash_folder)

        imap.select(trash_folder)
        _, data = imap.uid("SEARCH", "HEADER", "Message-ID", message_id)
        uids = data[0]
        if isinstance(uids, bytes) and uids:
            imap.uid("STORE", uids.decode().replace(" ", ","), "+FLAGS", r"(\Deleted)")
            imap.expunge()
    print("  Deleted the sent copy")


def build_message(sender: str, subject: str, body: str, html_body: str) -> EmailMessage:
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = ", ".join(RECIPIENTS)
    message["Message-ID"] = make_msgid(domain=sender.split("@")[-1])
    message.set_content(body)
    message.add_alternative(html_body, subtype="html")
    return message


def sender_is_recipient(sender: str) -> bool:
    return parseaddr(sender)[1].lower() in [parseaddr(x)[1].lower() for x in RECIPIENTS]


def send_email(subject: str, body: str, html_body: str) -> None:
    password = os.environ.get("GMAIL_APP_PASSWORD")
    if not password:
        raise RuntimeError("Set GMAIL_APP_PASSWORD to a Google app password")
    sender = os.environ.get("GMAIL_USER", SENDER_EMAIL)
    message = build_message(sender, subject, body, html_body)

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.login(sender, password)
        smtp.send_message(message)
    print(f"Emailed {subject} to {', '.join(RECIPIENTS)}")

    # Mailing yourself stores one message labelled both Inbox and Sent, so
    # there is no second copy to delete (deleting it would empty the Inbox too).
    if not sender_is_recipient(sender):
        delete_sent_copy(sender, password, message["Message-ID"])


def send_latest_edition() -> None:
    """Emails the link to the latest briefing's page, which must already be live."""
    briefing_path, date = latest_briefing(MARKDOWN_FOLDER)
    _, body = split_bottom_matter(briefing_path.read_text(encoding="utf-8"))
    sections = split_sections(body)
    page_url = edition_page_url(page_stem(date))
    if not page_is_live(page_url):
        raise RuntimeError(
            f"{page_url} is not live; run 'weekly-ai-briefing site', push, wait for GitHub Pages to build, then retry",
        )
    send_email(
        subject=email_subject(date),
        body=email_body(date, page_url, sections),
        html_body=email_html(date, page_url, sections),
    )
