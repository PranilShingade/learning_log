"""
URL patterns for the accounts app.

These are included from ll_project/urls.py under 'accounts/', so
'register/' here becomes http://127.0.0.1:8000/accounts/register/.
"""

from django.urls import path, include
from . import views

# The namespace used in names like 'accounts:login'.
app_name = 'accounts'

urlpatterns = [
    # Django's built-in auth URLs. This adds login/, logout/ and the
    # password change/reset pages. The login page uses our own template at
    # accounts/templates/registration/login.html.
    path('', include('django.contrib.auth.urls')),

    # Registration page (our own view in accounts/views.py).
    path('register/', views.register, name='register'),
]
