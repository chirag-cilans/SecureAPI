import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'secure_api_demos.settings')
application = get_wsgi_application()
