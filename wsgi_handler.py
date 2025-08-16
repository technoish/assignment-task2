import os
import django
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'email_service.settings')
django.setup()

application = get_wsgi_application()

def handler(event, context):
    import serverless_wsgi
    return serverless_wsgi.handle_request(application, event, context)