from products.models import Category


CATEGORIES = [
    {
        "name": "Electronics",
        "description": "Latest laptops, cameras, monitors and smart electronic devices.",
    },
    {
        "name": "Mobiles",
        "description": "Premium smartphones from Apple, Samsung, Google, OnePlus and more.",
    },
    {
        "name": "Fashion",
        "description": "Trending clothing, footwear and lifestyle products.",
    },
    {
        "name": "Home",
        "description": "Furniture, kitchen appliances and home essentials.",
    },
    {
        "name": "Gaming",
        "description": "Gaming consoles, accessories and PC gaming gear.",
    },
    {
        "name": "Accessories",
        "description": "Chargers, headphones, keyboards, mice and everyday tech accessories.",
    },
]


def seed_categories(command):
    command.stdout.write(
        command.style.WARNING("\nCreating Categories...\n")
    )

    for item in CATEGORIES:

        category, created = Category.objects.get_or_create(
            name=item["name"],
            defaults={
                "description": item["description"],
                "is_active": True,
            },
        )

        if created:
            command.stdout.write(
                command.style.SUCCESS(
                    f"✓ Created Category: {category.name}"
                )
            )
        else:
            command.stdout.write(
                command.style.WARNING(
                    f"• Already Exists: {category.name}"
                )
            )

    command.stdout.write(
        command.style.SUCCESS(
            "\n✓ Categories seeded successfully!\n"
        )
    )