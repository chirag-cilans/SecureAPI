"""
3. RATE LIMITING DEMO - Prevent brute force / abuse.

Limit login to 5 requests per minute per IP.
After limit → 429 Too Many Requests.
"""
from rest_framework.throttling import SimpleRateThrottle


class LoginRateThrottle(SimpleRateThrottle):
    """5 requests per minute for login endpoint."""
    scope = 'login'
    rate = '5/minute'

    def get_cache_key(self, request, view):
        if request.user and request.user.is_authenticated:
            return None
        return self.get_ident(request)
