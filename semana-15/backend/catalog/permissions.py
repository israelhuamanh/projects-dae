"""Custom DRF permissions differentiating public catalog reads from staff-only writes."""

from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsStaffOrReadOnly(BasePermission):
    """Allow anyone to read catalog items; require is_staff for POST/PUT/PATCH/DELETE."""

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)
