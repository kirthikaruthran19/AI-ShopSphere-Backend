import random

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from products.models import Product
from reviews.models import Review


class Command(BaseCommand):
    help = "Generate sample product reviews"

    REVIEW_DATA = [

        (
            "Amazing Product",
            "Excellent quality. Highly recommended.",
            5,
        ),

        (
            "Worth the Money",
            "Great value for the price.",
            5,
        ),

        (
            "Very Good",
            "Performance is excellent and delivery was quick.",
            4,
        ),

        (
            "Good Purchase",
            "Satisfied with the overall experience.",
            4,
        ),

        (
            "Excellent Battery",
            "Battery backup exceeded my expectations.",
            5,
        ),

        (
            "Fantastic Camera",
            "Image quality is outstanding.",
            5,
        ),

        (
            "Premium Build",
            "Looks and feels premium.",
            5,
        ),

        (
            "Nice Display",
            "Display is bright and colorful.",
            4,
        ),

        (
            "Smooth Performance",
            "Runs everything without any lag.",
            5,
        ),

        (
            "Highly Recommended",
            "Would definitely buy again.",
            5,
        ),

        (
            "Decent Product",
            "Overall a good purchase.",
            4,
        ),

        (
            "Average",
            "Good but has room for improvement.",
            3,
        ),
    ]

    def handle(self, *args, **kwargs):

        users = list(User.objects.all())
        products = list(Product.objects.all())

        if not users:
            self.stdout.write(
                self.style.ERROR(
                    "No users found."
                )
            )
            return

        if not products:
            self.stdout.write(
                self.style.ERROR(
                    "No products found."
                )
            )
            return

        created = 0

        for product in products:

            reviewers = random.sample(
                users,
                min(len(users), 5),
            )

            for user in reviewers:

                if Review.objects.filter(
                    user=user,
                    product=product,
                ).exists():
                    continue

                title, comment, rating = random.choice(
                    self.REVIEW_DATA
                )

                Review.objects.create(

                    user=user,

                    product=product,

                    rating=rating,

                    title=title,

                    comment=comment,

                    verified_purchase=True,

                    is_active=True,

                )

                created += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"{created} reviews created successfully."
            )
        )