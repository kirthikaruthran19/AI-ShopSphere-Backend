from products.models import Product
from reviews.models import Review
from reviews.serializers import ReviewSerializer


class ReviewService:
    """
    AI Review Service
    """

    REVIEW_KEYWORDS = [
        "review",
        "reviews",
        "rating",
        "ratings",
        "customer review",
        "customer reviews",
        "feedback",
        "what do customers think",
        "is it good",
    ]

    @classmethod
    def detect_review_intent(cls, message):

        message = message.lower().strip()

        return any(
            keyword in message
            for keyword in cls.REVIEW_KEYWORDS
        )

    @classmethod
    def get_reviews(cls, message):

        message = message.lower()

        products = Product.objects.all()

        product = None

        for item in products:

            if item.name.lower() in message:
                product = item
                break

        if not product:

            return {
                "type": "text",
                "reply": "Please mention the product name to view its reviews.",
            }

        reviews = (
    Review.objects
    .filter(
        product=product,
        is_active=True,
    )
    .select_related("user")
    .order_by("-created_at")
)
        if not reviews.exists():

            return {
                "type": "text",
                "reply": "No reviews found for this product.",
            }

        serializer = ReviewSerializer(
            reviews,
            many=True,
        )

        average = round(
            sum(r.rating for r in reviews) / reviews.count(),
            1,
        )

        return {
            "type": "reviews",
            "reply": f"Customer reviews for {product.name}.",
            "data": {
                "product": product.name,
                "average_rating": average,
                "total_reviews": reviews.count(),
                "reviews": serializer.data,
            },
        }