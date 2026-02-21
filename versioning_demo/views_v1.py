"""
10. API LIFECYCLE / VERSIONING DEMO

- v1: simple response format.
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny


class SampleV1View(APIView):
    """GET /api/v1/sample/ - version 1 response format."""
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            'version': 'v1',
            'message': 'This is API version 1.',
            'data': {'count': 1},
        })
