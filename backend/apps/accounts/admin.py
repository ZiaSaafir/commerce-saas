from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("username", "email", "tenant", "role", "assigned_branch", "is_staff")
    list_filter = ("role", "tenant", "is_staff")
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Multi-Tenant & Role", {"fields": ("tenant", "assigned_branch", "role", "phone")}),
    )
