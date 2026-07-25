from orders.models import Order
from wishlist.models import Wishlist


class NotificationService:
    """
    AI Notification Service
    """

    NOTIFICATION_KEYWORDS = [
        "notification",
        "notifications",
        "show notifications",
        "my notifications",
        "alerts",
        "show alerts",
        "latest alerts",
        "offers",
        "latest offers",
        "deals",
        "latest deals",
        "discount",
        "price drop",
        "updates",
    ]

    @classmethod
    def detect_notification_intent(cls, message):

        message = message.lower().strip()

        return any(
            keyword in message
            for keyword in cls.NOTIFICATION_KEYWORDS
        )

    @classmethod
    def get_notifications(cls, user):

        if not user or not user.is_authenticated:

            return {
                "type": "text",
                "reply": "Please login to view your notifications.",
            }

        notifications = []

        latest_order = (
            Order.objects
            .filter(user=user)
            .order_by("-created_at")
            .first()
        )

        if latest_order:

            notifications.append({

                "type": "info",

                "title": "Order Update",

                "message":
                    f"Your order {latest_order.order_number} is currently "
                    f"{latest_order.status}.",

                "time": latest_order.updated_at.strftime(
                    "%d %b %Y %I:%M %p"
                ),

            })

        wishlist_count = Wishlist.objects.filter(
            user=user
        ).count()

        if wishlist_count:

            notifications.append({

                "type": "success",

                "title": "Wishlist",

                "message":
                    f"You have {wishlist_count} item(s) in your wishlist.",

                "time": "Now",

            })

        notifications.append({

            "type": "warning",

            "title": "Today's Deal",

            "message":
                "Check today's exclusive offers and discounts.",

            "time": "Today",

        })

        return {

            "type": "notification",

            "reply": "Here are your latest notifications.",

            "data": notifications,

        }