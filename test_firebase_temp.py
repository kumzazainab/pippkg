import os
from dotenv import load_dotenv

load_dotenv('temporary.env')

from notifly.utils.firebase import send_to_token, send_to_topic
from notifly.utils.exceptions import NotificationError

FCM_TOKEN = 'cZgPMmsm0fAdw6CiKHpGa0:APA91bFx-1UjcSCguqduSW7GGxZmjn-70UpNiDhb3b553Np_HT6u-X2vx8hbFNXgyvAOnYEpj2mECThooR-joIQXQjfyE_vSPRRZItaB8dAu8oG6HMQhqrg'

TOPIC_NAME = 'test-sams-pkg'

def test_send_to_token():
    try:
        response = send_to_token(
            token=FCM_TOKEN,
            title="Test Notification",
            body="This is a test notification from local pip package",
            data={"key1": "value1"}
        )
        print("Notification sent successfully to token!")
        print("Firebase Response:", response)
    except NotificationError as e:
        print("Error sending notification to token:", e)
    except Exception as e:
        print("Unexpected error:", e)

def test_send_to_topic():
    try:
        response = send_to_topic(
            topic=TOPIC_NAME,
            title="Test Topic Notification",
            body="This message is sent to all subscribers of the topic",
            data={"info": "test"}
        )
        print("Topic notification sent successfully!")
        print("Firebase Response:", response)
    except NotificationError as e:
        print("Error sending topic notification:", e)
    except Exception as e:
        print("Unexpected error:", e)

if __name__ == "__main__":
    print("Testing Firebase notifications...\n")
    test_send_to_token()
    print("\n---\n")
    test_send_to_topic()
