class PaymentService:
    """
    Handles payment-related chatbot requests.
    """

    PAYMENT_KEYWORDS = [
        "payment",
        "pay",
        "upi",
        "credit card",
        "debit card",
        "card",
        "net banking",
        "wallet",
        "cash on delivery",
        "cod",
        "payment failed",
        "retry payment",
        "payment status",
    ]

    @classmethod
    def detect_payment_intent(cls, message):

        message = message.lower()

        return any(
            keyword in message
            for keyword in cls.PAYMENT_KEYWORDS
        )

    @classmethod
    def get_payment_response(cls, message):

        message = message.lower()

        if "upi" in message:
            return {
                "type": "payment",
                "reply": "Yes, UPI payments are supported. You can pay using Google Pay, PhonePe, Paytm, BHIM, and other UPI apps.",
            }

        if "credit" in message or "debit" in message or "card" in message:
            return {
                "type": "payment",
                "reply": "We accept Visa, Mastercard, RuPay, and American Express cards.",
            }

        if "cod" in message or "cash on delivery" in message:
            return {
                "type": "payment",
                "reply": "Cash on Delivery is available for eligible products and locations.",
            }

        if "wallet" in message:
            return {
                "type": "payment",
                "reply": "Supported wallets include Paytm Wallet, Amazon Pay, and PhonePe Wallet (where available).",
            }

        if "payment failed" in message:
            return {
                "type": "payment",
                "reply": "If your payment failed, please verify your bank balance, internet connection, or try another payment method.",
            }

        if "retry payment" in message:
            return {
                "type": "navigation",
                "reply": "Opening your pending payment.",
                "action": "/checkout",
            }

        return {
            "type": "payment",
            "reply": (
                "Available payment methods:\n\n"
                "• UPI\n"
                "• Credit Card\n"
                "• Debit Card\n"
                "• Net Banking\n"
                "• Wallets\n"
                "• Cash on Delivery (Eligible Orders)"
            ),
        }