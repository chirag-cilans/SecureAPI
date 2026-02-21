"""10. API VERSIONING - v1 routes: /api/v1/sample/"""
from django.urls import path
from .views_v1 import SampleV1View

urlpatterns = [
    path('sample/', SampleV1View.as_view(), name='sample_v1'),
]
