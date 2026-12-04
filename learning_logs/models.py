"""
Database models for the learning_logs app.

The data structure is simple:

    User (Django's built-in model)
     └── Topic   (one user has many topics)
          └── Entry   (one topic has many entries)

After changing anything in this file, run:

    python manage.py makemigrations
    python manage.py migrate
"""

from django.db import models
from django.contrib.auth.models import User


class Topic(models.Model):
    """A topic the user is learning about, e.g. "Django" or "Chess".

    Attributes:
        text: The topic's name (up to 200 characters).
        date_added: When the topic was created. Set automatically.
        owner: The user this topic belongs to. Only the owner can view,
            edit or delete it.
    """

    text = models.CharField(max_length=200)

    # auto_now_add fills in the current date and time when the row is first
    # created, and never changes it afterwards.
    date_added = models.DateTimeField(auto_now_add=True)

    # CASCADE: if a user account is deleted, their topics are deleted too.
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """Return the topic's name.

        Django uses this wherever it needs to show a topic as text, for
        example in the admin site or with ``{{ topic }}`` in a template.
        """
        return self.text


class Entry(models.Model):
    """Something specific the user learned about a topic.

    Attributes:
        topic: The topic this entry belongs to.
        text: The entry itself. A TextField has no length limit.
        date_added: When the entry was written. Set automatically.
    """

    # CASCADE: deleting a topic also deletes all of its entries.
    # Django also adds a reverse lookup, so topic.entry_set returns all of
    # a topic's entries.
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        """Extra options for the Entry model."""

        # Without this the admin site would say "Entrys".
        verbose_name_plural = 'entries'

    def __str__(self):
        """Return the first 50 characters of the entry, followed by '...'.

        Keeps long entries readable in the admin site and in the shell.
        """
        return f"{self.text[:50]}..."
