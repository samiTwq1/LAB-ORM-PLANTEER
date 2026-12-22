"""python manage.py upload_media

Copies the files of the media folder (the plant images and flags already in the project)
to the cloud bucket. A file that is already in the bucket is skipped, so running it again is safe.
"""
from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.files.storage import default_storage
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Upload the media folder to the cloud storage (django-storages)."

    def handle(self, *args, **options):
        if not settings.USE_CLOUD_STORAGE:
            self.stdout.write("Cloud storage is off (no AWS_STORAGE_BUCKET_NAME): nothing to upload.")
            return

        media_root = Path(settings.MEDIA_ROOT)
        uploaded = skipped = 0
        for path in sorted(media_root.rglob("*")):
            if not path.is_file() or path.name.startswith("."):
                continue
            name = path.relative_to(media_root).as_posix()  # e.g. images/rose.jpg (same name as in the database)
            if default_storage.exists(name):
                skipped += 1
                continue
            with path.open("rb") as f:
                default_storage.save(name, File(f))
            uploaded += 1
            self.stdout.write(f"  uploaded {name}")

        self.stdout.write(self.style.SUCCESS(f"Done: {uploaded} uploaded, {skipped} already in the bucket."))
