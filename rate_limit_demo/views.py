"""
3. RATE LIMITING & ABUSE DETECTION DEMO

- Login endpoint limited to 5 requests per minute (per IP).
- After limit → 429 Too Many Requests.
"""
from rest_framework_simplejwt.views import TokenObtainPairView
from .throttles import LoginRateThrottle


class ThrottledLoginView(TokenObtainPairView):
    """JWT login with rate limit: 5/minute. Returns 429 when exceeded."""
    throttle_classes = [LoginRateThrottle]
