"""Email a CSV report as an attachment through Gmail."""
import mimetypes
import os
import smtplib
import ssl
from email.message import EmailMessage
from getpass import getpass
from pathlib import Path

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
SENDER = "riya@example.com"      # your Gmail address
RECEIVER = "aman@example.com"


def build_message(attachment: Path) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = SENDER
    msg["To"] = RECEIVER
    msg["Subject"] = "Monthly marks report"
    msg.set_content(
        "Hello,\n\n"
        "Please find this month's marks report attached.\n\n"
        "Regards,\nRiya\n"
    )
    mime_type, _ = mimetypes.guess_type(attachment.name)
    maintype, subtype = (mime_type or "application/octet-stream") \
        .split("/")
    msg.add_attachment(attachment.read_bytes(), maintype=maintype,
                       subtype=subtype, filename=attachment.name)
    return msg


def get_password() -> str:
    password = os.environ.get("EMAIL_APP_PASSWORD")
    if not password:
        password = getpass("App Password: ")
    return password


def send(msg: EmailMessage, password: str) -> None:
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT,
                          context=context) as server:
        server.login(SENDER, password)
        server.send_message(msg)


def main() -> None:
    attachment = Path("marks.csv")
    if not attachment.exists():
        print(f"{attachment} not found.")
        return
    msg = build_message(attachment)
    try:
        send(msg, get_password())
    except smtplib.SMTPAuthenticationError:
        print("Login failed. Check the address and App Password.")
    except (smtplib.SMTPException, OSError) as error:
        print(f"Could not send the email: {error}")
    else:
        print(f"Sent '{msg['Subject']}' to {RECEIVER}.")


if __name__ == "__main__":
    main()
