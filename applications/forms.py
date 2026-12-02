from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):
    consent = forms.BooleanField(
        label="I have read the privacy notice and agree to this independent service's terms.",
        required=True,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )

    class Meta:
        model = Application
        fields = ["full_name", "email", "phone", "purpose", "message"]
        labels = {
            "full_name": "Full name",
            "email": "Email address",
            "phone": "Mobile number",
            "purpose": "Service required",
            "message": "Additional information (optional)",
        }
        help_texts = {
            "phone": "Enter a contact number where you can be reached.",
            "purpose": "Briefly describe the independent form assistance you need.",
            "message": "Do not include passwords, OTPs, PINs or sensitive banking details.",
        }
        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control", "placeholder": "Enter your full name",
                "autocomplete": "name", "maxlength": "120",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control", "placeholder": "name@example.com",
                "autocomplete": "email",
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-control", "placeholder": "10-digit mobile number",
                "autocomplete": "tel", "inputmode": "tel", "maxlength": "15",
            }),
            "purpose": forms.TextInput(attrs={
                "class": "form-control", "placeholder": "What assistance do you need?",
                "maxlength": "160",
            }),
            "message": forms.Textarea(attrs={
                "class": "form-control", "rows": 4,
                "placeholder": "Add relevant details (optional)",
            }),
        }
