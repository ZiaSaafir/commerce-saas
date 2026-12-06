from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer


class TenantTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom JWT serializer that:
      1. Verifies the logging-in staff user belongs to request.tenant.
      2. Embeds role, tenant_id, and branch_id into the JWT claims.
    """
    def validate(self, attrs):
        data = super().validate(attrs)
        request = self.context.get("request")
        tenant = getattr(request, "tenant", None)

        if self.user.role != "SUPER_ADMIN":
            if not tenant or self.user.tenant_id != tenant.id:
                raise serializers.ValidationError(
                    "This account does not belong to this shop."
                )

        data["user"] = {
            "id": str(self.user.id),
            "username": self.user.username,
            "role": self.user.role,
            "tenant_id": str(self.user.tenant_id) if self.user.tenant_id else None,
            "branch_id": str(self.user.assigned_branch_id) if self.user.assigned_branch_id else None,
        }
        return data

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["role"] = user.role
        token["tenant_id"] = str(user.tenant_id) if user.tenant_id else None
        token["branch_id"] = str(user.assigned_branch_id) if user.assigned_branch_id else None
        return token
