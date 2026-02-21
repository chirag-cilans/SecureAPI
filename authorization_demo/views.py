"""
2. AUTHORIZATION DEMO (RBAC)

- List users: any authenticated user.
- Delete user: only Admin; normal user → 403 Forbidden.
Uses custom permission class IsAdminRole.
"""
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model

from .serializers import UserListSerializer
from .permissions import IsAdminRole

User = get_user_model()


class UserListView(generics.ListAPIView):
    """List users - any authenticated user."""
    queryset = User.objects.all().order_by('id')
    serializer_class = UserListSerializer
    permission_classes = [IsAuthenticated]


class UserDeleteView(generics.DestroyAPIView):
    """
    Delete user - only Admin.
    Normal user gets 403 Forbidden (custom permission IsAdminRole).
    """
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated, IsAdminRole]
