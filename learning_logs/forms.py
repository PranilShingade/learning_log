"""
Forms for creating and editing topics and entries.

Both forms are ModelForms: Django builds the form fields automatically from
the model, validates the input, and can save it straight to the database
with ``form.save()``.
"""

from django import forms
from .models import Entry, Topic


class TopicForm(forms.ModelForm):
    """Form for creating a new topic.

    Only the topic's name is entered by the user. The owner and date are
    filled in by the view and the model, not by the form.
    """

    class Meta:
        """Tell Django which model and fields this form is built from."""

        model = Topic
        fields = ['text']

        # An empty label hides the "Text:" label. The page heading and the
        # placeholder already explain what to type.
        labels = {'text': ''}

        widgets = {
            'text': forms.TextInput(attrs={
                # Grey hint text shown inside the empty box.
                'placeholder': 'e.g. Django, Chess openings, Spanish verbs',
                # Put the cursor in the box as soon as the page loads.
                'autofocus': True,
            }),
        }


class EntryForm(forms.ModelForm):
    """Form for writing a new entry or editing an existing one.

    The topic is attached by the view, so only the text is shown here.
    """

    class Meta:
        """Tell Django which model and fields this form is built from."""

        model = Entry
        fields = ['text']
        labels = {'text': ''}

        widgets = {
            # A Textarea gives a large multi-line box instead of a single
            # line, which suits longer notes.
            'text': forms.Textarea(attrs={
                'cols': 80,
                'rows': 10,
                'placeholder': 'What did you learn? Write it in your own words...',
                'autofocus': True,
            }),
        }
