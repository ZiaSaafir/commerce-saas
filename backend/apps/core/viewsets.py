from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from .permissions import IsTenantStaff


class TenantScopedViewSet(viewsets.ModelViewSet):
    """
    Base ViewSet for all tenant-isolated resources.
    1. Automatically scopes get_queryset() to request.tenant.
    2. Automatically injects tenant=request.tenant on perform_create().
    """
    permission_classes = [IsTenantStaff]

    def get_queryset(self):
        qs = super().get_queryset()
        if not getattr(self.request, "tenant", None):
            raise PermissionDenied("Tenant context is missing.")
        return qs.filter(tenant=self.request.tenant)

    def perform_create(self, serializer):
        if not getattr(self.request, "tenant", None):
            raise PermissionDenied("Tenant context is missing.")
        serializer.save(tenant=self.request.tenant)
