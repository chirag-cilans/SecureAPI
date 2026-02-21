"""Profile at /api/profile/ - protected by JWT (401 if no token)."""
from django.urls import path
from .views import ProfileView

urlpatterns = [
    path('', ProfileView.as_view(), name='profile'),
]
