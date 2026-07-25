from django.shortcuts import get_object_or_404

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from common.api_response import success_response

from products.models import Product

from .models import Wishlist
from .serializers import (
    WishlistSerializer,
    AddWishlistSerializer,
)


class WishlistView(APIView):
    """
    Get User Wishlist
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):

        wishlist = Wishlist.objects.filter(
            user=request.user
        ).select_related("product")

        serializer = WishlistSerializer(
            wishlist,
            many=True,
        )

        return success_response(
            data=serializer.data,
            message="Wishlist fetched successfully."
        )


class AddWishlistView(APIView):
    """
    Add Product to Wishlist
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = AddWishlistSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        product = get_object_or_404(
            Product,
            id=serializer.validated_data["product_id"]
        )

        wishlist, created = Wishlist.objects.get_or_create(
            user=request.user,
            product=product,
        )

        if not created:
            return Response(
                {
                    "success": False,
                    "message": "Product already exists in wishlist."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return success_response(
            message="Product added to wishlist."
        )


class RemoveWishlistView(APIView):
    """
    Remove Product from Wishlist
    """
    permission_classes = [IsAuthenticated]

    def delete(self, request, product_id):

        wishlist = Wishlist.objects.filter(
            user=request.user,
            product_id=product_id,
        ).first()

        if not wishlist:
            return Response(
                {
                    "success": False,
                    "message": "Product not found in wishlist."
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        wishlist.delete()

        return success_response(
            message="Product removed from wishlist."
        )


class WishlistCountView(APIView):
    """
    Wishlist Count
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):

        count = Wishlist.objects.filter(
            user=request.user
        ).count()

        return success_response(
            data={
                "count": count
            },
            message="Wishlist count fetched successfully."
        )


class WishlistCheckView(APIView):
    """
    Check if Product Exists in Wishlist
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, product_id):

        exists = Wishlist.objects.filter(
            user=request.user,
            product_id=product_id,
        ).exists()

        return success_response(
            data={
                "is_wishlisted": exists
            },
            message="Wishlist status fetched successfully."
        )


class ClearWishlistView(APIView):
    """
    Clear User Wishlist
    """
    permission_classes = [IsAuthenticated]

    def delete(self, request):

        Wishlist.objects.filter(
            user=request.user
        ).delete()

        return success_response(
            message="Wishlist cleared successfully."
        )