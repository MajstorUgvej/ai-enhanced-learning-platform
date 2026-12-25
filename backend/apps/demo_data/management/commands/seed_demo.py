from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from apps.demo_data.users import ADMIN_EMAIL, seed_users


class Command(BaseCommand):
    help = "Adds the sample data that is missing. Never changes existing data."

    def handle(self, *args, **options):
        if not settings.ALLOW_DEMO_SEED:
            raise CommandError("Sample data is not allowed here (ALLOW_DEMO_SEED is off).")
        if not settings.DEMO_ADMIN_PASSWORD:
            raise CommandError("Set DEMO_ADMIN_PASSWORD first (locally: in .env).")

        # All or nothing
        with transaction.atomic():
            created = seed_users(settings.DEMO_ADMIN_PASSWORD)

        self.stdout.write(self.style.SUCCESS(f"Users added: {created}"))
        self.stdout.write(f"Admin login: {ADMIN_EMAIL}")
