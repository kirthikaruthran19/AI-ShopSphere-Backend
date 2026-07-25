"""
URL configuration for config project.
"""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [

    # Django Admin
    path(
        "admin/",
        admin.site.urls,
    ),

    # Authentication APIs
    path(
        "api/auth/",
        include("accounts.urls"),
    ),

    # Product APIs
    path(
        "api/",
        include("products.urls"),
    ),

    # Cart APIs
    path(
        "api/cart/",
        include("cart.urls"),
    ),
     path(
        "api/",
        include("orders.urls"),
    ),
     path("api/payments/", include("payments.urls")),
     path(
    "api/reviews/",
    include("reviews.urls"),
),
path(
    "api/notifications/",
    include("notifications.urls"),
),
 path("api/wishlist/", include("wishlist.urls")),
 path("api/chat/", include("chatbot.urls")),
]

# Media Files
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )