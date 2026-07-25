from django.core.management.base import BaseCommand

from products.seeders.categories import seed_categories
from products.seeders.products import seed_products


class Command(BaseCommand):
    help = "Seed AI-ShopSphere database"

    def handle(self, *args, **kwargs):

        self.stdout.write(
            self.style.SUCCESS(
                "\n========== AI-ShopSphere Database Seeder ==========\n"
            )
        )

        seed_categories(self)
        seed_products(self)

        self.stdout.write(
            self.style.SUCCESS(
                "\n========== Database Seeding Completed ==========\n"
            )
        )