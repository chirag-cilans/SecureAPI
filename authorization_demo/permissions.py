"""
2. AUTHORIZATION DEMO - Custom permission classes.

Only Admin can delete users; normal user gets 403 Forbidden.
"""
from rest_framework import permissions


class IsAdminRole(permissions.BasePermission):
    """
    Only users with role 'admin' can perform the action.
    Used for delete; normal user gets 403 Forbidden.
    """
    message = 'Only Admin can perform this action.'

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        role_obj = getattr(request.user, 'demo_role', None)
        return getattr(role_obj, 'role', None) == 'admin'
