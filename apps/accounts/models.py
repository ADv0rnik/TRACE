from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def role_name(self):
        if self.is_superuser:
            return UserRole.Role.MANAGER
        try:
            return self.role_profile.role
        except UserRole.DoesNotExist:
            return None

    def has_role(self, role):
        if role == UserRole.Role.MANAGER and self.is_superuser:
            return True
        return self.role_name == role

    @property
    def is_manager(self):
        return self.has_role(UserRole.Role.MANAGER)

    @property
    def role_display(self):
        return dict(UserRole.Role.choices).get(self.role_name, "Not assigned")


class UserRole(models.Model):
    class Role(models.TextChoices):
        ENGINEER = "engineer", "Engineer"
        MANAGER = "manager", "Manager"

    user = models.OneToOneField(
        "accounts.User",
        on_delete=models.CASCADE,
        related_name="role_profile",
    )
    role = models.CharField(max_length=16, choices=Role.choices)

    def __str__(self):
        return f"{self.user.username}: {self.get_role_display()}"
