web: python manage.py migrate --noinput && python manage.py collectstatic --noinput && python manage.py upload_media && gunicorn planteer.wsgi --bind 0.0.0.0:$PORT --workers 2
