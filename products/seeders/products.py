from decimal import Decimal

from products.models import Category, Product
PRODUCTS = [
    {
        "category": "Electronics",
        "name": "MacBook Pro M4",
        "brand": "Apple",
        "sku": "APP-MBP-M4-001",
        "short_description": "Apple's latest M4-powered professional laptop.",
        "description": "The Apple MacBook Pro M4 delivers exceptional performance with the M4 chip, Liquid Retina XDR display and all-day battery life.",
        "price": Decimal("199999.00"),
        "discount_price": Decimal("189999.00"),
        "stock": 25,
        "is_featured": True,
    },
    {
        "category": "Electronics",
        "name": "Dell XPS 15",
        "brand": "Dell",
        "sku": "DEL-XPS15-001",
        "short_description": "Premium Windows ultrabook.",
        "description": "Dell XPS 15 features Intel Core Ultra processors, OLED display and premium aluminum design.",
        "price": Decimal("179999.00"),
        "discount_price": Decimal("169999.00"),
        "stock": 18,
        "is_featured": True,
    },
    {
        "category": "Electronics",
        "name": "HP Spectre x360",
        "brand": "HP",
        "sku": "HP-SPX360-001",
        "short_description": "Convertible premium laptop.",
        "description": "HP Spectre x360 combines power, elegance and flexibility for professionals.",
        "price": Decimal("164999.00"),
        "discount_price": Decimal("154999.00"),
        "stock": 15,
        "is_featured": False,
    },
    {
        "category": "Electronics",
        "name": "Samsung Smart Monitor M8",
        "brand": "Samsung",
        "sku": "SAM-M8-001",
        "short_description": "Smart 4K monitor.",
        "description": "Samsung Smart Monitor M8 provides UHD resolution with built-in smart TV features.",
        "price": Decimal("64999.00"),
        "discount_price": Decimal("59999.00"),
        "stock": 20,
        "is_featured": False,
    },
    {
        "category": "Electronics",
        "name": "LG UltraFine 4K Monitor",
        "brand": "LG",
        "sku": "LG-UF4K-001",
        "short_description": "Professional 4K display.",
        "description": "Ideal for designers and creators with HDR support and USB-C connectivity.",
        "price": Decimal("54999.00"),
        "discount_price": Decimal("49999.00"),
        "stock": 25,
        "is_featured": False,
    },
    {
        "category": "Electronics",
        "name": "Canon EOS R50",
        "brand": "Canon",
        "sku": "CAN-R50-001",
        "short_description": "Mirrorless camera.",
        "description": "Compact mirrorless camera with 24.2 MP sensor and 4K video recording.",
        "price": Decimal("84999.00"),
        "discount_price": Decimal("79999.00"),
        "stock": 12,
        "is_featured": True,
    },
    {
        "category": "Electronics",
        "name": "Sony ZV-E10 II",
        "brand": "Sony",
        "sku": "SON-ZVE10II-001",
        "short_description": "Content creator camera.",
        "description": "Designed for vloggers with excellent autofocus and cinematic video quality.",
        "price": Decimal("92999.00"),
        "discount_price": Decimal("87999.00"),
        "stock": 10,
        "is_featured": False,
    },
    {
        "category": "Electronics",
        "name": "iPad Pro M4",
        "brand": "Apple",
        "sku": "APP-IPADM4-001",
        "short_description": "Apple's most powerful tablet.",
        "description": "Ultra Retina XDR display with Apple Pencil Pro support.",
        "price": Decimal("119999.00"),
        "discount_price": Decimal("114999.00"),
        "stock": 16,
        "is_featured": True,
    },
    {
        "category": "Electronics",
        "name": "Kindle Paperwhite",
        "brand": "Amazon",
        "sku": "KIN-PW-001",
        "short_description": "Premium eBook reader.",
        "description": "Waterproof Kindle with adjustable warm light and weeks of battery life.",
        "price": Decimal("16999.00"),
        "discount_price": Decimal("14999.00"),
        "stock": 35,
        "is_featured": False,
    },
    {
        "category": "Electronics",
        "name": "Apple Watch Ultra 2",
        "brand": "Apple",
        "sku": "APP-AWU2-001",
        "short_description": "Advanced smartwatch.",
        "description": "Premium smartwatch built for adventure, fitness and productivity.",
        "price": Decimal("89999.00"),
        "discount_price": Decimal("84999.00"),
        "stock": 22,
        "is_featured": True,
    },
]

def seed_products(command):

    command.stdout.write(
        command.style.WARNING("\nCreating Products...\n")
    )

    for item in PRODUCTS:

        category = Category.objects.get(
            name=item["category"]
        )

        product, created = Product.objects.get_or_create(
            sku=item["sku"],
            defaults={
                "category": category,
                "name": item["name"],
                "brand": item["brand"],
                "short_description": item["short_description"],
                "description": item["description"],
                "price": item["price"],
                "discount_price": item["discount_price"],
                "stock": item["stock"],
                "is_featured": item["is_featured"],
                "is_active": True,
            },
        )

        if created:
            command.stdout.write(
                command.style.SUCCESS(
                    f"✓ Created Product: {product.name}"
                )
            )
        else:
            command.stdout.write(
                command.style.WARNING(
                    f"• Already Exists: {product.name}"
                )
            )

    command.stdout.write(
        command.style.SUCCESS(
            "\n✓ Products seeded successfully!\n"
        )
    )