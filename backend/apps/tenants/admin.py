from django.contrib import admin
from .models import Tenant, Branch


@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "custom_domain", "whatsapp_number", "plan", "is_active")
    search_fields = ("name", "slug", "custom_domain")


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "tenant", "is_default_online_fulfillment", "is_active")
    list_filter = ("tenant", "is_active")
