"""Serializers for user authentication (TokenAuthentication) and customer orders."""

from decimal import Decimal

from django.contrib.auth import authenticate, get_user_model
from django.db import transaction
from rest_framework import serializers

from catalog.models import Product

from .models import Order, OrderItem

User = get_user_model()


class InsufficientStockError(Exception):
    """Raised when an order line requests more units than available in stock."""

    def __init__(self, message: str, product_id: int, available: int, requested: int):
        super().__init__(message)
        self.message = message
        self.product_id = product_id
        self.available = available
        self.requested = requested


class UserSerializer(serializers.ModelSerializer):
    """Public identity fields returned to the React client after login."""

    full_name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "full_name"]

    def get_full_name(self, obj):
        return obj.get_full_name() or obj.username


class LoginSerializer(serializers.Serializer):
    """Credentials validator against Django's authentication backend."""

    username = serializers.CharField(max_length=150)
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate(self, attrs):
        user = authenticate(
            request=self.context.get("request"),
            username=attrs["username"],
            password=attrs["password"],
        )
        if user is None or not user.is_active:
            raise serializers.ValidationError("Invalid username or password.")
        attrs["user"] = user
        return attrs


class OrderItemSerializer(serializers.ModelSerializer):
    """Read serializer for a single line item inside an Order."""

    product_id = serializers.IntegerField(source="product.id", read_only=True)
    product_name = serializers.CharField(source="product.name", read_only=True)
    line_total = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ["id", "product_id", "product_name", "quantity", "unit_price", "line_total"]


class OrderSerializer(serializers.ModelSerializer):
    """Read serializer for an Order including nested OrderItem lines."""

    items = OrderItemSerializer(many=True, read_only=True)
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Order
        fields = ["id", "username", "status", "total", "created_at", "items"]


class OrderItemCreateSerializer(serializers.Serializer):
    """Write serializer for a single cart line submitted by the client (no price field)."""

    product_id = serializers.IntegerField(min_value=1)
    quantity = serializers.IntegerField(min_value=1)


class OrderCreateSerializer(serializers.Serializer):
    """Validates submitted cart lines, computes total server-side, and deducts stock atomically."""

    items = OrderItemCreateSerializer(many=True, allow_empty=False)

    def create(self, validated_data):
        user = self.context["request"].user
        raw_items = validated_data["items"]

        # Aggregate duplicate product_ids into a single deterministic map
        qty_by_product = {}
        for entry in raw_items:
            pid = entry["product_id"]
            qty_by_product[pid] = qty_by_product.get(pid, 0) + entry["quantity"]

        with transaction.atomic():
            # Lock product rows in deterministic ID order to prevent race conditions/deadlocks
            locked_products = {
                p.id: p
                for p in Product.objects.select_for_update()
                .filter(id__in=sorted(qty_by_product.keys()))
                .order_by("id")
            }

            missing = [pid for pid in qty_by_product if pid not in locked_products]
            if missing:
                raise serializers.ValidationError(
                    {"items": f"Unknown product ID(s): {missing}"}
                )

            # Validate stock for all lines BEFORE deducting any stock
            for pid, qty in qty_by_product.items():
                product = locked_products[pid]
                if qty > product.stock:
                    raise InsufficientStockError(
                        message=(
                            f"Insufficient stock for '{product.name}': "
                            f"requested {qty}, available {product.stock}."
                        ),
                        product_id=product.id,
                        available=product.stock,
                        requested=qty,
                    )

            order = Order.objects.create(user=user, status=Order.Status.PENDING)
            order_total = Decimal("0.00")
            items_to_create = []

            for pid, qty in qty_by_product.items():
                product = locked_products[pid]
                unit_price = product.price
                order_total += unit_price * qty
                items_to_create.append(
                    OrderItem(
                        order=order,
                        product=product,
                        quantity=qty,
                        unit_price=unit_price,
                    )
                )
                product.stock -= qty
                product.save(update_fields=["stock", "updated_at"])

            OrderItem.objects.bulk_create(items_to_create)
            order.total = order_total
            order.save(update_fields=["total"])

        return order
