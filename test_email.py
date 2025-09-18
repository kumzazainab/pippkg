from notifly.utils.email import send_email


def test_email():
    try:
        send_email(
            to=["unew72853@gmail.com"],
            subject="Test Email from Notifly",
            text="This is a test email sent using the Notifly package."
        )
        print("Email sent successfully!")
    except Exception as e:
        print("Email failed:", e)


if __name__ == "__main__":
    test_email()
