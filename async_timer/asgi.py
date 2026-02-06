"""ASGI config for async_timer project."""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "async_timer.settings")

application = get_asgi_application()
