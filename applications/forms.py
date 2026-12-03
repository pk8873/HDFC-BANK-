from io import BytesIO
from datetime import date

from django import forms
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image, ImageOps, UnidentifiedImageError

from .models import Application


class ApplicationForm(forms.ModelForm):
    consent = forms.BooleanField(
        label="Main samajhta/samajhti hoon ki FormSaathi independent career-support service hai, kisi bank/employer ka official job form nahi.",
        required=True,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )

    class Meta:
        model = Application
        fields = [
            "full_name", "email", "phone", "qualification", "specialization",
            "graduation_year", "experience", "banking_role", "banking_area",
            "banking_exposure", "customer_service_experience", "computer_skills",
            "languages_known", "preferred_location", "skills", "purpose",
            "message", "candidate_photo", "resume",
        ]
        labels = {
            "full_name": "Poora naam / Full name",
            "email": "Email address",
            "phone": "Mobile number",
            "qualification": "Highest qualification",
            "specialization": "Course / Stream / Specialization",
            "graduation_year": "Passing year (optional)",
            "experience": "Total work experience",
            "banking_role": "Preferred banking role",
            "banking_area": "Banking sector mein interest area",
            "banking_exposure": "Banking / finance ka previous exposure",
            "customer_service_experience": "Customer service experience",
            "computer_skills": "Computer / digital skills",
            "languages_known": "Languages you can communicate in",
            "preferred_location": "Preferred work location",
            "skills": "Other relevant skills (optional)",
            "purpose": "FormSaathi se kaunsi support service chahiye?",
            "message": "Additional career information (optional)",
            "candidate_photo": "Profile photo (optional)",
            "resume": "Resume / CV (optional)",
        }
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Example: Rahul Kumar", "autocomplete": "name", "autocapitalize": "words"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "name@example.com", "autocomplete": "email", "inputmode": "email"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "10 digit mobile number", "autocomplete": "tel", "inputmode": "numeric", "maxlength": "10", "pattern": "[0-9]{10}"}),
            "qualification": forms.Select(attrs={"class": "form-select"}, choices=[("", "Qualification select karein")] + list(Application.QUALIFICATION_CHOICES)),
            "specialization": forms.TextInput(attrs={"class": "form-control", "placeholder": "Example: B.Com, BCA, MBA, Finance"}),
            "graduation_year": forms.TextInput(attrs={"class": "form-control", "placeholder": "Example: 2026", "inputmode": "numeric", "maxlength": "4"}),
            "experience": forms.Select(attrs={"class": "form-select"}, choices=[("", "Experience select karein")] + list(Application.EXPERIENCE_CHOICES)),
            "banking_role": forms.Select(attrs={"class": "form-select"}, choices=[("", "Banking role choose karein")] + list(Application.BANKING_ROLE_CHOICES)),
            "banking_area": forms.Select(attrs={"class": "form-select"}, choices=[("", "Interest area choose karein")] + list(Application.BANKING_AREA_CHOICES)),
            "banking_exposure": forms.Select(attrs={"class": "form-select"}, choices=[("", "Select karein")] + list(Application.EXPOSURE_CHOICES)),
            "customer_service_experience": forms.Select(attrs={"class": "form-select"}, choices=[("", "Select karein")] + list(Application.EXPERIENCE_CHOICES)),
            "computer_skills": forms.Textarea(attrs={"class": "form-control", "rows": 2, "placeholder": "Example: MS Excel, Word, email, online forms, basic computer"}),
            "languages_known": forms.TextInput(attrs={"class": "form-control", "placeholder": "Example: Hindi, English, Maithili"}),
            "preferred_location": forms.TextInput(attrs={"class": "form-control", "placeholder": "Example: Patna, Muzaffarpur, Vaishali"}),
            "skills": forms.Textarea(attrs={"class": "form-control", "rows": 2, "placeholder": "Example: communication, teamwork, problem solving"}),
            "purpose": forms.Select(attrs={"class": "form-select"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Career goals ya relevant details (optional)"}),
            "candidate_photo": forms.ClearableFileInput(attrs={"class": "form-control", "accept": "image/jpeg,image/png"}),
            "resume": forms.ClearableFileInput(attrs={"class": "form-control", "accept": "application/pdf,.pdf"}),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError("Please sahi 10 digit mobile number enter karein.")
        return phone

    def clean_graduation_year(self):
        year = self.cleaned_data.get("graduation_year", "").strip()
        if year and (not year.isdigit() or len(year) != 4 or int(year) < 1950 or int(year) > date.today().year + 8):
            raise forms.ValidationError("Please valid 4-digit passing year enter karein.")
        return year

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
            image = ImageOps.fit(image, (600, 800), method=Image.Resampling.LANCZOS, centering=(0.5, 0.42))
            output = BytesIO()
            image.save(output, format="JPEG", quality=88, optimize=True)
            return SimpleUploadedFile("candidate-photo.jpg", output.getvalue(), content_type="image/jpeg")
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
