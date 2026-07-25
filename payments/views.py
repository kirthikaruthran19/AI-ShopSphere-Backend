import razorpay

from django.conf import settings

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from cart.models import Cart
from orders.models import Order
from notifications.services import create_notification

from .models import Payment


client = razorpay.Client(
    auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET,
    )
)


class CreateRazorpayOrderView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        order_id = request.data.get("order_id")

        if not order_id:

            return Response(
                {
                    "success": False,
                    "message": "Order ID is required.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:

            order = Order.objects.get(
                id=order_id,
                user=request.user,
            )

        except Order.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Order not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        if order.payment_method == "cod":

            return Response(
                {
                    "success": False,
                    "message": (
                        "Cash on Delivery orders do not require Razorpay."
                    ),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        payment = Payment.objects.filter(
            order=order
        ).first()

        if payment:

            return Response(
                {
                    "success": True,
                    "key": settings.RAZORPAY_KEY_ID,
                    "payment_id": payment.id,
                    "order_id": payment.razorpay_order_id,
                    "amount": int(float(payment.amount) * 100),
                    "currency": payment.currency,
                    "order_number": order.order_number,
                }
            )

        amount = int(float(order.total) * 100)

        razorpay_order = client.order.create(
            {
                "amount": amount,
                "currency": "INR",
                "payment_capture": 1,
            }
        )

        payment = Payment.objects.create(
            order=order,
            razorpay_order_id=razorpay_order["id"],
            amount=order.total,
            currency="INR",
            status="Pending",
        )

        return Response(
            {
                "success": True,
                "key": settings.RAZORPAY_KEY_ID,
                "payment_id": payment.id,
                "order_id": razorpay_order["id"],
                "amount": amount,
                "currency": "INR",
                "order_number": order.order_number,
            },
            status=status.HTTP_201_CREATED,
        )


class VerifyPaymentView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        razorpay_order_id = request.data.get(
            "razorpay_order_id"
        )

        razorpay_payment_id = request.data.get(
            "razorpay_payment_id"
        )

        razorpay_signature = request.data.get(
            "razorpay_signature"
        )

        if (
            not razorpay_order_id
            or not razorpay_payment_id
            or not razorpay_signature
        ):

            return Response(
                {
                    "success": False,
                    "message": "Missing payment details.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:

            payment = Payment.objects.get(
                razorpay_order_id=razorpay_order_id
            )

        except Payment.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Payment not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        try:

            client.utility.verify_payment_signature(
                {
                    "razorpay_order_id": razorpay_order_id,
                    "razorpay_payment_id": razorpay_payment_id,
                    "razorpay_signature": razorpay_signature,
                }
            )

        except Exception as e:

            payment.status = "Failed"
            payment.save()

            payment.order.payment_status = "Failed"
            payment.order.save()

            create_notification(
                user=payment.order.user,
                title="Payment Failed",
                message=(
                    f"Your payment for Order "
                    f"#{payment.order.order_number} "
                    "could not be completed. "
                    "Please try again."
                ),
                notification_type="payment",
            )

            return Response(
                {
                    "success": False,
                    "message": "Payment verification failed.",
                    "error": str(e),
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        payment.razorpay_payment_id = razorpay_payment_id
        payment.razorpay_signature = razorpay_signature
        payment.status = "Paid"
        payment.save()

        order = payment.order

        order.payment_status = "Paid"
        order.status = "Processing"
        order.save()

        create_notification(
            user=order.user,
            title="Payment Successful",
            message=(
                f"Your payment for Order "
                f"#{order.order_number} "
                "was completed successfully."
            ),
            notification_type="payment",
        )

        try:

            cart = Cart.objects.get(
                user=request.user
            )

            cart.items.all().delete()

        except Cart.DoesNotExist:

            pass

        return Response(
            {
                "success": True,
                "message": "Payment verified successfully.",
                "order_number": order.order_number,
            },
            status=status.HTTP_200_OK,
        )