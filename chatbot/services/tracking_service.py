from orders.models import Order


class TrackingService:
    """
    Handles order tracking chatbot requests.
    """

    TRACKING_KEYWORDS = [
        "track",
        "tracking",
        "track order",
        "track my order",
        "where is my order",
        "where's my order",
        "order status",
        "status of my order",
        "shipment",
        "shipment status",
        "shipping",
        "shipping status",
        "delivery",
        "delivery status",
        "deliver my order",
    ]

    @classmethod
    def detect_tracking_intent(cls, message):

        message = message.lower().strip()

        return any(
            keyword in message
            for keyword in cls.TRACKING_KEYWORDS
        )

    @classmethod
    def get_tracking(cls, user):

        if not user or not user.is_authenticated:

            return {
                "type": "text",
                "reply": "Please login to track your orders.",
            }

        order = (
            Order.objects
            .filter(user=user)
            .prefetch_related("tracking_history")
            .order_by("-created_at")
            .first()
        )

        if not order:

            return {
                "type": "text",
                "reply": "You don't have any orders yet.",
            }

        tracking = []

        for item in order.tracking_history.all():

            tracking.append({
                "status": item.status,
                "description": item.description,
                "updated_at": item.updated_at,
            })

        return {

            "type": "tracking",

            "reply": "Here is the latest tracking information.",

            "data": {

                "order_number": order.order_number,

                "status": order.status,

                "payment_status": order.payment_status,

                "payment_method": order.payment_method,

                "tracking": tracking,

            },
        }