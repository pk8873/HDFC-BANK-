import uuid
from django.db import models
class Application(models.Model):
    STATUS=[("PENDING","Pending payment"),("PAID","Paid"),("REVIEW","Under review")]
    application_id=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
    full_name=models.CharField(max_length=120)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    purpose=models.CharField(max_length=160)
    message=models.TextField(blank=True)
    fee_paise=models.PositiveIntegerField(default=50000)
    payment_status=models.CharField(max_length=10,choices=STATUS,default="PENDING")
    payment_order_id=models.CharField(max_length=100,blank=True)
    payment_id=models.CharField(max_length=100,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.application_id} - {self.full_name}"
