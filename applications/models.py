import uuid
from django.db import models


class Application(models.Model):
    SERVICE_CHOICES = [
        ("CAREER_PROFILE", "Career profile banana / Career profile record"),
        ("RESUME_REVIEW", "Resume check karwana / Resume review"),
        ("CAREER_GUIDANCE", "Career guidance lena / Career guidance"),
    ]
    QUALIFICATION_CHOICES = [
        ("12TH", "12th pass"),
        ("DIPLOMA", "Diploma"),
        ("GRADUATE", "Graduate"),
        ("POSTGRADUATE", "Postgraduate"),
        ("OTHER", "Other"),
    ]
    EXPERIENCE_CHOICES = [
        ("FRESHER", "Fresher / No experience"),
        ("UNDER_1", "1 saal se kam"),
        ("1_TO_3", "1–3 saal"),
        ("3_PLUS", "3+ saal"),
    ]

    application_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    qualification = models.CharField(max_length=20, choices=QUALIFICATION_CHOICES, blank=True)
    specialization = models.CharField(max_length=120, blank=True)
    graduation_year = models.CharField(max_length=4, blank=True)
    experience = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, blank=True)
    preferred_role = models.CharField(max_length=120, blank=True)
    preferred_location = models.CharField(max_length=120, blank=True)
    skills = models.TextField(blank=True)
    purpose = models.CharField(max_length=160, choices=SERVICE_CHOICES)
    message = models.TextField(blank=True)
    candidate_photo = models.ImageField(upload_to="candidate_photos/", blank=True, null=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.application_id} - {self.full_name}"
