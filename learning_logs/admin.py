"""
Admin site configuration for the learning_logs app.

Registering a model here makes it appear at /admin/, where a superuser
(create one with ``python manage.py createsuperuser``) can browse, edit and
delete every user's topics and entries.
"""

from django.contrib import admin

from .models import Topic, Entry

# Show both models in the admin site with Django's default layout.
admin.site.register(Topic)
admin.site.register(Entry)
