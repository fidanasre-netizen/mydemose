from django import forms
from .models import Service

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        exclude = ["provider"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Service title"}),
            "description": forms.Textarea(attrs={"class": "form-control", "placeholder": "Service details"}),
            "service_charge": forms.NumberInput(attrs={"class": "form-control", "placeholder": "Charge"}),
            "photo": forms.FileInput(attrs={"class": "form-control"}),
        }

