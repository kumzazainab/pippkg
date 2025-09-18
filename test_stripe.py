from notifly.utils.stripe import create_payment_intent

payment_intent = create_payment_intent(2000)
print("Created PaymentIntent:", payment_intent["id"])
