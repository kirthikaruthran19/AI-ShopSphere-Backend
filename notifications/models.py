from django.db import models
from django.contrib.auth.models import User


class Notification(models.Model):
    """
    User Notification
    """

    TYPE_CHOICES = [
        ("order", "Order"),
        ("payment", "Payment"),
        ("wishlist", "Wishlist"),
        ("review", "Review"),
        ("account", "Account"),
        ("product", "Product"),
        ("system", "System"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notifications",
    )

    title = models.CharField(
        max_length=255,
    )

    message = models.TextField()

    notification_type = models.CharField(
        max_length=30,
        choices=TYPE_CHOICES,
    )

    is_read = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:

        ordering = ["-created_at"]

        verbose_name = "Notification"

        verbose_name_plural = "Notifications"

    def __str__(self):

        return f"{self.user.username} - {self.title}"