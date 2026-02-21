"""
7. SECURE ERROR HANDLING – generic message to client when DEBUG=False; full error logged.
"""
import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response
from django.conf import settings

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is not None and not getattr(settings, 'DEBUG', True):
        logger.exception("API error: %s – context: %s", exc, context, exc_info=True)
        return Response(
            {'detail': 'An error occurred. Please try again later.'},
            status=response.status_code,
        )
    return response
