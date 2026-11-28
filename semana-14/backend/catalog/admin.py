"""Django Admin configuration for Category and Product models."""

from django.contrib import admin
from django.db.models import Count

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin list view and search configuration for Category."""

    list_display = ("id", "name", "slug", "product_count", "created_at")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("name",)

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.annotate(_product_count=Count("products"))

    @admin.display(description="Products", ordering="_product_count")
    def product_count(self, obj):
        return obj._product_count


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin list view, filters, and inline editing for Product."""

    list_display = ("id", "name", "category", "price", "stock", "has_image", "created_at")
    list_filter = ("category", "created_at")
    search_fields = ("name", "description", "category__name")
    list_editable = ("price", "stock")
    list_select_related = ("category",)
    ordering = ("-created_at", "-id")

    @admin.display(boolean=True, description="Image")
    def has_image(self, obj):
        return bool(obj.image)
