from django.contrib import admin

from .models import (
    Order,
    OrderItem,
    ShippingAddress,
    OrderTracking,
)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = (
        "product",
        "quantity",
        "price",
        "subtotal",
    )


class OrderTrackingInline(admin.TabularInline):
    model = OrderTracking
    extra = 0

    fields = (
        "status",
        "description",
        "updated_at",
    )

    readonly_fields = (
        "updated_at",
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "order_number",
        "user",
        "total",
        "status",
        "payment_status",
        "payment_method",
        "created_at",
    )

    list_filter = (
        "status",
        "payment_status",
        "payment_method",
        "created_at",
    )

    search_fields = (
        "order_number",
        "user__username",
        "user__email",
    )

    readonly_fields = (
        "order_number",
        "subtotal",
        "shipping",
        "tax",
        "discount",
        "total",
        "payment_method",
        "payment_status",
        "created_at",
        "updated_at",
    )

    inlines = [
        OrderItemInline,
        OrderTrackingInline,
    ]


@admin.register(ShippingAddress)
class ShippingAddressAdmin(admin.ModelAdmin):

    list_display = (
        "first_name",
        "last_name",
        "city",
        "state",
        "country",
    )

    search_fields = (
        "first_name",
        "last_name",
        "email",
        "phone",
    )


@admin.register(OrderTracking)
class OrderTrackingAdmin(admin.ModelAdmin):

    list_display = (
        "order",
        "status",
        "description",
        "updated_at",
    )

    list_filter = (
        "status",
        "updated_at",
    )

    search_fields = (
        "order__order_number",
    )

    ordering = (
        "-updated_at",
    )