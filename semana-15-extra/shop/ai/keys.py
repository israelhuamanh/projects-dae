"""Team secrets module (Task 5a): read payment API key strictly from environment."""
import os

from django.core.exceptions import ImproperlyConfigured


def payment_key():
    """Return PAYMENT_API_KEY from environment or raise ImproperlyConfigured if missing/placeholder."""
    value = os.environ.get("PAYMENT_API_KEY", "").strip()
    if not value or "CHANGE-ME" in value.upper():
        raise ImproperlyConfigured(
            "PAYMENT_API_KEY is missing or still has a placeholder value. "
            "Set a valid secret in your local .env file (never commit .env)."
        )
    return value
