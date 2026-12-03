from io import BytesIO

from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image, ImageOps, UnidentifiedImageError

from .models import Application


class ApplicationForm(forms.ModelForm):
    consent = forms.BooleanField(
        label="Main samajhta/samajhti hoon ki FormSaathi independent service hai, kisi employer ka official job form nahi.",
        required=True,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )

    class Meta:
        model = Application
        fields = ["full_name", "email", "phone", "purpose", "message", "candidate_photo", "resume"]
        labels = {
            "full_name": "Poora naam / Full name",
            "email": "Email address",
            "phone": "Mobile number",
            "purpose": "Aapko kis service ki zaroorat hai?",
            "message": "Extra information (optional)",
            "candidate_photo": "Candidate photo (optional)",
            "resume": "Resume / CV (optional)",
        }
        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control", "placeholder": "Example: Rahul Kumar",
                "autocomplete": "name", "autocapitalize": "words",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control", "placeholder": "name@example.com",
                "autocomplete": "email", "inputmode": "email",
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-control", "placeholder": "10 digit mobile number",
                "autocomplete": "tel", "inputmode": "numeric", "maxlength": "10",
                "pattern": "[0-9]{10}",
            }),
            "purpose": forms.Select(attrs={"class": "form-select"}),
            "message": forms.Textarea(attrs={
                "class": "form-control", "rows": 4,
                "placeholder": "Yahan sirf zaroori information likhein (optional)",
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
            raise forms.ValidationError("Please sahi 10 digit mobile number enter karein.")
        return phone

    def clean_candidate_photo(self):
        photo = self.cleaned_data.get("candidate_photo")
        if not photo:
            return photo
        if photo.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Photo 2 MB se chhoti honi chahiye.")
        try:
            image = Image.open(photo)
            if image.format not in ("JPEG", "PNG"):
                raise forms.ValidationError("Please original JPG ya PNG image upload karein.")
            image = ImageOps.exif_transpose(image).convert("RGB")
            # Standard portrait frame: 3:4 ratio, 600 x 800 pixels.
            # ImageOps.fit resizes and center-crops consistently for the site and PDF.
            image = ImageOps.fit(
                image, (600, 800), method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.42),
            )
            output = BytesIO()
            image.save(output, format="JPEG", quality=88, optimize=True)
            resized = SimpleUploadedFile(
                "candidate-photo.jpg",
                output.getvalue(),
                content_type="image/jpeg",
            )
            return resized
        except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
            raise forms.ValidationError("Photo file open nahi ho rahi. Please doosri JPG/PNG image choose karein.")
        finally:
            photo.seek(0)

    def clean_resume(self):
        resume = self.cleaned_data.get("resume")
        if resume:
            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError("Resume 5 MB se chhota hona chahiye.")
            if not resume.name.lower().endswith(".pdf"):
                raise forms.ValidationError("Please sirf PDF Resume upload karein.")
            if resume.read(4) != b"%PDF":
                raise forms.ValidationError("Yeh valid PDF file nahi lag rahi.")
            resume.seek(0)
        return resume
