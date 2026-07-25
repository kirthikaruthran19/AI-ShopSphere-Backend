from rest_framework import serializers

from .models import Review


class ReviewSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source="user.username",
        read_only=True,
    )

    class Meta:

        model = Review

        fields = [

            "id",

            "user",

            "username",

            "product",

            "rating",

            "title",

            "comment",

            "verified_purchase",

            "created_at",

            "updated_at",

        ]

        read_only_fields = (

            "user",

            "verified_purchase",

            "created_at",

            "updated_at",

        )