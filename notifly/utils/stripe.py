import stripe
from notifly.utils.config import settings
from notifly.utils.exceptions import StripeError

if not settings.STRIPE_SECRET_KEY:
    raise StripeError("Stripe secret key not configured in .env")

stripe.api_key = settings.STRIPE_SECRET_KEY


def create_payment_intent(amount: int, currency: str = "usd"):

    try:
        return stripe.PaymentIntent.create(
            amount=amount,
            currency=currency,
            payment_method_types=["card"],
        )
    except Exception as e:
        raise StripeError(f"Failed to create PaymentIntent: {e}")


def verify_webhook(payload: bytes, sig_header: str):

    if not settings.STRIPE_WEBHOOK_SECRET:
        raise StripeError("Stripe webhook secret not configured in .env")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
        )
        return event
    except Exception as e:
        raise StripeError(f"Webhook verification failed: {e}")
