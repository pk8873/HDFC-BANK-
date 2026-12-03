from django import forms
from PIL import Image, UnidentifiedImageError

from .models import Application


class ApplicationForm(forms.ModelForm):
    consent = forms.BooleanField(
        label="I understand this is an independent FormSaathi service and not an employer application.",
        required=True,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )

    class Meta:
        model = Application
        fields = ["full_name", "email", "phone", "purpose", "message", "candidate_photo", "resume"]
        labels = {
            "full_name": "पूरा नाम / Full name",
            "email": "ईमेल पता / Email address",
            "phone": "मोबाइल नंबर / Mobile number",
            "purpose": "आपको किस सेवा की आवश्यकता है? / Service required",
            "message": "अतिरिक्त जानकारी / Additional information (optional)",
            "candidate_photo": "पासपोर्ट साइज फोटो / Candidate photo (optional)",
            "resume": "Resume / CV (optional)",
        }
        help_texts = {
            "full_name": "अपना पूरा नाम लिखें। उदाहरण: Rahul Kumar",
            "email": "अपना चालू ईमेल पता लिखें। उदाहरण: name@example.com",
            "phone": "भारत का 10 अंकों का मोबाइल नंबर लिखें।",
            "purpose": "यह FormSaathi की स्वतंत्र सेवा का अनुरोध है, किसी बैंक में नौकरी का आवेदन नहीं।",
            "message": "यह वैकल्पिक है। पासवर्ड, OTP, PIN, Aadhaar या बैंक की गोपनीय जानकारी न लिखें।",
            "candidate_photo": "JPG या PNG, अधिकतम 2 MB. अपलोड की गई फोटो PDF receipt में दिखाई देगी।",
            "resume": "केवल PDF, अधिकतम 5 MB.",
        }
        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control", "placeholder": "उदाहरण: Rahul Kumar",
                "autocomplete": "name", "autocapitalize": "words",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control", "placeholder": "name@example.com",
                "autocomplete": "email", "inputmode": "email",
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-control", "placeholder": "10 अंकों का मोबाइल नंबर",
                "autocomplete": "tel", "inputmode": "numeric", "maxlength": "10",
                "pattern": "[0-9]{10}",
            }),
            "purpose": forms.Select(attrs={"class": "form-select"}),
            "message": forms.Textarea(attrs={
                "class": "form-control", "rows": 4,
                "placeholder": "यहाँ केवल जरूरी जानकारी लिखें (वैकल्पिक)",
            }),
            "candidate_photo": forms.ClearableFileInput(attrs={
                "class": "form-control", "accept": "image/jpeg,image/png",
            }),
            "resume": forms.ClearableFileInput(attrs={
                "class": "form-control", "accept": "application/pdf,.pdf",
            }),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError("कृपया सही 10 अंकों का मोबाइल नंबर लिखें।")
        return phone

    def clean_candidate_photo(self):
        photo = self.cleaned_data.get("candidate_photo")
        if not photo:
            return photo
        if photo.size > 2 * 1024 * 1024:
            raise forms.ValidationError("फोटो का आकार 2 MB से कम होना चाहिए।")
        if photo.content_type not in ("image/jpeg", "image/png"):
            raise forms.ValidationError("कृपया JPG या PNG फोटो अपलोड करें।")
        try:
            image = Image.open(photo)
            if image.format not in ("JPEG", "PNG"):
                raise forms.ValidationError("कृपया असली JPG या PNG इमेज अपलोड करें।")
            image.verify()
        except (UnidentifiedImageError, OSError, ValueError):
            raise forms.ValidationError("यह फोटो फाइल खुल नहीं रही है। कृपया दूसरी JPG/PNG फोटो चुनें।")
        finally:
            photo.seek(0)
        return photo

    def clean_resume(self):
        resume = self.cleaned_data.get("resume")
        if resume:
            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError("Resume का आकार 5 MB से कम होना चाहिए।")
            if not resume.name.lower().endswith(".pdf"):
                raise forms.ValidationError("कृपया केवल PDF Resume अपलोड करें।")
            if resume.read(4) != b"%PDF":
                raise forms.ValidationError("यह वैध PDF फाइल नहीं लगती।")
            resume.seek(0)
        return resume
