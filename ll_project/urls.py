"""
Root URL configuration for the Learning Log project.

Django checks the patterns below from top to bottom for every request and
hands the request to the first one that matches. Each app keeps its own
detailed URLs in its own urls.py, which is plugged in here with include().

    /admin/...     -> Django's admin site
    /accounts/...  -> accounts/urls.py   (register, log in, log out)
    /...           -> learning_logs/urls.py (home, topics, entries)

Docs: https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),

    # Keep this last: '' matches the start of every URL, so the more
    # specific prefixes above need to be checked first.
    path('', include('learning_logs.urls')),
]
