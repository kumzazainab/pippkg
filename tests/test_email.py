import pytest
from notifly.utils.email import send_email
from notifly.utils.exceptions import EmailError

def test_send_email_missing_credentials(monkeypatch):
    """Check if EmailError is raised when credentials are missing."""
    # override env vars for test
    monkeypatch.setenv("SMTP_USERNAME", "")
    monkeypatch.setenv("SMTP_PASSWORD", "")

    with pytest.raises(EmailError):
        send_email(["test@example.com"], "Test Subject", text="Hello")


@pytest.mark.skip(reason="Needs real SMTP credentials to test actual sending")
def test_send_email_real():
    """⚠️ This will only work if you have valid SMTP settings in .env"""
    result = send_email(
        ["receiver@example.com"],
        "Test Email",
        text="This is a plain text email",
        html="<p>This is <b>HTML</b> content</p>"
    )
    assert result is True
