"""
5. SECURE FILE STORAGE DEMO

- Only allow PDF; max 2MB; reject .exe and other types.
- Store in media folder (outside public webroot in production).
"""
from django.db import models


class UploadedFile(models.Model):
    """Stores allowed PDF uploads only."""
    file = models.FileField(upload_to='uploads/%Y/%m/')
    name = models.CharField(max_length=255, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
