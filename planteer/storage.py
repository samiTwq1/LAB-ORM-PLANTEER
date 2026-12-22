"""Storage for the uploaded files (plant images, flags).

Supabase Storage accepts only English letters, numbers and a few symbols in a file's name
in the bucket. Our images have Arabic names (e.g. images/نعناع.jpg), so each other
character is written as its code in the bucket name (images/x0646x0639...jpg).
The database keeps the original name, and the image link always points to the right file.
"""
import string

from storages.backends.s3 import S3Storage

SAFE_CHARACTERS = set(string.ascii_letters + string.digits + "/_-.()")


def bucket_key(name: str) -> str:
    return "".join(c if c in SAFE_CHARACTERS else f"x{ord(c):04x}" for c in name)


class MediaStorage(S3Storage):
    def _normalize_name(self, name):
        return super()._normalize_name(bucket_key(name))
