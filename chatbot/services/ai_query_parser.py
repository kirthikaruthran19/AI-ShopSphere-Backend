import re


class AIQueryParser:
    """
    Extract structured filters from natural language.
    """

    # --------------------------------------------------
    # Map user keywords to YOUR database categories
    # --------------------------------------------------

    CATEGORY_KEYWORDS = {

        # -----------------------
        # Laptops
        # -----------------------

        "laptop": "Laptops",
        "laptops": "Laptops",
        "notebook": "Laptops",
        "macbook": "Laptops",
        "gaming laptop": "Laptops",
        "ultrabook": "Laptops",

        # -----------------------
        # Mobiles
        # -----------------------

        "phone": "Mobiles",
        "phones": "Mobiles",
        "mobile": "Mobiles",
        "mobiles": "Mobiles",
        "iphone": "Mobiles",
        "android": "Mobiles",
        "smartphone": "Mobiles",

        # -----------------------
        # Audio
        # -----------------------

        "headphone": "Audio",
        "headphones": "Audio",
        "earphone": "Audio",
        "earphones": "Audio",
        "earbuds": "Audio",
        "airpods": "Audio",
        "audio": "Audio",
        "speaker": "Audio",
        "speakers": "Audio",

        # -----------------------
        # Cameras
        # -----------------------

        "camera": "Cameras",
        "cameras": "Cameras",
        "dslr": "Cameras",
        "mirrorless": "Cameras",

        # -----------------------
        # Accessories
        # -----------------------

        "mouse": "Accessories",
        "keyboard": "Accessories",
        "watch": "Accessories",
        "smart watch": "Accessories",
        "apple watch": "Accessories",
        "accessories": "Accessories",
    }

    # --------------------------------------------------
    # Purpose Detection
    # --------------------------------------------------

    PURPOSE_KEYWORDS = {

        "gaming": "gaming",
        "game": "gaming",

        "programming": "programming",
        "coding": "programming",
        "developer": "programming",

        "student": "student",
        "college": "student",
        "study": "student",

        "office": "office",
        "work": "office",
        "business": "office",

        "camera": "photography",
        "photography": "photography",

        "battery": "battery",

        "editing": "video editing",
        "video editing": "video editing",

        "music": "music",

        "travel": "travel",
    }

    # --------------------------------------------------
    # Supported Brands
    # --------------------------------------------------

    BRANDS = [

        "Apple",
        "Samsung",
        "Google",
        "Sony",
        "Canon",
        "Dell",
        "ASUS",
        "Logitech",
        "HP",
        "Lenovo",
        "Acer",
        "MSI",
        "LG",

    ]

    @classmethod
    def parse(cls, message):

        message_lower = message.lower()

        filters = {
    "category": None,
    "brand": None,
    "budget": None,
    "purpose": None,
    "keywords": [],
}

        # ------------------------------------------
        # Category Detection
        # ------------------------------------------

        for keyword, category in cls.CATEGORY_KEYWORDS.items():

            if keyword in message_lower:

                filters["category"] = category
                filters["keywords"].append(keyword)

        # ------------------------------------------
        # Purpose Detection
        # ------------------------------------------

        for keyword, purpose in cls.PURPOSE_KEYWORDS.items():

            if keyword in message_lower:

                filters["purpose"] = purpose
                break

        # ------------------------------------------
        # Brand Detection
        # ------------------------------------------

        for brand in cls.BRANDS:

            if brand.lower() in message_lower:

                filters["brand"] = brand
                break

        # ------------------------------------------
        # Budget Detection
        # ------------------------------------------

        budget_patterns = [

            r"under\s*₹?\s*(\d+)",

            r"below\s*₹?\s*(\d+)",

            r"less than\s*₹?\s*(\d+)",

            r"budget\s*₹?\s*(\d+)",

            r"within\s*₹?\s*(\d+)",

            r"around\s*₹?\s*(\d+)",

            r"₹\s*(\d+)",

        ]

        for pattern in budget_patterns:

            match = re.search(
                pattern,
                message_lower,
            )

            if match:

                filters["budget"] = int(
                    match.group(1)
                )

                break

        return filters