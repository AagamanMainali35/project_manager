import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project_management.settings")
django.setup()

from apps.users.models import Permission, Role

admin_perm_instance = Permission.objects.all()
role, _ = Role.objects.get_or_create(
    name="admin",
    defaults={
        "name": "admin",
    },
)
role.perm.set(admin_perm_instance)
