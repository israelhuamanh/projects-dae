"""Django AppConfig for the orders and authentication app."""

from django.apps import AppConfig


class OrdersConfig(AppConfig):
    """Configuration for the e-commerce orders app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "orders"
    verbose_name = "E-Commerce Orders"
