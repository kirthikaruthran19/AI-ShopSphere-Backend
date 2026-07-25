from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Order(models.Model):

    STATUS_CHOICES = [
        ("Placed", "Placed"),
        ("Confirmed", "Confirmed"),
        ("Packed", "Packed"),
        ("Shipped", "Shipped"),
        ("Out for Delivery", "Out for Delivery"),
        ("Delivered", "Delivered"),
        ("Cancelled", "Cancelled"),
        ("Returned", "Returned"),
        ("Refunded", "Refunded"),
    ]

    PAYMENT_STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Paid", "Paid"),
        ("Failed", "Failed"),
    ]

    PAYMENT_METHOD_CHOICES = [
        ("razorpay", "Razorpay"),
        ("cod", "Cash on Delivery"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="orders",
    )

    order_number = models.CharField(
        max_length=30,
        unique=True,
    )

    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    shipping = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    tax = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    discount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
    )

    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default="Placed",
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_STATUS_CHOICES,
        default="Pending",
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        default="razorpay",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.order_number


class ShippingAddress(models.Model):

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="shipping_address",
    )

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    postal_code = models.CharField(max_length=20)

    country = models.CharField(
        max_length=100,
        default="India",
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    )

    product = models.ForeignKey(
        "products.Product",
        on_delete=models.CASCADE,
    )

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2,
    )

    def __str__(self):
        return self.product.name


class OrderTracking(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="tracking_history",
    )

    status = models.CharField(
        max_length=30,
        choices=Order.STATUS_CHOICES,
    )

    description = models.CharField(
        max_length=255,
        blank=True,
    )

    updated_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        ordering = ["updated_at"]
        verbose_name = "Order Tracking"
        verbose_name_plural = "Order Tracking"

    def __str__(self):
        return f"{self.order.order_number} - {self.status}"


@receiver(post_save, sender=Order)
def update_tracking_history(sender, instance, created, **kwargs):
    """
    Automatically maintain tracking history whenever
    an order is created or its status changes.
    """

    descriptions = {
        "Placed": "Your order has been placed successfully.",
        "Confirmed": "Your order has been confirmed.",
        "Packed": "Your order has been packed.",
        "Shipped": "Your order has been shipped.",
        "Out for Delivery": "Your order is out for delivery.",
        "Delivered": "Your order has been delivered.",
        "Cancelled": "Your order has been cancelled.",
        "Returned": "Your return request has been processed.",
        "Refunded": "Your refund has been completed.",
    }

    latest = (
        OrderTracking.objects
        .filter(order=instance)
        .order_by("-updated_at")
        .first()
    )

    # Don't create duplicate tracking entries
    if latest and latest.status == instance.status:
        return

    OrderTracking.objects.create(
        order=instance,
        status=instance.status,
        description=descriptions.get(
            instance.status,
            "",
        ),
    )