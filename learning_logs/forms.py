from django import forms
from .models import Entry, Topic


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': ''}
        widgets = {
            'text': forms.TextInput(attrs={
                'placeholder': 'e.g. Django, Chess openings, Spanish verbs',
                'autofocus': True,
            }),
        }


class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}
        widgets = {
            'text': forms.Textarea(attrs={
                'cols': 80,
                'rows': 10,
                'placeholder': 'What did you learn? Write it in your own words...',
                'autofocus': True,
            }),
        }
