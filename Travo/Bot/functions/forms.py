from django import forms
from django.contrib.auth import password_validation

from .models import infotable


class RegistrationForm(forms.ModelForm):
    password = forms.CharField(max_length=128, strip=False, widget=forms.PasswordInput)

    class Meta:
        model = infotable
        fields = ("fullname", "email", "mobile", "password")

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if infotable.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email

    def clean_password(self):
        password = self.cleaned_data["password"]
        password_validation.validate_password(password)
        return password
