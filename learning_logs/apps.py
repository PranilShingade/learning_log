"""App configuration for the learning_logs app."""

from django.apps import AppConfig


class LearningLogsConfig(AppConfig):
    """Settings Django uses when it loads the learning_logs app.

    The app is switched on by listing 'learning_logs' in INSTALLED_APPS
    in ll_project/settings.py.
    """

    # Use 64-bit integer primary keys for this app's models.
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'learning_logs'
