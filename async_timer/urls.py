"""async_timer URL Configuration."""

from django.contrib import admin
from django.urls import path

import d2 as views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", views.async_view),
    path("sync/", views.sync_view),
]
