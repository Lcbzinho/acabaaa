"""WSGI config for async_timer project."""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "async_timer.settings")

application = get_wsgi_application()
