from rest_framework.permissions import BasePermission


class IsTenantStaff(BasePermission):
    """
    Allows access only to authenticated staff members belonging to the
    active request.tenant (or Platform Super Admins).
    """
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.role == "SUPER_ADMIN":
            return True
        return request.tenant is not None and user.tenant_id == request.tenant.id


class IsShopOwnerOrManager(BasePermission):
    """
    Restricts product creation, pricing edits, and order cancellations
    to SHOP_OWNER or BRANCH_MANAGER roles.
    """
    ALLOWED_ROLES = ("SUPER_ADMIN", "SHOP_OWNER", "BRANCH_MANAGER")

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        if user.role == "SUPER_ADMIN":
            return True
        return (
            request.tenant is not None
            and user.tenant_id == request.tenant.id
            and user.role in self.ALLOWED_ROLES
        )
