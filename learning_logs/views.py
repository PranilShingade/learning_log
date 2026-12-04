"""
Views for the learning_logs app.

Each view receives an HTTP request, does any database work it needs and
returns a response (usually a rendered template or a redirect).

Pages that show or change a user's data are protected in two ways:

1. ``@login_required`` sends anonymous visitors to the login page
   (``LOGIN_URL`` in settings.py) and brings them back afterwards.
2. ``check_topic_owner()`` makes sure the topic belongs to the logged-in
   user. If it doesn't, we raise a 404 so other users can't even tell
   whether the topic exists.

Forms follow the standard Django pattern:

* GET request  -> show an empty (or pre-filled) form.
* POST request -> validate the submitted data; save and redirect if it is
  valid, otherwise show the form again with error messages.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import Http404

from .models import Topic, Entry
from .forms import TopicForm, EntryForm


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def check_topic_owner(topic, user):
    """Make sure a topic belongs to the given user.

    Args:
        topic: The ``Topic`` instance being accessed.
        user: The user making the request (``request.user``).

    Raises:
        Http404: If the topic is owned by someone else. A 404 is used
            instead of a 403 so we don't reveal that the topic exists.
    """
    if topic.owner != user:
        raise Http404


# ---------------------------------------------------------------------------
# Public pages
# ---------------------------------------------------------------------------

def index(request):
    """Show the home page.

    This page is public, so it has no ``@login_required``. The template
    itself shows different buttons for logged-in and anonymous visitors.

    Args:
        request: The incoming ``HttpRequest``.

    Returns:
        HttpResponse: The rendered home page.
    """
    return render(request, 'learning_logs/index.html')


# ---------------------------------------------------------------------------
# Topics
# ---------------------------------------------------------------------------

@login_required
def topics(request):
    """List all topics that belong to the logged-in user.

    Topics are shown oldest first, in the order they were created.

    Args:
        request: The incoming ``HttpRequest``.

    Returns:
        HttpResponse: The rendered topics page.
    """
    # Only fetch this user's topics - never everybody's.
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'topics': topics}
    return render(request, 'learning_logs/topics.html', context)


@login_required
def topic(request, topic_id):
    """Show a single topic and all of its entries.

    Args:
        request: The incoming ``HttpRequest``.
        topic_id: Primary key of the topic, taken from the URL.

    Returns:
        HttpResponse: The rendered topic page.

    Raises:
        Http404: If the topic doesn't exist or belongs to another user.
    """
    # get_object_or_404 returns a clean 404 page instead of crashing
    # when someone types an id that doesn't exist.
    topic = get_object_or_404(Topic, id=topic_id)
    check_topic_owner(topic, request.user)

    # The minus sign means "newest first".
    entries = topic.entry_set.order_by('-date_added')
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)


@login_required
def new_topic(request):
    """Create a new topic for the logged-in user.

    GET shows a blank form. POST validates it, sets the owner to the
    current user, saves the topic and redirects to the topics list.

    Args:
        request: The incoming ``HttpRequest``.

    Returns:
        HttpResponse: The form page, or a redirect after a successful save.
    """
    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = TopicForm()
    else:
        # POST data submitted; process data.
        form = TopicForm(data=request.POST)

        if form.is_valid():
            # commit=False builds the Topic object without saving it yet,
            # so we can fill in the owner (which isn't a form field) first.
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            return redirect('learning_logs:topics')

    # Display a blank form, or the submitted form with its errors.
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)


@login_required
def delete_topic(request, topic_id):
    """Ask for confirmation, then delete a topic and all of its entries.

    GET shows a confirmation page. Only a POST (the "Yes, delete" button)
    actually deletes anything, so following a link can never delete data.

    Args:
        request: The incoming ``HttpRequest``.
        topic_id: Primary key of the topic to delete, taken from the URL.

    Returns:
        HttpResponse: The confirmation page, or a redirect to the topics
        list after deleting.

    Raises:
        Http404: If the topic doesn't exist or belongs to another user.
    """
    topic = get_object_or_404(Topic, id=topic_id)
    check_topic_owner(topic, request.user)

    if request.method == 'POST':
        # Entry.topic uses on_delete=CASCADE, so deleting the topic also
        # deletes every entry that belongs to it.
        topic.delete()
        return redirect('learning_logs:topics')

    # Show how many entries will be lost, so the user knows what they're
    # about to delete.
    context = {'topic': topic, 'entry_count': topic.entry_set.count()}
    return render(request, 'learning_logs/delete_topic.html', context)


# ---------------------------------------------------------------------------
# Entries
# ---------------------------------------------------------------------------

@login_required
def new_entry(request, topic_id):
    """Add a new entry to one of the user's topics.

    Args:
        request: The incoming ``HttpRequest``.
        topic_id: Primary key of the topic the entry belongs to.

    Returns:
        HttpResponse: The form page, or a redirect to the topic page after
        a successful save.

    Raises:
        Http404: If the topic doesn't exist or belongs to another user.
    """
    topic = get_object_or_404(Topic, id=topic_id)
    # Without this check, any logged-in user could add entries to someone
    # else's topic just by changing the id in the URL.
    check_topic_owner(topic, request.user)

    if request.method != 'POST':
        # No data submitted; create a blank form.
        form = EntryForm()
    else:
        # POST data submitted; process data.
        form = EntryForm(data=request.POST)

        if form.is_valid():
            # Attach the entry to its topic before saving.
            new_entry = form.save(commit=False)
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)

    # Display a blank form, or the submitted form with its errors.
    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)


@login_required
def edit_entry(request, entry_id):
    """Edit an existing entry.

    GET shows the form pre-filled with the entry's current text. POST
    saves the changes and returns to the topic page.

    Args:
        request: The incoming ``HttpRequest``.
        entry_id: Primary key of the entry to edit, taken from the URL.

    Returns:
        HttpResponse: The form page, or a redirect to the topic page after
        a successful save.

    Raises:
        Http404: If the entry doesn't exist or its topic belongs to another
        user.
    """
    entry = get_object_or_404(Entry, id=entry_id)
    topic = entry.topic
    # Ownership is checked through the entry's topic.
    check_topic_owner(topic, request.user)

    if request.method != 'POST':
        # Initial request; pre-fill form with the current entry.
        form = EntryForm(instance=entry)
    else:
        # POST data submitted; passing instance=entry updates the existing
        # row instead of creating a new one.
        form = EntryForm(instance=entry, data=request.POST)

        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)


@login_required
def delete_entry(request, entry_id):
    """Ask for confirmation, then delete a single entry.

    Works like ``delete_topic``: GET shows a confirmation page with a
    preview of the entry, and only a POST deletes it.

    Args:
        request: The incoming ``HttpRequest``.
        entry_id: Primary key of the entry to delete, taken from the URL.

    Returns:
        HttpResponse: The confirmation page, or a redirect to the topic page
        after deleting.

    Raises:
        Http404: If the entry doesn't exist or its topic belongs to another
        user.
    """
    entry = get_object_or_404(Entry, id=entry_id)
    topic = entry.topic
    check_topic_owner(topic, request.user)

    if request.method == 'POST':
        entry.delete()
        return redirect('learning_logs:topic', topic_id=topic.id)

    context = {'entry': entry, 'topic': topic}
    return render(request, 'learning_logs/delete_entry.html', context)
