import firebase_admin
from firebase_admin import credentials, messaging
from notifly.utils.config import settings
from notifly.utils.exceptions import NotificationError

firebase_app = None


def get_firebase_app():
    global firebase_app
    if firebase_app is None:
        try:
            if settings.FCM_CREDENTIALS_FILE:
                cred = credentials.Certificate(settings.FCM_CREDENTIALS_FILE)
            elif settings.FCM_CREDENTIALS_JSON:
                import json
                cred = credentials.Certificate(json.loads(settings.FCM_CREDENTIALS_JSON))
            else:
                raise NotificationError("Firebase credentials not provided in config.")

            firebase_app = firebase_admin.initialize_app(cred)
        except Exception as e:
            raise NotificationError(f"Failed to initialize Firebase: {e}")
    return firebase_app


def send_to_token(token: str, title: str, body: str, data: dict = None):
    try:
        app = get_firebase_app()
        message = messaging.Message(
            notification=messaging.Notification(title=title, body=body),
            token=token,
            data=data or {}
        )
        response = messaging.send(message, app=app)
        return response
    except Exception as e:
        raise NotificationError(f"Failed to send notification: {e}")


def send_to_topic(topic: str, title: str, body: str, data: dict = None):
    try:
        app = get_firebase_app()
        message = messaging.Message(
            notification=messaging.Notification(title=title, body=body),
            topic=topic,
            data=data or {}
        )
        response = messaging.send(message, app=app)
        return response
    except Exception as e:
        raise NotificationError(f"Failed to send topic notification: {e}")
