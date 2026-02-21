"""
5. SECURE FILE UPLOAD DEMO

- Upload file: only PDF, max 2MB; reject .exe etc.
- Files stored in media folder.
"""
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import UploadedFile
from .serializers import FileUploadSerializer


class FileUploadCreateList(generics.ListCreateAPIView):
    """Upload PDF only (max 2MB). Rejects other types with 400."""
    queryset = UploadedFile.objects.all().order_by('-uploaded_at')
    serializer_class = FileUploadSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        instance = serializer.save()
        if instance.file and not instance.name:
            instance.name = instance.file.name
            instance.save(update_fields=['name'])
