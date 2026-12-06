from rest_framework import serializers
from .models import Tenant


class PublicStorefrontSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tenant
        fields = [
            "id",
            "name",
            "slug",
            "whatsapp_number",
            "logo_url",
            "primary_color",
            "market_location",
            "jazzcash_title",
            "jazzcash_number",
            "easypaisa_title",
            "easypaisa_number",
            "bank_details",
        ]
