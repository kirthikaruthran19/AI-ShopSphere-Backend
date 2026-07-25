from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Category,
    Product,
    ProductImage,
)


class ProductImageInline(admin.TabularInline):
    """
    Inline Product Images
    """
    model = ProductImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """
    Category Admin
    """

    list_display = (
        "id",
        "name",
        "slug",
        "is_active",
        "created_at",
    )

    list_display_links = (
        "id",
        "name",
    )

    search_fields = (
        "name",
        "description",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    ordering = (
        "name",
    )

    list_editable = (
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    fieldsets = (
        (
            "Category Information",
            {
                "fields": (
                    "name",
                    "slug",
                    "description",
                    "image",
                )
            },
        ),
        (
            "Status",
            {
                "fields": (
                    "is_active",
                )
            },
        ),
        (
            "Timestamps",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """
    Product Admin
    """

    list_display = (
        "id",
        "thumbnail_preview",
        "name",
        "category",
        "brand",
        "sku",
        "price",
        "discount_price",
        "stock",
        "is_featured",
        "is_active",
        "created_at",
    )

    list_display_links = (
        "id",
        "name",
    )

    search_fields = (
        "name",
        "brand",
        "sku",
    )

    list_filter = (
        "category",
        "brand",
        "is_featured",
        "is_active",
        "created_at",
    )

    ordering = (
        "-created_at",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    list_editable = (
        "price",
        "stock",
        "is_featured",
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
        "thumbnail_preview",
    )

    inlines = [
        ProductImageInline,
    ]

    fieldsets = (
        (
            "Category",
            {
                "fields": (
                    "category",
                )
            },
        ),
        (
            "Basic Information",
            {
                "fields": (
                    "name",
                    "slug",
                    "brand",
                    "sku",
                )
            },
        ),
        (
            "Descriptions",
            {
                "fields": (
                    "short_description",
                    "description",
                )
            },
        ),
        (
            "Pricing",
            {
                "fields": (
                    "price",
                    "discount_price",
                )
            },
        ),
        (
            "Inventory",
            {
                "fields": (
                    "stock",
                )
            },
        ),
        (
            "Image",
            {
                "fields": (
                    "thumbnail",
                    "thumbnail_preview",
                )
            },
        ),
        (
            "Status",
            {
                "fields": (
                    "is_featured",
                    "is_active",
                )
            },
        ),
        (
            "Timestamps",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )

    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" width="80" height="80" style="border-radius:8px;" />',
                obj.thumbnail.url,
            )
        return "No Image"

    thumbnail_preview.short_description = "Preview"


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    """
    Product Image Admin
    """

    list_display = (
        "id",
        "product",
        "image_preview",
        "is_primary",
        "created_at",
    )

    list_display_links = (
        "id",
        "product",
    )

    search_fields = (
        "product__name",
    )

    list_filter = (
        "is_primary",
        "created_at",
    )

    readonly_fields = (
        "image_preview",
        "created_at",
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" style="border-radius:8px;" />',
                obj.image.url,
            )
        return "No Image"

    image_preview.short_description = "Preview"