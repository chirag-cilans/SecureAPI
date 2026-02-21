"""
1. AUTHENTICATION DEMO - Routes.

- POST /api/auth/register/ - register
- POST /api/auth/login/   - obtain JWT (access + refresh)
- GET  /api/profile/       - protected; requires Authorization: Bearer <access_token>
"""

from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from . import views

urlpatterns = [
    path("register/", views.RegisterView.as_view(), name="auth_register"),
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("profile/", views.ProfileView.as_view(), name="profile"),
]
