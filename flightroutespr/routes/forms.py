from django import forms
from routes.models import Airport

class AirportRouteForm(forms.ModelForm):
    class Meta:
        model = Airport
        fields = ['name', 'parent', 'position', 'duration']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Airport Name'}),
            'parent': forms.Select(),
            'position': forms.Select(),
            'duration': forms.NumberInput(attrs={'placeholder': 'Duration in km'}),
        }
