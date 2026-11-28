"""Automated API tests for the e-commerce catalog endpoints."""

from decimal import Decimal

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from catalog.models import Category, Product


class CatalogApiTestCase(APITestCase):
    """Verify nested serializers, category filtering, and full CRUD on the catalog API."""

    def setUp(self):
        self.cat_laptops = Category.objects.create(
            name="Laptops & Workstations",
            description="Enterprise ultrabooks and mobile workstations.",
        )
        self.cat_peripherals = Category.objects.create(
            name="Peripherals & Audio",
            description="Keyboards, mice, and headsets.",
        )
        self.product_1 = Product.objects.create(
            category=self.cat_laptops,
            name="ZenBook Pro 14 OLED",
            description="OLED workstation laptop.",
            price=Decimal("1499.00"),
            stock=12,
        )
        self.product_2 = Product.objects.create(
            category=self.cat_peripherals,
            name="Keychron Q1 Pro",
            description="Aluminum wireless mechanical keyboard.",
            price=Decimal("199.00"),
            stock=24,
        )

    def test_product_list_includes_nested_category_in_single_request(self):
        """GET /api/catalog/products/ embeds the full category object without extra requests."""
        url = reverse("product-list")
        with self.assertNumQueries(1):
            response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

        by_name = {item["name"]: item for item in response.data}
        laptop = by_name["ZenBook Pro 14 OLED"]
        self.assertIsInstance(laptop["category"], dict)
        self.assertEqual(laptop["category"]["id"], self.cat_laptops.id)
        self.assertEqual(laptop["category"]["name"], "Laptops & Workstations")
        self.assertEqual(
            laptop["category"]["description"],
            "Enterprise ultrabooks and mobile workstations.",
        )

    def test_product_list_filters_by_category_id(self):
        """GET /api/catalog/products/?category=<id> returns only matching products."""
        url = reverse("product-list")
        response = self.client.get(url, {"category": self.cat_peripherals.id})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Keychron Q1 Pro")
        self.assertEqual(response.data[0]["category"]["id"], self.cat_peripherals.id)

    def test_create_product_returns_nested_category(self):
        """POST /api/catalog/products/ accepts category_id and returns nested category."""
        url = reverse("product-list")
        payload = {
            "name": "Logitech MX Master 3S",
            "description": "Ergonomic wireless mouse.",
            "price": "99.90",
            "stock": 30,
            "category_id": self.cat_peripherals.id,
        }
        response = self.client.post(url, payload, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "Logitech MX Master 3S")
        self.assertEqual(response.data["category"]["name"], "Peripherals & Audio")
        self.assertEqual(Product.objects.count(), 3)

    def test_update_and_delete_product(self):
        """PATCH and DELETE /api/catalog/products/<id>/ modify and remove records cleanly."""
        detail_url = reverse("product-detail", args=[self.product_1.id])

        patch_response = self.client.patch(
            detail_url,
            {"price": "1399.00", "stock": 9},
            format="json",
        )
        self.assertEqual(patch_response.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_response.data["price"], "1399.00")
        self.assertEqual(patch_response.data["stock"], 9)

        delete_response = self.client.delete(detail_url)
        self.assertEqual(delete_response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Product.objects.filter(id=self.product_1.id).exists())

    def test_create_product_rejects_negative_price(self):
        """POST /api/catalog/products/ returns 400 Bad Request for non-positive prices."""
        url = reverse("product-list")
        payload = {
            "name": "Invalid Item",
            "description": "Should fail validation.",
            "price": "-10.00",
            "stock": 5,
            "category_id": self.cat_laptops.id,
        }
        response = self.client.post(url, payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("price", response.data)

    def test_category_list_includes_product_count(self):
        """GET /api/catalog/categories/ exposes each category with its annotated product_count."""
        url = reverse("category-list")
        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(response.data[0]["product_count"], 1)
