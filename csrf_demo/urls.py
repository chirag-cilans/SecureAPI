"""
9. CSRF PROTECTION DEMO - Routes.

- GET  /api/csrf-demo/token/   - get CSRF token (set cookie)
- POST /api/csrf-demo/submit/  - submit with CSRF; missing/invalid → 403
"""
from django.urls import path
from . import views

urlpatterns = [
    path('token/', views.get_csrf_token),
    path('submit/', views.submit_with_csrf),
]
