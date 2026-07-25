from django.db.models import Q

from products.models import Product

from chatbot.product_serializer import ChatbotProductSerializer
from chatbot.services.ai_query_parser import AIQueryParser
from chatbot.services.groq_service import GroqService
from chatbot.services.product_ranker import ProductRanker
from chatbot.services.chat_memory import ChatMemory
from chatbot.services.followup_service import FollowUpService




class RecommendationService:
    """
    AI Product Recommendation Service
    """

    RECOMMEND_KEYWORDS = [
        "recommend",
        "suggest",
        "best",
        "top",
        "good",
        "need",
        "looking",
        "looking for",
        "buy",
        "purchase",
        "show",
        "find",
        "want",
    ]

    @classmethod
    def detect_recommendation_intent(cls, message):
        """
        Detect recommendation intent.
        """

        message = message.lower()

        return any(
            keyword in message
            for keyword in cls.RECOMMEND_KEYWORDS
        )


    @classmethod
    def recommend_products(cls, message, user=None):
        """
        Generate AI product recommendations.
        """

        # ----------------------------------------
        # Extract Filters
        # ----------------------------------------

        try:

            filters = GroqService.extract_filters(message)

            if (
                not filters
                or (
                    filters.get("category") is None
                    and filters.get("brand") is None
                    and filters.get("budget") is None
                    and filters.get("purpose") is None
                    and not filters.get("keywords")
                )
            ):
                filters = AIQueryParser.parse(message)

        except Exception:

            filters = AIQueryParser.parse(message)

        print("FILTERS:", filters)


        # ----------------------------------------
        # Merge Previous Context
        # ----------------------------------------

        if user and user.is_authenticated:

            previous_filters = ChatMemory.get(user.id)

            filters = ChatMemory.merge(
                previous_filters,
                filters,
            )

            ChatMemory.save(
                user.id,
                filters,
            )

        followup = FollowUpService.get_followup(filters)

        if followup["required"]:

         return {
        "type": "followup",
        "reply": followup["reply"],
        "field": followup["field"],
    }

        # ----------------------------------------
        # Base Query
        # ----------------------------------------

        queryset = Product.objects.filter(
            is_active=True
        )

        search_query = Q()

        # Category

        if filters.get("category"):

            search_query &= Q(
                category__name__iexact=filters["category"]
            )

        # Brand

        if filters.get("brand"):

            search_query &= Q(
                brand__iexact=filters["brand"]
            )

        # Keywords

        keyword_query = Q()

        for keyword in filters.get("keywords", []):

            keyword_query |= (

                Q(name__icontains=keyword)

                | Q(short_description__icontains=keyword)

                | Q(description__icontains=keyword)

                | Q(brand__icontains=keyword)

                | Q(category__name__icontains=keyword)

            )

        if keyword_query:

            search_query &= keyword_query

        # Purpose

        if filters.get("purpose"):

            purpose = filters["purpose"]

            search_query &= (

                Q(name__icontains=purpose)

                | Q(short_description__icontains=purpose)

                | Q(description__icontains=purpose)

            )

        if search_query:

            queryset = queryset.filter(search_query)

        # Budget

        if filters.get("budget"):

            queryset = queryset.filter(
                price__lte=filters["budget"]
            )

        queryset = queryset.distinct()

        products = list(queryset)


        # ----------------------------------------
        # Fallback Category Search
        # ----------------------------------------

        if not products and filters.get("category"):

            products = list(

                Product.objects.filter(
                    is_active=True,
                    category__name__iexact=filters["category"],
                )

            )

        # ----------------------------------------
        # Rank Products
        # ----------------------------------------

        products.sort(

            key=lambda product: ProductRanker.score(
                product,
                filters,
            ),

            reverse=True,

        )

        products = products[:6]

        if not products:

            return {

                "type": "recommendation",

                "reply": "Sorry, I couldn't find any matching products.",

                "filters": filters,

                "count": 0,

                "data": [],

            }

        serializer = ChatbotProductSerializer(
            products,
            many=True,
        )

        # ----------------------------------------
        # AI Recommendation Reply
        # ----------------------------------------

        try:

            reply = GroqService.generate_recommendation_reply(
                message,
                products,
            )

        except Exception as e:

            print(e)

            reply_parts = []

            if filters.get("brand"):
                reply_parts.append(filters["brand"])

            if filters.get("purpose"):
                reply_parts.append(filters["purpose"])

            if filters.get("category"):
                reply_parts.append(filters["category"])

            if filters.get("budget"):

                reply = (
                    f"I found {len(products)} product"
                    f"{'' if len(products) == 1 else 's'} "
                    f"within your budget of ₹{filters['budget']:,}."
                )

            elif reply_parts:

                reply = (
                    "Based on your request, here are the best "
                    + " ".join(reply_parts)
                    + " products I recommend."
                )

            else:

                reply = (
                    "Here are some products you may like."
                )

            top_product = products[0]

            reply += (
                f"\n\n⭐ My top recommendation is "
                f"{top_product.name} from {top_product.brand}."
            )

        # ----------------------------------------
        # Response
        # ----------------------------------------

        return {

            "type": "recommendation",

            "reply": reply,

            "filters": filters,

            "count": len(products),

            "data": serializer.data,

        }


    