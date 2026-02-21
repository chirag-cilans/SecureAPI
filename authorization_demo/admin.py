"""Assign Admin/User roles via Django admin for RBAC demo."""
from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import UserRole

User = get_user_model()


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)
