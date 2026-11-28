"""Team production hardening module (Task 5b): HTTPS, secure cookies, HSTS, and hosts."""
from django.core.exceptions import ImproperlyConfigured

ONE_YEAR_SECONDS = 31536000


def production_settings(env):
    """Build validated Django production security settings from the environment mapping."""
    secret_key = str(env.get("DJANGO_SECRET_KEY", "")).strip()
    if len(secret_key) < 32 or secret_key.startswith("dev-"):
        raise ImproperlyConfigured(
            "DJANGO_SECRET_KEY must be at least 32 characters long and must not start with 'dev-'."
        )

    raw_hosts = str(env.get("DJANGO_ALLOWED_HOSTS", "")).strip()
    allowed_hosts = [host.strip() for host in raw_hosts.split(",") if host.strip()]
    if not allowed_hosts or "*" in allowed_hosts:
        raise ImproperlyConfigured(
            "DJANGO_ALLOWED_HOSTS must list explicit hostnames and cannot be empty or contain '*'."
        )

    return {
        "SECRET_KEY": secret_key,
        "DEBUG": False,
        "ALLOWED_HOSTS": allowed_hosts,
        "SECURE_SSL_REDIRECT": True,
        "SESSION_COOKIE_SECURE": True,
        "CSRF_COOKIE_SECURE": True,
        "SECURE_HSTS_SECONDS": ONE_YEAR_SECONDS,
        "SECURE_CONTENT_TYPE_NOSNIFF": True,
        "SECURE_PROXY_SSL_HEADER": ("HTTP_X_FORWARDED_PROTO", "https"),
    }
