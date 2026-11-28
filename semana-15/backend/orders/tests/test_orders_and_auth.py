"""Automated security tests for Lab 15: SimpleJWT, RBAC (is_staff), server totals, and anti-IDOR."""

from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from catalog.models import Category, Product
from orders.models import Order

User = get_user_model()


class SecurityJwtApiTestCase(APITestCase):
    """Verify JWT lifecycle, resource-level permissions, server-computed totals, and anti-IDOR."""

    def setUp(self):
        self.staff_user = User.objects.create_user(
            username="staff_admin",
            password="StaffPass2026!",
            is_staff=True,
        )
        self.user_a = User.objects.create_user(
            username="cliente_israel",
            password="TechStore2026!",
            first_name="Israel",
            last_name="Huaman",
        )
        self.user_b = User.objects.create_user(
            username="cliente_demo",
            password="DemoStore2026!",
            first_name="Andrea",
            last_name="Torres",
        )
        self.category = Category.objects.create(
            name="Monitors & Components",
            description="GPUs and NVMe drives.",
        )
        self.gpu = Product.objects.create(
            category=self.category,
            name="NVIDIA GeForce RTX 4070 Super 12GB",
            description="12GB GDDR6X GPU",
            price=Decimal("629.00"),
            stock=1,
        )
        self.ssd = Product.objects.create(
            category=self.category,
            name="Samsung 990 Pro 2TB",
            description="PCIe 4.0 NVMe SSD",
            price=Decimal("169.50"),
            stock=5,
        )

    def _obtain_jwt(self, username, password):
        return self.client.post(
            reverse("token-obtain-pair"),
            {"username": username, "password": password},
            format="json",
        )

    def test_jwt_obtain_and_refresh(self):
        """POST /api/auth/token/ issues access+refresh JWTs and /refresh/ mints a new access token."""
        res = self._obtain_jwt("cliente_israel", "TechStore2026!")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn("access", res.data)
        self.assertIn("refresh", res.data)
        self.assertEqual(res.data["user"]["username"], "cliente_israel")

        refreshed = self.client.post(
            reverse("token-refresh"),
            {"refresh": res.data["refresh"]},
            format="json",
        )
        self.assertEqual(refreshed.status_code, status.HTTP_200_OK)
        self.assertIn("access", refreshed.data)

    def test_catalog_permissions_public_read_and_staff_only_write(self):
        """Catalog GET is public (200); POST is 401 anonymous, 403 customer, 201 staff."""
        url = reverse("product-list")
        payload = {
            "name": "Staff Test Keyboard",
            "description": "Created by staff only.",
            "price": "120.00",
            "stock": 5,
            "category_id": self.category.id,
        }

        # Anonymous GET -> 200
        self.assertEqual(self.client.get(url).status_code, status.HTTP_200_OK)
        # Anonymous POST -> 401
        self.assertEqual(self.client.post(url, payload, format="json").status_code, status.HTTP_401_UNAUTHORIZED)

        # Regular customer POST -> 403 Forbidden
        customer_access = self._obtain_jwt("cliente_israel", "TechStore2026!").data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {customer_access}")
        self.assertEqual(self.client.post(url, payload, format="json").status_code, status.HTTP_403_FORBIDDEN)

        # Staff POST -> 201 Created
        staff_access = self._obtain_jwt("staff_admin", "StaffPass2026!").data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {staff_access}")
        self.assertEqual(self.client.post(url, payload, format="json").status_code, status.HTTP_201_CREATED)

    def test_orders_require_bearer_jwt_and_ignore_manipulated_total(self):
        """GET /api/orders/ returns 401 without JWT, 200 with Bearer JWT; POST ignores forged total."""
        url = reverse("order-list-create")
        self.assertEqual(self.client.get(url).status_code, status.HTTP_401_UNAUTHORIZED)

        access_a = self._obtain_jwt("cliente_israel", "TechStore2026!").data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_a}")
        self.assertEqual(self.client.get(url).status_code, status.HTTP_200_OK)

        # Send tampered total=0.01 and price=0.01 -> server must ignore and compute 339.00
        res = self.client.post(
            url,
            {
                "items": [{"product_id": self.ssd.id, "quantity": 2, "price": "0.01"}],
                "total": "0.01",
            },
            format="json",
        )
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(res.data["total"], "339.00")

    def test_idor_attempt_on_foreign_order_returns_404(self):
        """User B requesting User A's order detail via /api/orders/<id>/ receives 404 Not Found."""
        access_a = self._obtain_jwt("cliente_israel", "TechStore2026!").data["access"]
        access_b = self._obtain_jwt("cliente_demo", "DemoStore2026!").data["access"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_a}")
        created = self.client.post(
            reverse("order-list-create"),
            {"items": [{"product_id": self.gpu.id, "quantity": 1}]},
            format="json",
        )
        self.assertEqual(created.status_code, status.HTTP_201_CREATED)
        order_id = created.data["id"]

        # Owner can read it -> 200
        detail_url = reverse("order-detail", args=[order_id])
        self.assertEqual(self.client.get(detail_url).status_code, status.HTTP_200_OK)

        # Foreign user gets 404 (not 200, and does not leak existence via 403)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_b}")
        self.assertEqual(self.client.get(detail_url).status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Order.objects.count(), 1)
