from django.db.models import Q

from wishlist.models import Wishlist
from wishlist.serializers import WishlistSerializer

from products.models import Product


class WishlistService:
    """
    AI Wishlist Service
    """

    ADD_KEYWORDS = [
        "add to wishlist",
        "wishlist",
        "save",
        "favorite",
        "favourite",
    ]

    REMOVE_KEYWORDS = [
        "remove from wishlist",
        "remove wishlist",
    ]

    SHOW_KEYWORDS = [
        "show wishlist",
        "view wishlist",
        "my wishlist",
    ]

    CLEAR_KEYWORDS = [
        "clear wishlist",
        "empty wishlist",
    ]

    @classmethod
    def detect_wishlist_intent(cls, message, user):

        message = message.lower().strip()

        if any(keyword in message for keyword in cls.CLEAR_KEYWORDS):
            return cls.clear_wishlist(user)

        if any(keyword in message for keyword in cls.SHOW_KEYWORDS):
            return cls.show_wishlist(user)

        if any(keyword in message for keyword in cls.REMOVE_KEYWORDS):
            return cls.remove_product(message, user)

        if any(keyword in message for keyword in cls.ADD_KEYWORDS):
            return cls.add_product(message, user)

        return None

    @classmethod
    def show_wishlist(cls, user):

        wishlist = Wishlist.objects.filter(
            user=user
        ).select_related("product")

        serializer = WishlistSerializer(
            wishlist,
            many=True,
        )

        return {
            "type": "wishlist",
            "reply": "Here is your wishlist.",
            "data": serializer.data,
        }

    @classmethod
    def clear_wishlist(cls, user):

        Wishlist.objects.filter(
            user=user
        ).delete()

        return {
            "type": "text",
            "reply": "Your wishlist has been cleared.",
        }

    @classmethod
    def add_product(cls, message, user):

        products = Product.objects.filter(
            is_active=True
        )

        for product in products:

            if product.name.lower() in message:

                Wishlist.objects.get_or_create(
                    user=user,
                    product=product,
                )

                wishlist = Wishlist.objects.filter(
                    user=user
                ).select_related("product")

                serializer = WishlistSerializer(
                    wishlist,
                    many=True,
                )

                return {
                    "type": "wishlist",
                    "reply": f"{product.name} added to your wishlist.",
                    "data": serializer.data,
                }

        return {
            "type": "text",
            "reply": "I couldn't find that product.",
        }

    @classmethod
    def remove_product(cls, message, user):

        wishlist = Wishlist.objects.filter(
            user=user
        ).select_related("product")

        for item in wishlist:

            if item.product.name.lower() in message:

                item.delete()

                updated = Wishlist.objects.filter(
                    user=user
                ).select_related("product")

                serializer = WishlistSerializer(
                    updated,
                    many=True,
                )

                return {
                    "type": "wishlist",
                    "reply": f"{item.product.name} removed from your wishlist.",
                    "data": serializer.data,
                }

        return {
            "type": "text",
            "reply": "That product is not in your wishlist.",
        }