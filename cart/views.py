from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Cart, CartItem
from .serializers import (
    CartSerializer,
    AddToCartSerializer,
    UpdateCartSerializer,
)

from products.models import Product


class CartView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        cart, _ = Cart.objects.get_or_create(
            user=request.user
        )

        serializer = CartSerializer(cart)

        return Response(serializer.data)


class AddToCartView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = AddToCartSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        product = get_object_or_404(
            Product,
            id=serializer.validated_data["product_id"],
            is_active=True,
        )

        cart, _ = Cart.objects.get_or_create(
            user=request.user
        )

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={
                "quantity": serializer.validated_data["quantity"]
            },
        )

        if not created:
            item.quantity += serializer.validated_data["quantity"]
            item.save()

        return Response(
            CartSerializer(cart).data,
            status=status.HTTP_200_OK,
        )


class UpdateCartItemView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        serializer = UpdateCartSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        item = get_object_or_404(
            CartItem,
            id=pk,
            cart__user=request.user,
        )

        item.quantity = serializer.validated_data["quantity"]
        item.save()

        return Response(CartSerializer(item.cart).data)


class RemoveCartItemView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):

        item = get_object_or_404(
            CartItem,
            id=pk,
            cart__user=request.user,
        )

        cart = item.cart

        item.delete()

        return Response(CartSerializer(cart).data)


class ClearCartView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request):

        cart, _ = Cart.objects.get_or_create(
            user=request.user
        )

        cart.items.all().delete()

        return Response(
            {
                "message": "Cart cleared successfully."
            }
        )