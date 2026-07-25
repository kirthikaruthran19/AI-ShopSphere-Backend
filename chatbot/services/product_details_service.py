from django.db.models import Q

from products.models import Product
from chatbot.product_serializer import ChatbotProductSerializer
from chatbot.services.groq_service import GroqService


class ProductDetailsService:
    """
    AI Product Details Service
    """

    DETAIL_KEYWORDS = [
        "about",
        "details",
        "detail",
        "specification",
        "specifications",
        "features",
        "feature",
        "describe",
        "tell me about",
        "information",
    ]

    @classmethod
    def detect_detail_intent(cls, message):

        message = message.lower()

        return any(
            keyword in message
            for keyword in cls.DETAIL_KEYWORDS
        )

    @classmethod
    def find_product(cls, message):

        words = message.split()

        for word in words:

            product = Product.objects.filter(
                Q(name__icontains=word)
                | Q(brand__icontains=word),
                is_active=True,
            ).first()

            if product:
                return product

        return None

    @classmethod
    def get_product_details(cls, message):

        product = cls.find_product(message)

        if not product:

            return {
                "type": "text",
                "reply": "I couldn't find the product you're looking for.",
            }

        serializer = ChatbotProductSerializer(product)

        try:

            reply = GroqService.generate_product_details(product)

        except Exception:

            reply = (
                f"{product.name} is a premium product from "
                f"{product.brand}. Please see the product card below "
                "for complete specifications."
            )

        return {
            "type": "product_details",
            "reply": reply,
            "data": serializer.data,
        }