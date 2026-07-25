class FAQService:
    """
    AI FAQ Service
    """

    FAQS = {

        "return": (
            [
                "return",
                "refund",
                "return policy",
                "refund policy",
            ],
            "Products can be returned within 7 days if they are unused and in their original packaging."
        ),

        "shipping": (
            [
                "shipping",
                "delivery",
                "shipping time",
                "delivery time",
                "when will my order arrive",
            ],
            "Standard delivery usually takes 3–7 business days depending on your location."
        ),

        "payment": (
            [
                "payment",
                "payment methods",
                "pay",
                "upi",
                "credit card",
                "debit card",
                "cash on delivery",
                "cod",
            ],
            "We accept UPI, Credit Cards, Debit Cards, Net Banking, Wallets, and Cash on Delivery where available."
        ),

        "cancel": (
            [
                "cancel",
                "cancel order",
                "order cancellation",
            ],
            "You can cancel your order before it has been shipped from the Orders section."
        ),

        "support": (
            [
                "support",
                "customer support",
                "contact",
                "help desk",
            ],
            "You can contact our support team through the Contact Us page or by emailing support@aishopsphere.com."
        ),

    }

    @classmethod
    def detect_faq_intent(cls, message):

        message = message.lower().strip()

        for _, (keywords, reply) in cls.FAQS.items():

            if any(keyword in message for keyword in keywords):

                return {
                    "type": "text",
                    "reply": reply,
                }

        return None