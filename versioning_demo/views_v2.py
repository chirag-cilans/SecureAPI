"""
10. API VERSIONING DEMO

- v2: extended response format (backward-compatible evolution example).
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny


class SampleV2View(APIView):
    """GET /api/v2/sample/ - version 2 with extra fields."""
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            'version': 'v2',
            'message': 'This is API version 2.',
            'data': {'count': 1, 'extra': 'v2 field'},
            'deprecation': None,  # in real life: "v1 will be removed on 2026-12-01"
        })
