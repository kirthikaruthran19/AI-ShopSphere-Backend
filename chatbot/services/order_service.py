from orders.models import Order
from orders.serializers import OrderSerializer


class OrderService:
    """
    AI Order Service
    """

    SHOW_KEYWORDS = [
        "show my orders",
        "show orders",
        "my orders",
        "orders",
        "order history",
        "recent orders",
        "purchase history",
        "previous orders",
    ]

    @classmethod
    def detect_order_intent(cls, message, user):

        message = message.lower().strip()

        if any(
            keyword in message
            for keyword in cls.SHOW_KEYWORDS
        ):
            return cls.show_orders(user)

        return None

    @classmethod
    def show_orders(cls, user):

        if not user or not user.is_authenticated():

            return {
                "type": "text",
                "reply": "Please login to view your orders.",
            }

        orders = (
            Order.objects
            .filter(user=user)
            .prefetch_related(
                "items",
                "shipping_address",
                "tracking_history",
            )
            .order_by("-created_at")
        )

        serializer = OrderSerializer(
            orders,
            many=True,
        )

        return {

            "type": "orders",

            "reply": "Here are your recent orders.",

            "data": serializer.data,

        }