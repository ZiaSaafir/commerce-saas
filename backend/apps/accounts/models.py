from django.contrib.auth.models import AbstractUser
from django.db import models
from core.models import TimeStampedModel


class User(AbstractUser, TimeStampedModel):
    class Role(models.TextChoices):
        SUPER_ADMIN = "SUPER_ADMIN", "Platform Super Admin"
        SHOP_OWNER = "SHOP_OWNER", "Shop Owner"
        BRANCH_MANAGER = "BRANCH_MANAGER", "Branch Manager"
        POS_CASHIER = "POS_CASHIER", "POS Cashier"

    tenant = models.ForeignKey(
        "tenants.Tenant",
        on_delete=models.CASCADE,
        related_name="staff",
        null=True,
        blank=True,
        help_text="Null only for Platform Super Admins.",
    )
    assigned_branch = models.ForeignKey(
        "tenants.Branch",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="staff",
    )
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.SHOP_OWNER)
    phone = models.CharField(max_length=20, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=["tenant", "role"]),
        ]

    def __str__(self):
        tenant_slug = self.tenant.slug if self.tenant else "PLATFORM"
        return f"{self.username} [{self.role} @ {tenant_slug}]"
