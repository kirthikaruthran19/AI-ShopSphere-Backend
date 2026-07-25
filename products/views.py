from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Category, Product
from .serializers import (
    CategorySerializer,
    ProductListSerializer,
    ProductDetailSerializer,
    ProductCreateUpdateSerializer,
)

from .filters import ProductFilter


class CategoryViewSet(viewsets.ModelViewSet):
    """
    Category CRUD APIs
    """

    queryset = Category.objects.filter(is_active=True)

    serializer_class = CategorySerializer

    permission_classes = [AllowAny]

    lookup_field = "slug"

    ordering = ["name"]


class ProductViewSet(viewsets.ModelViewSet):

    queryset = (
        Product.objects.select_related("category")
        .prefetch_related("images")
        .all()
    )

    permission_classes = [AllowAny]

    lookup_field = "slug"

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter,
    ]

    filterset_class = ProductFilter

    search_fields = [
        "name",
        "brand",
        "sku",
        "short_description",
    ]

    ordering_fields = [
        "price",
        "created_at",
        "stock",
        "name",
    ]

    ordering = [
        "-created_at",
    ]

    def get_serializer_class(self):

        if self.action == "list":
            return ProductListSerializer

        if self.action == "retrieve":
            return ProductDetailSerializer

        return ProductCreateUpdateSerializer