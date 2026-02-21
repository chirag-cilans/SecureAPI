"""
3. RATE LIMITING DEMO - Routes.

- POST /api/rate-limit/login/ - obtain JWT; throttled to 5/minute → 429 if exceeded
"""
from django.urls import path
from .views import ThrottledLoginView

urlpatterns = [
    path('login/', ThrottledLoginView.as_view(), name='rate_limit_login'),
]
