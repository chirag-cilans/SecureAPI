"""
URL configuration for SecureAPI project.
All demo apps are mounted under /api/.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication_demo.urls')),
    path('api/profile/', include('authentication_demo.profile_urls')),
    path('api/authorization/', include('authorization_demo.urls')),
    path('api/rate-limit/', include('rate_limit_demo.urls')),
    path('api/validation/', include('validation_demo.urls')),
    path('api/files/', include('file_upload_demo.urls')),
    path('api/csrf-demo/', include('csrf_demo.urls')),
    path('api/v1/', include('versioning_demo.urls_v1')),
    path('api/v2/', include('versioning_demo.urls_v2')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
