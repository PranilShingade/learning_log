"""
URL patterns for the learning_logs app.

These are included from ll_project/urls.py at the site root (''), so
'topics/' here becomes http://127.0.0.1:8000/topics/.

Each pattern has a ``name``. Templates and views refer to URLs by that
name, e.g. ``{% url 'learning_logs:topic' topic.id %}`` or
``redirect('learning_logs:topics')``, so the actual paths can change later
without breaking any links.

``<int:topic_id>`` captures a whole number from the URL and passes it to
the view as the ``topic_id`` argument.
"""

from django.urls import path
from . import views

# The namespace used in names like 'learning_logs:index'.
app_name = 'learning_logs'

urlpatterns = [
    # Home page.
    path('', views.index, name='index'),

    # Page that shows all of the user's topics.
    path('topics/', views.topics, name='topics'),

    # Detail page for a single topic and its entries.
    path('topics/<int:topic_id>/', views.topic, name='topic'),

    # Page for adding a new topic.
    path('new_topic/', views.new_topic, name='new_topic'),

    # Page for adding a new entry to a topic.
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),

    # Page for editing an entry.
    path('edit_entry/<int:entry_id>/', views.edit_entry, name='edit_entry'),

    # Page for deleting a topic (asks for confirmation first).
    path('delete_topic/<int:topic_id>/', views.delete_topic, name='delete_topic'),

    # Page for deleting an entry (asks for confirmation first).
    path('delete_entry/<int:entry_id>/', views.delete_entry, name='delete_entry'),
]
