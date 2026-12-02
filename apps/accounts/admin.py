from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, UserRole


@admin.register(User)
class TraceUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("TRACE", {"fields": ("created_at",)}),)
    readonly_fields = ("created_at",)
    list_display = (*UserAdmin.list_display, "created_at")

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        UserRole.objects.get_or_create(
            user=obj,
            defaults={
                "role": UserRole.Role.MANAGER if obj.is_superuser else UserRole.Role.ENGINEER
            },
        )


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ("user", "role")
    list_filter = ("role",)
    search_fields = ("user__username", "user__email")

    def has_delete_permission(self, request, obj=None):
        return False
