"""
4. INPUT VALIDATION DEMO - Routes.

- GET  /api/validation/data/ - list submissions
- POST /api/validation/data/ - submit (name, age, email); invalid → 400 + error message
"""
from django.urls import path
from . import views

urlpatterns = [
    path('data/', views.UserDataCreateList.as_view(), name='validation_data'),
]
