import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'college_system.settings')
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

if not User.objects.filter(username='admin').exists():
    user = User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    user.is_admin = True
    user.save()
    print("Superuser created.")
else:
    print("Superuser already exists.")
