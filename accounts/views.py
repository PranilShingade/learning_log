"""
Views for the accounts app.

Logging in and out are handled by Django's built-in views (see
accounts/urls.py), so the only custom view needed here is registration.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm


def register(request):
    """Create a new user account and log the user in.

    GET shows a blank registration form. POST validates it: the username
    must be unique, the two passwords must match, and the password must
    pass the validators in AUTH_PASSWORD_VALIDATORS (settings.py). On
    success the new user is logged in straight away and sent to the home
    page.

    Args:
        request: The incoming ``HttpRequest``.

    Returns:
        HttpResponse: The registration page, or a redirect to the home page
        after a successful sign-up.
    """
    if request.method != 'POST':
        # Display blank registration form.
        form = UserCreationForm()
    else:
        # Process completed form.
        form = UserCreationForm(data=request.POST)

        if form.is_valid():
            # save() creates the User and stores the password securely
            # hashed, never as plain text.
            new_user = form.save()
            # Log the user in so they don't have to type their details
            # again, then redirect to the home page.
            login(request, new_user)
            return redirect('learning_logs:index')

    # Display a blank form, or the submitted form with its errors.
    context = {'form': form}
    return render(request, 'registration/register.html', context)
