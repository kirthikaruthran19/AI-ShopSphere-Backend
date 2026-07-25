from django.db import models
from django.contrib.auth.models import User

from products.models import Product


class Wishlist(models.Model):
    """
    Wishlist Model
    """

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="wishlist_items",
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="wishlisted_by",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        db_table = "wishlist"

        verbose_name = "Wishlist"

        verbose_name_plural = "Wishlists"

        ordering = ["-created_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["user", "product"],
                name="unique_user_wishlist_product",
            )
        ]

    def __str__(self):

        return f"{self.user.username} - {self.product.name}"