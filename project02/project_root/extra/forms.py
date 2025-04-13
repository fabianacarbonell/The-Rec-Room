from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import AddedShow

class AddedShowForm(forms.ModelForm):
    class Meta:
        model = AddedShow
        fields = ['title', 'genre', 'episodes', 'description', 'poster']