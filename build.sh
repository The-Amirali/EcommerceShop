set -o errexit

pip install -r requirements.txt

python manage.py migrate

python manage.py createsuperuser \
    --noinput \
    --phone_number "$DJANGO_SUPERUSER_PHONE_NUMBER" \
    --full_name "$DJANGO_SUPERUSER_FULL_NAME"

python manage.py collectstatic --noinput
