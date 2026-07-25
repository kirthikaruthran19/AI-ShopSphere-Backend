from django.db.models import Q

from products.models import Product

from chatbot.product_serializer import ChatbotProductSerializer

from chatbot.services.navigation_service import NavigationService
from chatbot.services.cart_service import CartService
from chatbot.services.wishlist_service import WishlistService
from chatbot.services.order_service import OrderService

from chatbot.services.memory_service import MemoryService
from chatbot.services.product_details_service import ProductDetailsService
from chatbot.services.comparison_service import ComparisonService
from chatbot.services.recommendation_service import RecommendationService

from chatbot.services.conversation_state import ConversationState
from chatbot.services.profile_service import ProfileService
from chatbot.services.payment_service import PaymentService
from chatbot.services.tracking_service import TrackingService
from chatbot.services.notification_service import NotificationService
from chatbot.services.coupon_service import CouponService
from chatbot.services.review_service import ReviewService
from chatbot.services.faq_service import FAQService


class ChatbotService:
    """
    Main AI-ShopSphere Chatbot Service
    """

    # ==========================================================
    # Product Search
    # ==========================================================

    @classmethod
    def search_products(cls, keyword):

        products = Product.objects.filter(
            Q(name__icontains=keyword)
            | Q(brand__icontains=keyword)
            | Q(category__name__icontains=keyword),
            is_active=True,
        ).distinct()

        if not products.exists():
            return []

        serializer = ChatbotProductSerializer(
            products,
            many=True,
        )

        return serializer.data

    # ==========================================================
    # Main Chatbot
    # ==========================================================

    @classmethod
    def process_message(cls, message, user=None):

        message = message.lower().strip()

        # ======================================================
        # Pending Conversation State
        # ======================================================

        pending = None

        if user and user.is_authenticated:
            pending = ConversationState.get_pending(user.id)

        if pending == "budget":

            message = f"budget {message}"

            ConversationState.clear(user.id)

        elif pending == "category":

            ConversationState.clear(user.id)

        # ======================================================
        # STEP 1 : Cart
        # ======================================================

        if user and user.is_authenticated:

            cart_response = CartService.detect_cart_intent(
                message,
                user,
            )

            if cart_response:
                return cart_response

        # ======================================================
        # STEP 2 : Wishlist
        # ======================================================

        if user and user.is_authenticated:

            wishlist_response = WishlistService.detect_wishlist_intent(
                message,
                user,
            )

            if wishlist_response:
                return wishlist_response

        # ======================================================
        # STEP 3 : Navigation
        # ======================================================

        navigation = NavigationService.detect_navigation(
            message
        )

        if navigation:
            return navigation


        # ======================================================
        # STEP 4 : Profile
        # ======================================================

        if ProfileService.detect_profile_intent(message):

         return ProfileService.get_profile(user)

        # ======================================================
        # STEP 5 : Payment
        # ======================================================

        if PaymentService.detect_payment_intent(message):

         return PaymentService.get_payment_response(message)

        # ======================================================
        # STEP 6 : Order Tracking
        # ======================================================

        if user and user.is_authenticated:

         if TrackingService.detect_tracking_intent(message):

          return TrackingService.get_tracking(user)

       # ======================================================
        # STEP 7 : Orders
       # ======================================================

        if user and user.is_authenticated:

         order_response = OrderService.detect_order_intent(
        message,
        user,
    )

        if order_response:

         return order_response


        # ======================================================
        # Notifications
        # ======================================================
 
        if NotificationService.detect_notification_intent(message):

         return NotificationService.get_notifications(user)



        # ======================================================
        # Coupons
        # ======================================================

        if CouponService.detect_coupon_intent(message):

         return CouponService.get_coupons()

        # ======================================================
        # Product Reviews
        # ======================================================

        if ReviewService.detect_review_intent(message):

         return ReviewService.get_reviews(message)


        # ======================================================
        # FAQs
        # ======================================================

        faq_response = FAQService.detect_faq_intent(message)

        if faq_response:

         return faq_response
        # ======================================================
        # STEP 8 : Reset Conversation
        # ======================================================

        if MemoryService.detect_reset_intent(message):

            return MemoryService.reset_memory(user)

        # ======================================================
        # STEP 9 : Product Details
        # ======================================================

        if ProductDetailsService.detect_detail_intent(
            message
        ):

            return ProductDetailsService.get_product_details(
                message
            )

        # ======================================================
        # STEP 10 : Product Comparison
        # ======================================================

        if ComparisonService.detect_compare_intent(
            message
        ):

            return ComparisonService.compare_products(
                message
            )

        # ======================================================
        # STEP 11 : AI Recommendations
        # ======================================================

        if RecommendationService.detect_recommendation_intent(
            message
        ):

            return RecommendationService.recommend_products(
                message=message,
                user=user,
            )

        # ======================================================
        # PART 2 STARTS HERE
        # ======================================================


        # ======================================================
        # STEP 12 : Product Search
        # ======================================================

        searched = set()

        for word in message.split():

            if len(word) < 2:
                continue

            if word in searched:
                continue

            searched.add(word)

            products = cls.search_products(word)

            if products:

                return {
                    "type": "products",
                    "reply": "Here are the products I found.",
                    "products": products,
                    "action": None,
                }

        # ======================================================
        # STEP 13 : Greetings
        # ======================================================

        greetings = [
            "hi",
            "hello",
            "hey",
            "good morning",
            "good afternoon",
            "good evening",
        ]

        if any(greet in message for greet in greetings):

            username = (
                user.username
                if user and user.is_authenticated
                else "there"
            )

            return {
                "type": "text",
                "reply": (
                    f"Hello {username}! Welcome to AI-ShopSphere.\n\n"
                    "I can help you with:\n\n"
                    "• Find Products\n"
                    "• Compare Products\n"
                    "• Product Recommendations\n"
                    "• Manage Cart\n"
                    "• Manage Wishlist\n"
                    "• Track Orders\n"
                    "• Checkout Assistance\n"
                    "• Website Navigation\n\n"
                    "How can I help you today?"
                ),
                "action": None,
            }

        # ======================================================
        # STEP 14 : Help
        # ======================================================

        if "help" in message:

            return {
                "type": "text",
                "reply": (
                    "Here are some things you can ask me:\n\n"
                    "Navigation\n"
                    "• Go to Shop\n"
                    "• Open Cart\n"
                    "• Open Wishlist\n"
                    "• Open Orders\n"
                    "• Open Profile\n\n"
                    "Shopping\n"
                    "• Search iPhone\n"
                    "• Search Samsung Phones\n"
                    "• Show Gaming Laptops\n"
                    "• Compare Products\n"
                    "• Recommend a Laptop\n"
                    "• Recommend a Phone Under ₹30000\n"
                    "• Tell me about MacBook Pro\n\n"
                    "Cart\n"
                    "• Add MacBook Pro to Cart\n"
                    "• Remove MacBook Pro\n"
                    "• Show My Cart\n"
                    "• Clear Cart\n\n"
                    "Wishlist\n"
                    "• Add iPhone to Wishlist\n"
                    "• Remove iPhone from Wishlist\n"
                    "• Show My Wishlist\n"
                    "• Clear Wishlist\n\n"
                    "Orders\n"
                    "• Show My Orders\n"
                    "• Track My Order"
                ),
                "action": None,
            }

        # ======================================================
        # STEP 15 : Fallback
        # ======================================================

        return {
            "type": "error",
            "reply": (
                "I'm the AI-ShopSphere Shopping Assistant.\n\n"
                "I can help you with:\n\n"
                "• Product Search\n"
                "• Product Details\n"
                "• Product Comparison\n"
                "• Product Recommendations\n"
                "• Cart Management\n"
                "• Wishlist Management\n"
                "• Orders\n"
                "• Checkout\n"
                "• Website Navigation\n\n"
                "Please ask something related to AI-ShopSphere."
            ),
            "action": None,
        }