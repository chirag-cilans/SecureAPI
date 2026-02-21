"""
2. AUTHORIZATION DEMO - Routes.

- GET    /api/authorization/users/     - list users (authenticated)
- DELETE /api/authorization/users/<id>/ - delete user (Admin only; else 403)
"""
from django.urls import path
from . import views

urlpatterns = [
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('users/<int:pk>/', views.UserDeleteView.as_view(), name='user_delete'),
]
