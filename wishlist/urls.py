from django.urls import path

from .views import (
    WishlistView,
    AddWishlistView,
    RemoveWishlistView,
    WishlistCountView,
    WishlistCheckView,
    ClearWishlistView,
)

urlpatterns = [

    path(
        "",
        WishlistView.as_view(),
        name="wishlist",
    ),

    path(
        "add/",
        AddWishlistView.as_view(),
        name="wishlist-add",
    ),

    path(
        "remove/<int:product_id>/",
        RemoveWishlistView.as_view(),
        name="wishlist-remove",
    ),

    path(
        "count/",
        WishlistCountView.as_view(),
        name="wishlist-count",
    ),

    path(
        "check/<int:product_id>/",
        WishlistCheckView.as_view(),
        name="wishlist-check",
    ),

    path(
        "clear/",
        ClearWishlistView.as_view(),
        name="wishlist-clear",
    ),

]