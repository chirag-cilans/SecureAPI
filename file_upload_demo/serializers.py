"""
5. SECURE FILE UPLOAD DEMO

- Only allow PDF (content type + extension).
- Max file size 2MB.
- Reject .exe and other dangerous types.
"""
import os
from rest_framework import serializers
from .models import UploadedFile

ALLOWED_EXTENSIONS = {'.pdf'}
ALLOWED_CONTENT_TYPES = {'application/pdf'}
MAX_SIZE_BYTES = 2 * 1024 * 1024  # 2MB
BLOCKED_EXTENSIONS = {'.exe', '.bat', '.cmd', '.sh', '.dll', '.scr'}


class FileUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadedFile
        fields = ('id', 'file', 'name', 'uploaded_at')
        read_only_fields = ('name', 'uploaded_at')

    def validate_file(self, value):
        ext = os.path.splitext(value.name)[1].lower()
        if ext in BLOCKED_EXTENSIONS:
            raise serializers.ValidationError(
                f'File type "{ext}" is not allowed for security reasons.'
            )
        if ext not in ALLOWED_EXTENSIONS:
            raise serializers.ValidationError(
                'Only PDF files are allowed.'
            )
        if value.size > MAX_SIZE_BYTES:
            raise serializers.ValidationError(
                f'File size must not exceed 2 MB (got {value.size} bytes).'
            )
        content_type = getattr(value, 'content_type', None)
        if content_type and content_type not in ALLOWED_CONTENT_TYPES:
            raise serializers.ValidationError(
                'File must be a PDF (application/pdf).'
            )
        return value
