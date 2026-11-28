"""Django application configuration for the e-commerce catalog."""

from django.apps import AppConfig


class CatalogConfig(AppConfig):
    """Configuration for the catalog app."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "catalog"
    verbose_name = "E-Commerce Catalog"
