"""
2. AUTHORIZATION DEMO (RBAC) - What can you do?

Roles: Admin, User. Only Admin can delete users.
"""
from django.db import models
from django.conf import settings

ROLE_CHOICES = [('admin', 'Admin'), ('user', 'User')]


class UserRole(models.Model):
    """Links a user to a role for RBAC demo."""
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='demo_role',
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')

    class Meta:
        verbose_name = 'User Role (RBAC demo)'

    def __str__(self):
        return f'{self.user.username} ({self.role})'
