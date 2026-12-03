import uuid
from django.db import models


class Application(models.Model):
    SERVICE_CHOICES = [
        ("CAREER_PROFILE", "Career profile banana / Career profile record"),
        ("RESUME_REVIEW", "Resume check karwana / Resume review"),
        ("CAREER_GUIDANCE", "Career guidance lena / Career guidance"),
    ]

    application_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    purpose = models.CharField(max_length=160, choices=SERVICE_CHOICES)
    message = models.TextField(blank=True)
    candidate_photo = models.ImageField(upload_to="candidate_photos/", blank=True, null=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.application_id} - {self.full_name}"
