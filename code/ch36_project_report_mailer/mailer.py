"""Build and send report-card emails (see Chapter 33)."""
import os
import re
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
SENDER = os.environ.get("EMAIL_ADDRESS", "teacher@example.com")
EMAIL_PATTERN = r"[\w.+-]+@[\w-]+(\.[\w-]+)+"


def is_valid_email(address: str) -> bool:
    return re.fullmatch(EMAIL_PATTERN, address) is not None


def build_email(receiver: str, subject: str, body: str,
                attachment: Path | None = None) -> EmailMessage:
    if not is_valid_email(receiver):
        raise ValueError(f"'{receiver}' is not a valid email address.")
    msg = EmailMessage()
    msg["From"] = SENDER
    msg["To"] = receiver
    msg["Subject"] = subject
    msg.set_content(body)
    if attachment is not None:
        msg.add_attachment(attachment.read_bytes(), maintype="text",
                           subtype="csv", filename=attachment.name)
    return msg


def send_email(msg: EmailMessage, password: str) -> None:
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT,
                          context=context) as server:
        server.login(SENDER, password)
        server.send_message(msg)
