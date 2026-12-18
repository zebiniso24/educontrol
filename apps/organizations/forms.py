from django import forms
from .models import Organization
class OrganizationRegistrationForm(forms.ModelForm):
    class Meta:
        model = Organization
        fields = ("name", "phone", "email", "city")
        widgets = {"name": forms.TextInput(attrs={"placeholder": "Masalan, Edu Center"})}
