from rest_framework import serializers

from .models import (
    Category,
    Product,
    ProductImage,
)


class CategorySerializer(serializers.ModelSerializer):
    """
    Category Serializer
    """

    class Meta:
        model = Category
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "image",
            "is_active",
        ]
        read_only_fields = [
            "slug",
        ]


class ProductImageSerializer(serializers.ModelSerializer):
    """
    Product Image Serializer
    """

    class Meta:
        model = ProductImage
        fields = [
            "id",
            "image",
            "alt_text",
            "is_primary",
        ]


class ProductListSerializer(serializers.ModelSerializer):
    """
    Product List Serializer
    """

    category = serializers.StringRelatedField()

    final_price = serializers.ReadOnlyField()

    in_stock = serializers.ReadOnlyField()

    class Meta:
        model = Product

        fields = [
            "id",
            "name",
            "slug",
            "category",
            "brand",
            "price",
            "discount_price",
            "final_price",
            "stock",
            "in_stock",
            "thumbnail",
            "is_featured",
        ]


class ProductDetailSerializer(serializers.ModelSerializer):
    """
    Product Detail Serializer
    """

    category = CategorySerializer(read_only=True)

    images = ProductImageSerializer(
        many=True,
        read_only=True
    )

    final_price = serializers.ReadOnlyField()

    in_stock = serializers.ReadOnlyField()

    class Meta:
        model = Product

        fields = [
            "id",
            "name",
            "slug",
            "category",
            "brand",
            "sku",
            "short_description",
            "description",
            "price",
            "discount_price",
            "final_price",
            "stock",
            "in_stock",
            "thumbnail",
            "images",
            "is_featured",
            "is_active",
            "created_at",
            "updated_at",
        ]


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Product Create & Update Serializer
    """

    class Meta:
        model = Product

        fields = [
            "id",
            "category",
            "name",
            "slug",
            "brand",
            "sku",
            "short_description",
            "description",
            "price",
            "discount_price",
            "stock",
            "thumbnail",
            "is_featured",
            "is_active",
        ]

        read_only_fields = [
            "slug",
        ]