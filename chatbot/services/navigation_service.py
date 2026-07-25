class NavigationService:
    """
    Handles only website navigation.
    """

    NAVIGATION = {
        "home": "/",
        "shop": "/shop",
        "products": "/shop",
        "cart": "/cart",
        "wishlist": "/wishlist",
        "orders": "/orders",
        "profile": "/profile",
        "checkout": "/checkout",
        "login": "/login",
        "register": "/register",
    }

    KEYWORDS = {
        "home": [
            "go home",
            "open home",
            "take me home",
            "home page",
        ],

        "shop": [
            "go to shop",
            "open shop",
            "browse shop",
            "browse products",
            "take me to shop",
        ],

        "cart": [
            "go to cart",
            "open cart",
            "navigate to cart",
            "take me to cart",
        ],

        "wishlist": [
            "go to wishlist",
            "open wishlist",
            "navigate to wishlist",
            "take me to wishlist",
        ],

        "orders": [
            "go to orders",
            "open orders",
            "navigate to orders",
            "take me to orders",
        ],

        "profile": [
            "go to profile",
            "open profile",
            "navigate to profile",
            "take me to profile",
            "open account",
        ],

        "checkout": [
            "go to checkout",
            "open checkout",
            "navigate to checkout",
        ],

        "login": [
            "go to login",
            "open login",
            "sign in page",
        ],

        "register": [
            "go to register",
            "open register",
            "sign up page",
            "create account page",
        ],
    }

    @classmethod
    def detect_navigation(cls, message):

        message = message.lower().strip()

        for page, keywords in cls.KEYWORDS.items():

            for keyword in keywords:

                if message == keyword or message.startswith(keyword):

                    return {
                        "type": "navigation",
                        "reply": f"Opening {page}...",
                        "action": {
                            "type": "navigate",
                            "path": cls.NAVIGATION[page],
                        },
                    }

        return None