"""Seed two test store customers for Lab 14 authentication and order testing."""

import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

User = get_user_model()


class Command(BaseCommand):
    """Create two non-staff customer accounts for testing TokenAuthentication and orders."""

    help = "Seeds two test customer users for Lab 14."

    def handle(self, *args, **options):
        users_spec = [
            (
                os.environ.get("STORE_USER_1", "cliente_israel"),
                os.environ.get("STORE_PASS_1", "TechStore2026!"),
                "Israel",
                "Huaman",
                "israel.huaman@techstore.local",
            ),
            (
                os.environ.get("STORE_USER_2", "cliente_demo"),
                os.environ.get("STORE_PASS_2", "DemoStore2026!"),
                "Andrea",
                "Torres",
                "andrea.torres@techstore.local",
            ),
        ]

        for username, password, first_name, last_name, email in users_spec:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "first_name": first_name,
                    "last_name": last_name,
                    "email": email,
                },
            )
            user.set_password(password)
            user.save()
            action = "Created" if created else "Updated"
            self.stdout.write(self.style.SUCCESS(f"{action} customer user: {username}"))
