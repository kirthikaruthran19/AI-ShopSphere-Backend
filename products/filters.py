import django_filters

from .models import Category, Product


class ProductFilter(django_filters.FilterSet):
    """
    Product Filters
    """

    category = django_filters.ModelChoiceFilter(
        field_name="category",
        queryset=Category.objects.all(),
        to_field_name="slug",
    )

    brand = django_filters.CharFilter(
        field_name="brand",
        lookup_expr="iexact",
    )

    min_price = django_filters.NumberFilter(
        field_name="price",
        lookup_expr="gte",
    )

    max_price = django_filters.NumberFilter(
        field_name="price",
        lookup_expr="lte",
    )

    is_featured = django_filters.BooleanFilter(
        field_name="is_featured",
    )

    is_active = django_filters.BooleanFilter(
        field_name="is_active",
    )

    in_stock = django_filters.BooleanFilter(
        method="filter_in_stock",
    )

    class Meta:
        model = Product

        fields = [
            "category",
            "brand",
            "is_featured",
            "is_active",
        ]

    def filter_in_stock(self, queryset, name, value):
        if value:
            return queryset.filter(stock__gt=0)
        return queryset.filter(stock=0)