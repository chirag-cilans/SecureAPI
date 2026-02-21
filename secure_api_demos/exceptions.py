"""
7. SECURE ERROR HANDLING DEMO

- In production we return a generic message to the client.
- Full error details are logged server-side for debugging.
- Prevents leaking stack traces, SQL, or internal paths to attackers.
"""

import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """Call DRF default handler first, then mask details when not DEBUG."""
    from django.conf import settings
    response = exception_handler(exc, context)
    if response is not None and not getattr(settings, 'DEBUG', True):
        # Production: return generic message; log full error internally
        logger.exception(
            "API error: %s - context: %s",
            str(exc),
            context,
            exc_info=True,
        )
        return Response(
            {'detail': 'An error occurred. Please try again later.'},
            status=response.status_code,
        )
    return response
