import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from notifly.utils.config import settings
from notifly.utils.exceptions import EmailError


def send_email(to: list[str], subject: str, html: str = None, text: str = None):
    """
    Send an email using SMTP settings from utils.config.

    Args:
        to (list[str]): List of recipient email addresses
        subject (str): Email subject
        html (str): HTML content of the email
        text (str): Plain text content of the email

    Returns:
        bool: True if email sent successfully, raises EmailError otherwise
    """
    if not settings.SMTP_USERNAME or not settings.SMTP_PASSWORD:
        raise EmailError("SMTP credentials are not configured in settings.")

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = settings.SMTP_FROM or settings.SMTP_USERNAME
        msg["To"] = ", ".join(to)

        if text:
            msg.attach(MIMEText(text, "plain"))
        if html:
            msg.attach(MIMEText(html, "html"))

        if settings.SMTP_USE_SSL:
            server = smtplib.SMTP_SSL(settings.SMTP_HOST, settings.SMTP_PORT)
        else:
            server = smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT)
            if settings.SMTP_USE_TLS:
                server.starttls()

        server.login(settings.SMTP_USERNAME, settings.SMTP_PASSWORD)
        server.sendmail(msg["From"], to, msg.as_string())
        server.quit()

        return True

    except Exception as e:
        raise EmailError(f"Failed to send email: {e}")
