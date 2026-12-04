"""App configuration for the accounts app."""

from django.apps import AppConfig


class AccountsConfig(AppConfig):
    """Settings Django uses when it loads the accounts app.

    The app holds the registration view and the login/register templates.
    It is switched on by listing 'accounts' in INSTALLED_APPS in
    ll_project/settings.py.
    """

    # Use 64-bit integer primary keys for this app's models.
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
