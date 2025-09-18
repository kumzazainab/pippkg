import pytest
from notifly.utils.firebase import send_to_token
from notifly.utils.exceptions import NotificationError

def test_send_to_token_without_credentials(monkeypatch):
    """Check if NotificationError is raised when Firebase creds are missing."""
    monkeypatch.delenv("FCM_CREDENTIALS_FILE", raising=False)
    monkeypatch.delenv("FCM_CREDENTIALS_JSON", raising=False)

    with pytest.raises(NotificationError):
        send_to_token("fake_device_token", "Test", "Hello")

@pytest.mark.skip(reason="Needs real Firebase credentials and device token")
def test_send_to_token_real():
    """⚠️ This will only run with real Firebase service account & device token"""
    response = send_to_token(
        "your_real_device_token",
        "Hello",
        "Testing notification from utils pkg"
    )
    assert response is not None
