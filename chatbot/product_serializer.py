from rest_framework import serializers

from products.models import Product


class ChatbotProductSerializer(serializers.ModelSerializer):
    final_price = serializers.ReadOnlyField()
    in_stock = serializers.ReadOnlyField()
    category = serializers.CharField(source="category.name")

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
            "thumbnail",
            "in_stock",
        ]