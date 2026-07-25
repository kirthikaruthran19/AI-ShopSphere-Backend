from django.db.models import Q

from products.models import Product

from chatbot.product_serializer import ChatbotProductSerializer
from chatbot.services.groq_service import GroqService


class ComparisonService:
    """
    AI Product Comparison Service
    """

    COMPARE_KEYWORDS = [
        "compare",
        "comparison",
        "vs",
        "versus",
        "difference",
        "better",
    ]

    @classmethod
    def detect_compare_intent(cls, message):
        """
        Detect comparison intent.
        """

        message = message.lower()

        return any(
            keyword in message
            for keyword in cls.COMPARE_KEYWORDS
        )

    @classmethod
    def find_products(cls, message):
        """
        Find two products mentioned in the user's message.
        """

        words = message.split()

        products = []

        for word in words:

            matches = Product.objects.filter(

                Q(name__icontains=word)
                | Q(brand__icontains=word),

                is_active=True,

            ).distinct()

            for product in matches:

                if product not in products:
                    products.append(product)

        return products[:2]

    @classmethod
    def compare_products(cls, message):
        """
        Compare two products using AI.
        """

        products = cls.find_products(message)

        if len(products) < 2:

            return {
                "type": "comparison",
                "reply": (
                    "Please mention two products to compare.\n\n"
                    "Examples:\n"
                    "• Compare iPhone 16 Pro and Samsung Galaxy S25 Ultra\n"
                    "• Sony WH-1000XM6 vs AirPods Pro 2\n"
                    "• Compare MacBook Pro and Dell XPS"
                ),
                "count": 0,
                "data": [],
            }

        product1 = products[0]
        product2 = products[1]

        serializer = ChatbotProductSerializer(
            [product1, product2],
            many=True,
        )

        try:

            reply = GroqService.generate_product_comparison(
                message,
                product1,
                product2,
            )

        except Exception as e:

            print("\n========== COMPARISON ERROR ==========")
            print(e)
            print("======================================\n")

            reply = (
                f"{product1.name} and {product2.name} are both excellent choices. "
                "Please compare the product details shown below."
            )

        return {
            "type": "comparison",
            "reply": reply,
            "count": 2,
            "data": serializer.data,
        }