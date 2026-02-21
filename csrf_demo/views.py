"""
9. CSRF, CSP & XSS PROTECTION DEMO

- Form-based POST endpoint; CSRF token required.
- If CSRF token missing or invalid → 403 Forbidden.
- Django's CsrfViewMiddleware enforces this for session-authenticated requests.
"""

from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.csrf import csrf_protect
from django.middleware.csrf import get_token


@ensure_csrf_cookie
@require_http_methods(["GET"])
def get_csrf_token(request):
    """Return CSRF token for client to send with POST. Demo: GET /api/csrf-demo/token/"""
    return JsonResponse({"csrfToken": get_token(request)})


@csrf_protect
@require_http_methods(["POST"])
def submit_with_csrf(request):
    """
    Accepts POST only with valid CSRF token (e.g. in header X-CSRFToken or body csrfmiddlewaretoken).
    Missing/invalid token → 403 Forbidden.
    """
    return JsonResponse(
        {
            "success": True,
            "message": "CSRF validation passed. Request accepted.",
        }
    )
