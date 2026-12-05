from django.db import models
from core.models import TimeStampedModel, TenantAwareModel


class Tenant(TimeStampedModel):
    class PlanTier(models.TextChoices):
        STARTER = "STARTER", "Starter (Online Storefront)"
        GROWTH = "GROWTH", "Growth (Multi-Branch + POS)"
        ENTERPRISE = "ENTERPRISE", "Enterprise"

    name = models.CharField(max_length=150, help_text="e.g., Farman Electronics")
    slug = models.SlugField(max_length=80, unique=True, help_text="Subdomain: farman.myplatform.pk")
    custom_domain = models.CharField(
        max_length=255,
        unique=True,
        null=True,
        blank=True,
        db_index=True,
        help_text="e.g., farmanelectronics.com",
    )
    whatsapp_number = models.CharField(
        max_length=20,
        help_text="International format without +, e.g., 923001234567",
    )
    logo_url = models.URLField(blank=True, null=True)
    primary_color = models.CharField(max_length=7, default="#0F172A")
    market_location = models.CharField(
        max_length=150,
        blank=True,
        help_text="e.g., G.B. Plaza, Karkhano Market, Peshawar",
    )

    jazzcash_title = models.CharField(max_length=100, blank=True)
    jazzcash_number = models.CharField(max_length=20, blank=True)
    easypaisa_title = models.CharField(max_length=100, blank=True)
    easypaisa_number = models.CharField(max_length=20, blank=True)
    bank_details = models.TextField(blank=True)

    plan = models.CharField(max_length=20, choices=PlanTier.choices, default=PlanTier.STARTER)
    is_active = models.BooleanField(default=True, db_index=True)

    def __str__(self):
        return f"{self.name} ({self.slug})"


class Branch(TenantAwareModel):
    name = models.CharField(max_length=120)
    code = models.CharField(max_length=20, help_text="Short receipt code, e.g., KKH-01")
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    is_default_online_fulfillment = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ("tenant", "code")
        verbose_name_plural = "Branches"

    def __str__(self):
        return f"{self.tenant.name} — {self.name}"
