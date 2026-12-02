from django import forms
from .models import Application
class ApplicationForm(forms.ModelForm):
    consent=forms.BooleanField(label="I have read the privacy notice and agree to this independent service's terms.")
    class Meta:
        model=Application
        fields=["full_name","email","phone","purpose","message"]
        widgets={"message":forms.Textarea(attrs={"rows":3})}
