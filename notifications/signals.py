from django.db.models.signals import post_save
from django.dispatch import receiver

from orders.models import Order

from .services import create_notification


STATUS_NOTIFICATIONS = {
    "Pending": (
        "Order Pending",
        "Your order #{order_number} is pending confirmation.",
    ),
    "Processing": (
        "Order Confirmed",
        "Your order #{order_number} has been confirmed.",
    ),
    "Packed": (
        "Order Packed",
        "Your order #{order_number} has been packed.",
    ),
    "Shipped": (
        "Order Shipped",
        "Your order #{order_number} has been shipped.",
    ),
    "Out for Delivery": (
        "Out for Delivery",
        "Your order #{order_number} is out for delivery.",
    ),
    "Delivered": (
        "Order Delivered",
        "Your order #{order_number} has been delivered successfully.",
    ),
    "Cancelled": (
        "Order Cancelled",
        "Your order #{order_number} has been cancelled.",
    ),
}


@receiver(post_save, sender=Order)
def create_order_notification(sender, instance, created, **kwargs):
    """
    Automatically create notifications for
    order creation and order status updates.
    """

    if created:

        create_notification(
            user=instance.user,
            title="Order Placed",
            message=(
                f"Your order #{instance.order_number} "
                "has been placed successfully."
            ),
            notification_type="order",
        )

        return

    if instance.status not in STATUS_NOTIFICATIONS:
        return

    title, message = STATUS_NOTIFICATIONS[instance.status]

    create_notification(
        user=instance.user,
        title=title,
        message=message.format(
            order_number=instance.order_number
        ),
        notification_type="order",
    )