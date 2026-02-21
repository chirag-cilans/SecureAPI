"""10. API VERSIONING - v2 routes: /api/v2/sample/"""
from django.urls import path
from .views_v2 import SampleV2View

urlpatterns = [
    path('sample/', SampleV2View.as_view(), name='sample_v2'),
]
