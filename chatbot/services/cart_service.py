from django.db.models import Q

from cart.models import Cart, CartItem
from cart.serializers import CartSerializer
from products.models import Product


class CartService:
    """
    AI Cart Service
    """

    ADD_KEYWORDS = [
        "add",
        "buy",
        "purchase",
        "put",
    ]

    REMOVE_KEYWORDS = [
        "remove",
        "delete",
    ]

    SHOW_KEYWORDS = [
        "show cart",
        "view cart",
        "my cart",
        "cart",
    ]

    CLEAR_KEYWORDS = [
        "clear cart",
        "empty cart",
    ]

    @classmethod
    def detect_cart_intent(cls, message, user):

        message = message.lower().strip()

        if any(keyword in message for keyword in cls.CLEAR_KEYWORDS):
            return cls.clear_cart(user)

        if any(keyword in message for keyword in cls.SHOW_KEYWORDS):
            return cls.show_cart(user)

        if any(keyword in message for keyword in cls.ADD_KEYWORDS):
            return cls.add_product(message, user)

        if any(keyword in message for keyword in cls.REMOVE_KEYWORDS):
            return cls.remove_product(message, user)

        return None

    @classmethod
    def show_cart(cls, user):

        cart, _ = Cart.objects.get_or_create(user=user)

        serializer = CartSerializer(cart)

        return {
            "type": "cart",
            "reply": "Here is your shopping cart.",
            "data": serializer.data,
        }

    @classmethod
    def clear_cart(cls, user):

        cart, _ = Cart.objects.get_or_create(user=user)

        cart.items.all().delete()

        return {
            "type": "text",
            "reply": "Your cart has been cleared successfully.",
        }

    @classmethod
    def add_product(cls, message, user):

        products = Product.objects.filter(
            is_active=True
        )

        for product in products:

            if product.name.lower() in message:

                cart, _ = Cart.objects.get_or_create(
                    user=user
                )

                item, created = CartItem.objects.get_or_create(
                    cart=cart,
                    product=product,
                    defaults={
                        "quantity": 1
                    }
                )

                if not created:
                    item.quantity += 1
                    item.save()

                serializer = CartSerializer(cart)

                return {
                    "type": "cart",
                    "reply": f"{product.name} added to your cart.",
                    "data": serializer.data,
                }

        return {
            "type": "text",
            "reply": "I couldn't find that product.",
        }

    @classmethod
    def remove_product(cls, message, user):

        cart, _ = Cart.objects.get_or_create(user=user)

        for item in cart.items.select_related("product"):

            if item.product.name.lower() in message:

                item.delete()

                serializer = CartSerializer(cart)

                return {
                    "type": "cart",
                    "reply": f"{item.product.name} removed from your cart.",
                    "data": serializer.data,
                }

        return {
            "type": "text",
            "reply": "That product is not in your cart.",
        }