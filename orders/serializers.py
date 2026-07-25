from rest_framework import serializers

from .models import (
    Order,
    OrderItem,
    ShippingAddress,
    OrderTracking,
)


class OrderItemSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(
        source="product.name",
        read_only=True,
    )

    product_image = serializers.ImageField(
        source="product.thumbnail",
        read_only=True,
    )

    class Meta:
        model = OrderItem

        fields = [
            "id",
            "product",
            "product_name",
            "product_image",
            "quantity",
            "price",
            "subtotal",
        ]


class ShippingAddressSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShippingAddress

        fields = [
            "first_name",
            "last_name",
            "email",
            "phone",
            "address",
            "city",
            "state",
            "postal_code",
            "country",
        ]


class OrderTrackingSerializer(serializers.ModelSerializer):

    order_number = serializers.CharField(
        source="order.order_number",
        read_only=True,
    )

    class Meta:
        model = OrderTracking

        fields = [
            "id",
            "order_number",
            "status",
            "description",
            "updated_at",
        ]


class OrderSerializer(serializers.ModelSerializer):

    items = OrderItemSerializer(
        many=True,
        read_only=True,
    )

    shipping_address = ShippingAddressSerializer(
        read_only=True,
    )

    total_items = serializers.SerializerMethodField()

    class Meta:
        model = Order

        fields = [
            "id",
            "order_number",
            "user",
            "subtotal",
            "shipping",
            "tax",
            "discount",
            "total",
            "status",
            "payment_status",
            "payment_method",
            "created_at",
            "updated_at",
            "total_items",
            "items",
            "shipping_address",
        ]

        read_only_fields = fields

    def get_total_items(self, obj):
        return sum(
            item.quantity
            for item in obj.items.all()
        )


class OrderTrackingDetailSerializer(serializers.ModelSerializer):

    items = OrderItemSerializer(
        many=True,
        read_only=True,
    )

    shipping_address = ShippingAddressSerializer(
        read_only=True,
    )

    tracking_history = OrderTrackingSerializer(
        many=True,
        read_only=True,
    )

    total_items = serializers.SerializerMethodField()

    class Meta:
        model = Order

        fields = [
            "id",
            "order_number",
            "status",
            "payment_status",
            "payment_method",
            "subtotal",
            "shipping",
            "tax",
            "discount",
            "total",
            "created_at",
            "updated_at",
            "total_items",
            "items",
            "shipping_address",
            "tracking_history",
        ]

    def get_total_items(self, obj):
        return sum(
            item.quantity
            for item in obj.items.all()
        )