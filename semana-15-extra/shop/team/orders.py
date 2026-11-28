"""Team orders module (Tasks 2 & 3): server-computed totals, atomic stock, and anti-IDOR 404."""
from decimal import Decimal

from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from shop.models import Order, OrderItem, Product
from shop.serializers import order_dict


class OrderListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        orders = Order.objects.filter(owner=request.user).prefetch_related("items").order_by("id")
        return Response([order_dict(o) for o in orders])

    def post(self, request):
        raw_items = request.data.get("items")
        if not isinstance(raw_items, list) or len(raw_items) == 0:
            raise ValidationError({"items": "Debes enviar una lista no vacía de ítems."})

        parsed = []
        for entry in raw_items:
            if not isinstance(entry, dict):
                raise ValidationError({"items": "Cada ítem debe ser un objeto JSON."})
            prod_id = entry.get("product")
            qty = entry.get("quantity")
            if (
                isinstance(prod_id, bool)
                or not isinstance(prod_id, int)
                or isinstance(qty, bool)
                or not isinstance(qty, int)
                or qty < 1
                or qty > 20
            ):
                raise ValidationError(
                    {"items": "product debe ser entero y quantity un entero entre 1 y 20."}
                )
            parsed.append((prod_id, qty))

        with transaction.atomic():
            order = Order.objects.create(owner=request.user, total=Decimal("0.00"))
            total = Decimal("0.00")

            for prod_id, qty in parsed:
                product = Product.objects.select_for_update().filter(
                    pk=prod_id, is_active=True
                ).first()
                if product is None:
                    raise ValidationError({"items": f"Producto {prod_id} no existe o está retirado."})
                if qty > product.stock:
                    raise ValidationError(
                        {"items": f"Stock insuficiente para {product.name} (disponible: {product.stock})."}
                    )
                unit_price = product.price
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=qty,
                    unit_price=unit_price,
                )
                product.stock -= qty
                product.save(update_fields=["stock"])
                total += unit_price * qty

            order.total = total
            order.save(update_fields=["total"])

        order = Order.objects.prefetch_related("items").get(pk=order.pk)
        return Response(order_dict(order), status=status.HTTP_201_CREATED)


class OrderDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk):
        order = get_object_or_404(
            Order.objects.filter(owner=request.user).prefetch_related("items"),
            pk=pk,
        )
        return Response(order_dict(order))
