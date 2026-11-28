"""Automated API tests for TokenAuthentication, order creation, isolation, and last-unit stock."""

from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from catalog.models import Category, Product
from orders.models import Order

User = get_user_model()


class OrdersAndAuthApiTestCase(APITestCase):
    """Verify login, IsAuthenticated enforcement, server-side totals, and last-unit protection."""

    def setUp(self):
        self.user_a = User.objects.create_user(
            username="cliente_israel",
            password="TechStore2026!",
            first_name="Israel",
            last_name="Huaman",
            email="israel@techstore.local",
        )
        self.user_b = User.objects.create_user(
            username="cliente_demo",
            password="DemoStore2026!",
            first_name="Andrea",
            last_name="Torres",
            email="andrea@techstore.local",
        )
        self.category = Category.objects.create(
            name="Monitors & Components",
            description="High-end GPUs and monitors.",
        )
        self.gpu = Product.objects.create(
            category=self.category,
            name="NVIDIA GeForce RTX 4070 Super",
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

    def _login(self, username, password):
        res = self.client.post(
            reverse("auth-login"),
            {"username": username, "password": password},
            format="json",
        )
        return res

    def test_login_success_and_invalid_credentials(self):
        """POST /api/auth/login/ returns token + user on success and 401 on wrong password."""
        ok = self._login("cliente_israel", "TechStore2026!")
        self.assertEqual(ok.status_code, status.HTTP_200_OK)
        self.assertIn("token", ok.data)
        self.assertEqual(ok.data["user"]["username"], "cliente_israel")

        bad = self._login("cliente_israel", "WrongPass999!")
        self.assertEqual(bad.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertNotIn("token", bad.data)

    def test_orders_endpoint_requires_authentication(self):
        """GET and POST /api/orders/ reject anonymous calls with 401 Unauthorized."""
        url = reverse("order-list-create")
        self.assertEqual(self.client.get(url).status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(
            self.client.post(url, {"items": [{"product_id": self.ssd.id, "quantity": 1}]}, format="json").status_code,
            status.HTTP_401_UNAUTHORIZED,
        )

    def test_order_creation_computes_total_server_side_and_isolates_users(self):
        """Server computes order total from catalog prices and isolates orders per user."""
        token_a = self._login("cliente_israel", "TechStore2026!").data["token"]
        token_b = self._login("cliente_demo", "DemoStore2026!").data["token"]
        url = reverse("order-list-create")

        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token_a}")
        create_res = self.client.post(
            url,
            {"items": [{"product_id": self.ssd.id, "quantity": 2}]},
            format="json",
        )
        self.assertEqual(create_res.status_code, status.HTTP_201_CREATED)
        self.assertEqual(create_res.data["status"], "PENDING")
        self.assertEqual(create_res.data["total"], "339.00")
        self.ssd.refresh_from_db()
        self.assertEqual(self.ssd.stock, 3)

        # User A sees 1 order
        list_a = self.client.get(url)
        self.assertEqual(len(list_a.data), 1)

        # User B sees 0 orders (strict user isolation)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token_b}")
        list_b = self.client.get(url)
        self.assertEqual(len(list_b.data), 0)

    def test_last_unit_case_rejects_second_order_with_409(self):
        """Two consecutive orders for a product with stock=1: first succeeds (201), second fails (409)."""
        token_a = self._login("cliente_israel", "TechStore2026!").data["token"]
        token_b = self._login("cliente_demo", "DemoStore2026!").data["token"]
        url = reverse("order-list-create")

        # Order 1 takes the last unit
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token_a}")
        first = self.client.post(
            url,
            {"items": [{"product_id": self.gpu.id, "quantity": 1}]},
            format="json",
        )
        self.assertEqual(first.status_code, status.HTTP_201_CREATED)
        self.gpu.refresh_from_db()
        self.assertEqual(self.gpu.stock, 0)

        # Order 2 for the same product must be rejected with 409 Conflict
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token_b}")
        second = self.client.post(
            url,
            {"items": [{"product_id": self.gpu.id, "quantity": 1}]},
            format="json",
        )
        self.assertEqual(second.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(second.data["available"], 0)
        self.gpu.refresh_from_db()
        self.assertEqual(self.gpu.stock, 0)
        self.assertEqual(Order.objects.count(), 1)
