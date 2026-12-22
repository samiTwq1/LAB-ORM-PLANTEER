"""python manage.py release
Runs on the live server before the site starts (railway.json / Procfile): migrate, collectstatic, and, the first time
only, the sample data. The sample data is added when SEED_ON_DEPLOY=True and the database has no movies yet, so a
redeploy never adds it twice. The demo accounts need DEMO_USERS_PASSWORD and DEMO_ADMIN_PASSWORD in the variables.
"""
import os

from django.core.management import call_command
from django.core.management.base import BaseCommand

from movies.models import Movie


class Command(BaseCommand):
    help = "Prepare the live server: migrate, collectstatic, and the sample data on the first deploy."

    def handle(self, *args, **options):
        call_command("migrate", interactive=False)
        call_command("collectstatic", interactive=False, verbosity=0)
        self.stdout.write("Static files collected.")

        if os.environ.get("SEED_ON_DEPLOY", "").strip().lower() not in ("1", "true", "yes", "on"):
            return
        if Movie.objects.exists():
            self.stdout.write("Sample data: the database already has movies, nothing added.")
            return
        # The site starts even if the sample data fails (for example the images are not on the cloud storage yet)
        try:
            call_command("seed_movies")
            if os.environ.get("DEMO_USERS_PASSWORD") and os.environ.get("DEMO_ADMIN_PASSWORD"):
                call_command("create_demo_users")
            else:
                self.stdout.write("Demo accounts skipped: set DEMO_USERS_PASSWORD and DEMO_ADMIN_PASSWORD.")
        except Exception as error:  # noqa: BLE001 (a failed seed must not stop the site)
            self.stderr.write(self.style.WARNING(f"Sample data not added: {error}"))
