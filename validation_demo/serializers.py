"""
4. INPUT VALIDATION & SANITIZATION DEMO

- Age must be integer (and reasonable range).
- Email must be valid format.
- Reject invalid input with proper error messages (DRF serializer validation).
"""
from rest_framework import serializers
from .models import UserData


class UserDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserData
        fields = ('id', 'name', 'age', 'email')

    def validate_age(self, value):
        if not isinstance(value, int):
            raise serializers.ValidationError('Age must be an integer.')
        if value < 1 or value > 150:
            raise serializers.ValidationError('Age must be between 1 and 150.')
        return value

    def validate_email(self, value):
        # DRF's EmailField already validates format; we ensure it's present
        if not value or not value.strip():
            raise serializers.ValidationError('Email is required and must be valid.')
        return value.strip().lower()
