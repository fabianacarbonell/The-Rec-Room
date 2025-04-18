from django import forms
from .models import AddedShow

class AddedShowForm(forms.ModelForm):
    class Meta:
        model = AddedShow
        fields = ['title', 'genre', 'episodes', 'description', 'poster']