import json

from django.conf import settings
from groq import Groq


class GroqService:
    """
    Handles all Groq AI interactions.
    """

    MODEL = "llama-3.3-70b-versatile"

    @classmethod
    def _get_client(cls):
        """
        Create Groq client.
        """

        return Groq(
            api_key=settings.GROQ_API_KEY
        )

    # ==========================================================
    # Extract Shopping Filters
    # ==========================================================

    @classmethod
    def extract_filters(cls, message):
        """
        Convert natural language into structured shopping filters.
        """

        prompt = f"""
You are an AI shopping assistant.

Extract shopping filters from the user's request.

Return ONLY valid JSON.

JSON Format:

{{
    "category": null,
    "brand": null,
    "budget": null,
    "purpose": null,
    "keywords": []
}}

Rules:

Categories must be one of:

- Mobiles
- Laptops
- Audio
- Cameras
- Accessories

Supported brands:

Apple
Samsung
Sony
Canon
Dell
ASUS
Google
Logitech
HP
Lenovo
Acer
MSI
LG

Budget must be an integer.

Keywords must be an array.

User Request:

{message}
"""

        try:

            client = cls._get_client()

            response = client.chat.completions.create(
                model=cls.MODEL,
                temperature=0,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a shopping assistant. "
                            "Always respond using JSON only."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
            )

            content = response.choices[0].message.content.strip()

            # Remove markdown if present

            if content.startswith("```json"):
                content = content.replace("```json", "", 1)

            if content.startswith("```"):
                content = content.replace("```", "", 1)

            if content.endswith("```"):
                content = content[:-3]

            content = content.strip()

            print("\n========== GROQ FILTER RESPONSE ==========")
            print(content)
            print("==========================================\n")

            data = json.loads(content)

            return {
                "category": data.get("category"),
                "brand": data.get("brand"),
                "budget": data.get("budget"),
                "purpose": data.get("purpose"),
                "keywords": data.get("keywords", []),
            }

        except Exception as e:

            print("\n========== GROQ FILTER ERROR ==========")
            print(e)
            print("=======================================\n")

            return {
                "category": None,
                "brand": None,
                "budget": None,
                "purpose": None,
                "keywords": [],
            }

    # ==========================================================
    # Generate AI Recommendation Reply
    # ==========================================================

    @classmethod
    def generate_recommendation_reply(
        cls,
        user_message,
        products,
    ):
        """
        Generate a conversational recommendation.
        """

        if not products:
            return (
                "Sorry, I couldn't find suitable products."
            )

        product_data = []

        for product in products:

            product_data.append(
                {
                    "name": product.name,
                    "brand": product.brand,
                    "price": float(product.price),
                    "category": product.category.name,
                }
            )

        prompt = f"""
You are an expert shopping assistant.

User Request:

{user_message}

Products:

{json.dumps(product_data, indent=2)}

Instructions:

- Recommend the best product.
- Explain WHY.
- Mention one alternative if available.
- Maximum 80 words.
- Do NOT invent specifications.
- Use only the provided products.
"""

        try:

            client = cls._get_client()

            response = client.chat.completions.create(
                model=cls.MODEL,
                temperature=0.4,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful AI shopping assistant."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
            )

            return (
                response.choices[0]
                .message.content
                .strip()
            )

        except Exception as e:

            print("\n========== GROQ REPLY ERROR ==========")
            print(e)
            print("======================================\n")

            top = products[0]

            return (
                f"I recommend {top.name} from "
                f"{top.brand}. It is one of the best "
                "matches for your request."
            )

    # ==========================================================
    # Generate AI Product Comparison
    # ==========================================================

        # ==========================================================
    # Generate AI Product Details
    # ==========================================================

    @classmethod
    def generate_product_details(cls, product):
        """
        Generate an AI explanation for a product.
        """

        client = cls._get_client()

        prompt = f"""
You are an AI shopping assistant.

Explain this product in a friendly and professional way.

Product Name:
{product.name}

Brand:
{product.brand}

Price:
₹{product.price}

Description:
{product.description}

Short Description:
{product.short_description}

Instructions:

- Explain the product naturally.
- Mention the main features.
- Mention the best use cases.
- Mention who should buy it.
- Keep the answer under 150 words.
- Do NOT invent specifications.
"""

        try:

            response = client.chat.completions.create(
                model=cls.MODEL,
                temperature=0.4,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful AI shopping assistant."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
            )

            return (
                response.choices[0]
                .message.content
                .strip()
            )

        except Exception as e:

            print("\n========== GROQ PRODUCT DETAILS ERROR ==========")
            print(e)
            print("================================================\n")

            return (
                f"{product.name} is a premium product from "
                f"{product.brand}. Please check the product details below."
            )