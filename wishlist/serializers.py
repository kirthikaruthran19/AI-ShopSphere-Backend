from rest_framework import serializers

from .models import Wishlist
from products.models import Product
from products.serializers import ProductListSerializer


class WishlistSerializer(serializers.ModelSerializer):
    """
    Serializer for displaying wishlist items.
    """

    product = ProductListSerializer(read_only=True)

    class Meta:
        model = Wishlist
        fields = [
            "id",
            "product",
            "created_at",
        ]


class AddWishlistSerializer(serializers.Serializer):
    """
    Serializer for adding a product to the wishlist.
    """

    product_id = serializers.IntegerField()

    def validate_product_id(self, value):
        """
        Validate that the product exists.
        """
        if not Product.objects.filter(id=value).exists():
            raise serializers.ValidationError(
                "Product does not exist."
            )

        return value