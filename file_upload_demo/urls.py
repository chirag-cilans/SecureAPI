"""
5. SECURE FILE UPLOAD DEMO - Routes.

- GET  /api/files/ - list uploads
- POST /api/files/ - upload PDF only (max 2MB); reject .exe etc.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.FileUploadCreateList.as_view(), name='file_upload'),
]
