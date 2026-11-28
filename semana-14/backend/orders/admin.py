"""Django Admin configuration for Order with inline OrderItem blocks."""

from django.contrib import admin

from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    """Display order line items inline inside the Order admin form."""

    model = OrderItem
    extra = 0
    fields = ("product", "quantity", "unit_price", "line_total_display")
    readonly_fields = ("line_total_display",)

    @admin.display(description="Line Total")
    def line_total_display(self, obj):
        if obj.pk and obj.unit_price is not None:
            return f"${obj.line_total:.2f}"
        return "-"


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Admin configuration for Order displaying inline items, filters, and search."""

    list_display = ("id", "user", "status", "total", "item_count", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("id", "user__username", "user__email", "items__product__name")
    readonly_fields = ("created_at",)
    inlines = [OrderItemInline]
    list_select_related = ("user",)

    @admin.display(description="Items")
    def item_count(self, obj):
        return obj.items.count()


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    """Standalone admin view for OrderItem inspection."""

    list_display = ("id", "order", "product", "quantity", "unit_price")
    list_filter = ("order__status",)
    search_fields = ("product__name", "order__user__username")
    list_select_related = ("order", "product")
