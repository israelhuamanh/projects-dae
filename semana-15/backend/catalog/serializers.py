"""DRF serializers for Category and Product with nested category representation."""

from rest_framework import serializers

from .models import Category, Product


class CategorySummarySerializer(serializers.ModelSerializer):
    """Compact nested representation of a Category embedded inside Product payloads."""

    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description"]


class CategorySerializer(serializers.ModelSerializer):
    """Full Category serializer including annotated product count."""

    product_count = serializers.IntegerField(read_only=True, default=0)

    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description", "product_count", "created_at"]
        read_only_fields = ["id", "created_at", "product_count"]


class ProductSerializer(serializers.ModelSerializer):
    """Product serializer exposing the nested Category object in a single request.

    Read operations return the nested ``category`` dictionary (id, name, slug,
    description) so the frontend does not need a second HTTP request. Write
    operations accept ``category_id`` as a primary key reference.
    """

    category = CategorySummarySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True,
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "description",
            "price",
            "stock",
            "image",
            "category",
            "category_id",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "category", "created_at", "updated_at"]
