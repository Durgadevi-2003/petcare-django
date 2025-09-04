from django import forms
from .models import Pet

class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ["name", "species", "breed", "sex", "birth_date", "photo"]
        widgets = {
            "birth_date": forms.DateInput(attrs={"type": "date"}),
        }
