from core.models import Base
from django.contrib.auth.models import AbstractUser, BaseUserManager, Permission
from django.db import models


class Member(AbstractUser, Base):
    role = models.ForeignKey("Role", on_delete=models.CASCADE)


class Role(Base):
    role_name = models.CharField(max_length=25, unique=True)
    perm = models.ManyToManyField(Permission)

    def __str__(self):
        return self.role_name
