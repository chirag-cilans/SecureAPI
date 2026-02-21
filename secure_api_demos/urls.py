"""
URL configuration for secure_api_demos.

10. API VERSIONING DEMO: Routes under /api/v1/ and /api/v2/ show versioning.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    # 1. Authentication demo - JWT login, register; profile at /api/profile/
    path('api/auth/', include('authentication_demo.urls')),
    path('api/profile/', include('authentication_demo.profile_urls')),
    # 2. Authorization demo - RBAC (Admin vs User)
    path('api/authorization/', include('authorization_demo.urls')),
    # 3. Rate limiting demo - throttled login
    path('api/rate-limit/', include('rate_limit_demo.urls')),
    # 4. Input validation demo
    path('api/validation/', include('validation_demo.urls')),
    # 5. Secure file upload demo
    path('api/files/', include('file_upload_demo.urls')),
    # 9. CSRF demo - form POST with CSRF token
    path('api/csrf-demo/', include('csrf_demo.urls')),
    # 10. API versioning demo
    path('api/v1/', include('versioning_demo.urls_v1')),
    path('api/v2/', include('versioning_demo.urls_v2')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
