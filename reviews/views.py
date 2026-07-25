from django.db.models import Avg

from rest_framework import serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from orders.models import OrderItem
from notifications.services import create_notification

from .models import Review
from .permissions import IsReviewOwner
from .serializers import ReviewSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    """
    Product Review CRUD APIs
    """

    serializer_class = ReviewSerializer

    queryset = Review.objects.select_related(
        "user",
        "product",
    )

    def get_permissions(self):

        if self.action in [
            "list",
            "retrieve",
            "product_reviews",
            "rating_summary",
        ]:
            permission_classes = [AllowAny]

        elif self.action in [
            "update",
            "partial_update",
            "destroy",
        ]:
            permission_classes = [
                IsAuthenticated,
                IsReviewOwner,
            ]

        else:
            permission_classes = [
                IsAuthenticated,
            ]

        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):

        product = serializer.validated_data["product"]

        purchased = OrderItem.objects.filter(
            order__user=self.request.user,
            order__status="Delivered",
            product=product,
        ).exists()

        if not purchased:
            raise serializers.ValidationError(
                {
                    "detail":
                    "Only customers who purchased and received this product can write a review."
                }
            )

        already_reviewed = Review.objects.filter(
            user=self.request.user,
            product=product,
        ).exists()

        if already_reviewed:
            raise serializers.ValidationError(
                {
                    "detail":
                    "You have already reviewed this product."
                }
            )

        review = serializer.save(
            user=self.request.user,
            verified_purchase=True,
        )

        create_notification(
            user=self.request.user,
            title="Review Submitted",
            message=(
                f"Thank you! Your review for "
                f"'{product.name}' has been submitted successfully."
            ),
            notification_type="review",
        )

        return review

    def perform_update(self, serializer):

        review = serializer.save()

        create_notification(
            user=self.request.user,
            title="Review Updated",
            message=(
                f"Your review for "
                f"'{review.product.name}' has been updated successfully."
            ),
            notification_type="review",
        )

        return review

    def get_queryset(self):

        queryset = Review.objects.select_related(
            "user",
            "product",
        )

        if self.action in [
            "list",
            "product_reviews",
            "rating_summary",
        ]:
            queryset = queryset.filter(
                is_active=True,
            )

        return queryset

    @action(
        detail=False,
        methods=["get"],
        url_path=r"product/(?P<product_id>[^/.]+)",
        permission_classes=[AllowAny],
    )
    def product_reviews(
        self,
        request,
        product_id=None,
    ):

        reviews = Review.objects.filter(
            product_id=product_id,
            is_active=True,
        ).select_related(
            "user",
        )

        serializer = self.get_serializer(
            reviews,
            many=True,
        )

        return Response(serializer.data)

    @action(
        detail=False,
        methods=["get"],
        url_path=r"summary/(?P<product_id>[^/.]+)",
        permission_classes=[AllowAny],
    )
    def rating_summary(
        self,
        request,
        product_id=None,
    ):

        reviews = Review.objects.filter(
            product_id=product_id,
            is_active=True,
        )

        total_reviews = reviews.count()

        average_rating = reviews.aggregate(
            Avg("rating")
        )["rating__avg"]

        if average_rating is None:
            average_rating = 0

        summary = {
            "average_rating": round(average_rating, 1),
            "total_reviews": total_reviews,
            "five_star": reviews.filter(rating=5).count(),
            "four_star": reviews.filter(rating=4).count(),
            "three_star": reviews.filter(rating=3).count(),
            "two_star": reviews.filter(rating=2).count(),
            "one_star": reviews.filter(rating=1).count(),
        }

        return Response(summary)

    def destroy(
        self,
        request,
        *args,
        **kwargs,
    ):

        review = self.get_object()

        if review.user != request.user:
            return Response(
                {
                    "detail":
                    "You do not have permission to delete this review."
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        review.delete()

        create_notification(
            user=request.user,
            title="Review Deleted",
            message="Your review has been deleted successfully.",
            notification_type="review",
        )

        return Response(
            {
                "success": True,
                "message": "Review deleted successfully."
            },
            status=status.HTTP_200_OK,
        )