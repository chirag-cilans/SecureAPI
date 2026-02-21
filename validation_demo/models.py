"""
4. INPUT VALIDATION DEMO - Store validated user data.
"""
from django.db import models


class UserData(models.Model):
    """Submitted data: name, age, email - all validated by serializer."""
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField()
    created = models.DateTimeField(auto_now_add=True)
