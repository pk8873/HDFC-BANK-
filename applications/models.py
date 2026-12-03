import uuid
from django.db import models


class Application(models.Model):
    SERVICE_CHOICES = [
        ("CAREER_PROFILE", "Career profile banana / Career profile record"),
        ("RESUME_REVIEW", "Resume check karwana / Resume review"),
        ("CAREER_GUIDANCE", "Career guidance lena / Career guidance"),
        ("RESUME_INTERVIEW", "Resume review + interview preparation / ₹500 optional independent service"),
    ]
    QUALIFICATION_CHOICES = [
        ("12TH", "12th pass"), ("DIPLOMA", "Diploma"), ("GRADUATE", "Graduate"),
        ("POSTGRADUATE", "Postgraduate"), ("OTHER", "Other"),
    ]
    EXPERIENCE_CHOICES = [
        ("FRESHER", "Fresher / No experience"), ("UNDER_1", "1 saal se kam"),
        ("1_TO_3", "1–3 saal"), ("3_PLUS", "3+ saal"),
    ]
    BANKING_ROLE_CHOICES = [
        ("CUSTOMER_SERVICE", "Customer Service / Branch Helpdesk"),
        ("RELATIONSHIP", "Relationship Officer / Relationship Manager"),
        ("BRANCH_OPS", "Branch Operations"),
        ("CASH_TELLER", "Cashier / Teller (role preference only)"),
        ("SALES", "Banking Sales / Business Development"),
        ("LOAN", "Loan / Credit Processing Support"),
        ("BACK_OFFICE", "Back Office / Data Operations"),
        ("DIGITAL", "Digital Banking Support"),
        ("OTHER", "Other banking role"),
    ]
    BANKING_AREA_CHOICES = [
        ("RETAIL", "Retail Banking"), ("BRANCH", "Branch Banking"),
        ("CUSTOMER", "Customer Service"), ("LOANS", "Loans / Credit"),
        ("OPERATIONS", "Banking Operations"), ("DIGITAL", "Digital Banking"),
        ("SALES", "Banking Sales"), ("UNSURE", "Abhi decide nahi kiya"),
    ]
    EXPOSURE_CHOICES = [
        ("NONE", "No prior banking experience"), ("BASIC", "Basic exposure / training"),
        ("WORK", "Previous banking / finance work experience"),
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
    banking_role = models.CharField(max_length=30, choices=BANKING_ROLE_CHOICES, blank=True)
    banking_area = models.CharField(max_length=20, choices=BANKING_AREA_CHOICES, blank=True)
    banking_exposure = models.CharField(max_length=20, choices=EXPOSURE_CHOICES, blank=True)
    customer_service_experience = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, blank=True)
    computer_skills = models.TextField(blank=True)
    languages_known = models.CharField(max_length=180, blank=True)
    purpose = models.CharField(max_length=160, choices=SERVICE_CHOICES)
    message = models.TextField(blank=True)
    candidate_photo = models.ImageField(upload_to="candidate_photos/", blank=True, null=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.application_id} - {self.full_name}"
