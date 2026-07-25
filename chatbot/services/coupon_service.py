from datetime import date


class CouponService:
    """
    AI Coupon Service
    """

    COUPON_KEYWORDS = [
        "coupon",
        "coupons",
        "promo",
        "promo code",
        "discount code",
        "voucher",
        "offer code",
        "coupon code",
        "offers",
        "discount",
        "best offer",
        "best coupon",
        "apply coupon",
        "today's offer",
    ]

    COUPONS = [
        {
            "code": "WELCOME20",
            "title": "Welcome Offer",
            "discount": "20% OFF",
            "min_order": "$100",
            "expiry": "31 Dec 2026",
            "description": "Valid for first-time customers.",
        },
        {
            "code": "SAVE10",
            "title": "Flat Discount",
            "discount": "10% OFF",
            "min_order": "$50",
            "expiry": "31 Dec 2026",
            "description": "Applicable on all categories.",
        },
        {
            "code": "TECH15",
            "title": "Electronics Deal",
            "discount": "15% OFF",
            "min_order": "$200",
            "expiry": "31 Dec 2026",
            "description": "Valid on electronics products.",
        },
    ]

    @classmethod
    def detect_coupon_intent(cls, message):

        message = message.lower().strip()

        return any(
            keyword in message
            for keyword in cls.COUPON_KEYWORDS
        )

    @classmethod
    def get_coupons(cls):

        return {
            "type": "coupon",
            "reply": "Here are the available coupons.",
            "data": cls.COUPONS,
        }