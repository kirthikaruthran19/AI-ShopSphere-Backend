class ProductRanker:
    """
    Scores products based on how well they match
    the user's request.
    """

    @classmethod
    def score(cls, product, filters):

        score = 0

        # -----------------------------------------
        # Featured Products
        # -----------------------------------------

        if getattr(product, "is_featured", False):
            score += 40

        # -----------------------------------------
        # Stock Availability
        # -----------------------------------------

        if getattr(product, "stock", 0) > 0:
            score += 30

        # -----------------------------------------
        # Brand Match
        # -----------------------------------------

        brand = filters.get("brand")

        if brand:

            if getattr(product, "brand", "").lower() == brand.lower():
                score += 60

        # -----------------------------------------
        # Category Match
        # -----------------------------------------

        category = filters.get("category")

        if category:

            if (
                getattr(product, "category", None)
                and product.category.name.lower() == category.lower()
            ):
                score += 50

        # -----------------------------------------
        # Budget Match
        # -----------------------------------------

        budget = filters.get("budget")

        if budget:

            if product.price <= budget:
                score += 25

            else:
                score -= 15

        # -----------------------------------------
        # Purpose Match
        # -----------------------------------------

        purpose = filters.get("purpose")

        if purpose:

            searchable_text = " ".join(
                filter(
                    None,
                    [
                        getattr(product, "name", ""),
                        getattr(product, "short_description", ""),
                        getattr(product, "description", ""),
                    ],
                )
            ).lower()

            if purpose.lower() in searchable_text:
                score += 40

        # -----------------------------------------
        # Keyword Match
        # -----------------------------------------

        for keyword in filters.get("keywords", []):

            keyword = keyword.lower()

            if keyword in getattr(product, "name", "").lower():
                score += 35

            short_description = getattr(
                product,
                "short_description",
                "",
            )

            if short_description and keyword in short_description.lower():
                score += 20

            description = getattr(
                product,
                "description",
                "",
            )

            if description and keyword in description.lower():
                score += 20

            brand_name = getattr(
                product,
                "brand",
                "",
            )

            if brand_name and keyword in brand_name.lower():
                score += 20

        return score