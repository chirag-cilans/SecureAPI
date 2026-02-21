"""
1. AUTHENTICATION DEMO (Who are you?)

- Registration API: create user.
- Login API: returns JWT access + refresh tokens (SimpleJWT).
- Profile API: protected; no token → 401 Unauthorized.
"""
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model

from .serializers import RegisterSerializer, ProfileSerializer

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    """User registration - public endpoint."""
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = RegisterSerializer


class ProfileView(generics.RetrieveAPIView):
    """
    Protected profile: requires valid JWT.
    If no token or invalid token → 401 Unauthorized.
    """
    permission_classes = [IsAuthenticated]
    serializer_class = ProfileSerializer

    def get_object(self):
        return self.request.user
