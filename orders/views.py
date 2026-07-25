from decimal import Decimal
import uuid

from django.db import transaction

from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from cart.models import Cart

from .models import (
    Order,
    OrderItem,
    ShippingAddress,
    OrderTracking,
)

from .serializers import (
    OrderSerializer,
    OrderTrackingSerializer,
    OrderTrackingDetailSerializer,
)


class OrderViewSet(viewsets.ModelViewSet):

    queryset = Order.objects.all()

    serializer_class = OrderSerializer

    permission_classes = [
        permissions.IsAuthenticated,
    ]
    def get_queryset(self):

        return (
            Order.objects.filter(
                user=self.request.user
            )
            .prefetch_related(
                "items",
                "shipping_address",
                "tracking_history",
            )
            .order_by("-created_at")
        )

    @transaction.atomic
    @action(
        detail=False,
        methods=["post"],
        url_path="create-order",
    )
    def create_order(self, request):

        cart = (
            Cart.objects.filter(
                user=request.user
            )
            .prefetch_related(
                "items__product"
            )
            .first()
        )

        if not cart or not cart.items.exists():

            return Response(
                {
                    "message": "Cart is empty."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        subtotal = Decimal(cart.subtotal)

        shipping = (
            Decimal("0")
            if subtotal >= 500
            else Decimal("25")
        )

        tax = subtotal * Decimal("0.05")

        discount = Decimal("0")

        total = subtotal + shipping + tax - discount

        payment_method = request.data.get(
            "payment_method",
            "razorpay",
        )

        payment_status = "Pending"

        order = Order.objects.create(

            user=request.user,

            order_number=f"ORD-{uuid.uuid4().hex[:8].upper()}",

            subtotal=subtotal,

            shipping=shipping,

            tax=tax,

            discount=discount,

            total=total,

            payment_method=payment_method,

            payment_status=payment_status,

            status="Placed",
        )

        for item in cart.items.all():

            OrderItem.objects.create(

                order=order,

                product=item.product,

                quantity=item.quantity,

                price=item.product.final_price,

                subtotal=item.subtotal,

            )

        ShippingAddress.objects.create(

            order=order,

            first_name=request.data.get("first_name"),

            last_name=request.data.get("last_name"),

            email=request.data.get("email"),

            phone=request.data.get("phone"),

            address=request.data.get("address"),

            city=request.data.get("city"),

            state=request.data.get("state"),

            postal_code=request.data.get("postal_code"),

            country=request.data.get(
                "country",
                "India",
            ),

        )

        serializer = OrderSerializer(order)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )

    @action(
        detail=False,
        methods=["get"],
        url_path="my-orders",
    )
    def my_orders(self, request):

        serializer = OrderSerializer(
            self.get_queryset(),
            many=True,
        )

        return Response(serializer.data)

    @action(
        detail=True,
        methods=["get"],
        url_path="tracking",
    )
    def tracking(self, request, pk=None):
        """
        Get complete tracking history for an order.
        """

        order = self.get_object()

        serializer = OrderTrackingDetailSerializer(order)

        return Response(serializer.data)

    @action(
        detail=True,
        methods=["patch"],
        url_path="update-status",
    )
    def update_status(self, request, pk=None):
        """
        Update order status and create tracking history.
        """

        order = self.get_object()

        new_status = request.data.get("status")

        valid_statuses = dict(Order.STATUS_CHOICES)

        if new_status not in valid_statuses:

            return Response(
                {
                    "message": "Invalid order status."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if order.status == new_status:

            return Response(
                {
                    "message": f"Order is already '{new_status}'."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        descriptions = {
            "Placed": "Your order has been placed successfully.",
            "Confirmed": "Your order has been confirmed.",
            "Packed": "Your order has been packed and is ready for shipment.",
            "Shipped": "Your order has been shipped.",
            "Out for Delivery": "Your order is out for delivery.",
            "Delivered": "Your order has been delivered successfully.",
            "Cancelled": "Your order has been cancelled.",
            "Returned": "Your order has been returned.",
            "Refunded": "Your refund has been processed.",
        }

        order.status = new_status
        order.save(update_fields=["status"])

        OrderTracking.objects.create(
            order=order,
            status=new_status,
            description=descriptions.get(
                new_status,
                f"Order status updated to {new_status}.",
            ),
        )

        serializer = OrderTrackingDetailSerializer(order)

        return Response(
            {
                "message": "Order status updated successfully.",
                "order": serializer.data,
            },
            status=status.HTTP_200_OK,
        )