set -o errexit

pip install -r requirements.txt

python manage.py migrate

# python manage.py createsuperuser \
#     --noinput \
#     --phone_number "$DJANGO_SUPERUSER_PHONE_NUMBER" \
#     --full_name "$DJANGO_SUPERUSER_FULL_NAME"

python manage.py shell -c "
from Accounts.models import User
from django.contrib.auth import get_user_model

User = get_user_model()

if not User.objects.filter(phone_number='$DJANGO_SUPERUSER_PHONE_NUMBER').exists():
    User.objects.create_superuser(
        phone_number='$DJANGO_SUPERUSER_PHONE_NUMBER',
        email='$DJANGO_SUPERUSER_EMAIL',
        full_name='$DJANGO_SUPERUSER_FULL_NAME',
        password='$DJANGO_SUPERUSER_PASSWORD'
    )
"

python manage.py collectstatic --noinput
