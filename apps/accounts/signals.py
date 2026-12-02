from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User, UserRole


@receiver(post_save, sender=User)
def create_default_role(sender, instance, created, **kwargs):
    if created:
        role = UserRole.Role.MANAGER if instance.is_superuser else UserRole.Role.ENGINEER
        UserRole.objects.get_or_create(user=instance, defaults={"role": role})
