from django.http import JsonResponse
from tenants.models import Tenant


class TenantMiddleware:
    PLATFORM_EXEMPT_PREFIXES = ("/admin/", "/api/v1/platform/",'/media/')

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.tenant = None

        if any(request.path.startswith(prefix) for prefix in self.PLATFORM_EXEMPT_PREFIXES):
            return self.get_response(request)

        raw_host = request.headers.get("X-Tenant-Host") or request.get_host()
        hostname = raw_host.split(":")[0].lower().strip()

        tenant = self._resolve_tenant(hostname)
        if tenant is None:
            return JsonResponse(
                {"detail": f"Storefront not found or inactive for host '{hostname}'."},
                status=404,
            )

        request.tenant = tenant
        return self.get_response(request)

    def _resolve_tenant(self, hostname: str):
        tenant = Tenant.objects.filter(custom_domain=hostname, is_active=True).first()
        if tenant:
            return tenant

        parts = hostname.split(".")
        if len(parts) >= 2 and parts[0] not in ("www", "api", "localhost", "127"):
            subdomain_slug = parts[0]
            return Tenant.objects.filter(slug=subdomain_slug, is_active=True).first()

        return None
