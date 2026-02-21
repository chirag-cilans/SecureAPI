"""
4. INPUT VALIDATION DEMO

- Submit user data (name, age, email).
- Invalid input → 400 with clear error messages (serializer validation).
"""
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import UserData
from .serializers import UserDataSerializer


class UserDataCreateList(generics.ListCreateAPIView):
    """Create or list validated user data. Rejects invalid age/email with 400."""
    queryset = UserData.objects.all().order_by('-created')
    serializer_class = UserDataSerializer
    permission_classes = [AllowAny]
