import uuid
from django.db import migrations, models
class Migration(migrations.Migration):
    initial=True
    dependencies=[]
    operations=[migrations.CreateModel(name="Application",fields=[
      ("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),
      ("application_id",models.UUIDField(default=uuid.uuid4,editable=False,unique=True)),
      ("full_name",models.CharField(max_length=120)),("email",models.EmailField(max_length=254)),
      ("phone",models.CharField(max_length=15)),("purpose",models.CharField(max_length=160)),
      ("message",models.TextField(blank=True)),("fee_paise",models.PositiveIntegerField(default=50000)),
      ("payment_status",models.CharField(choices=[("PENDING","Pending payment"),("PAID","Paid"),("REVIEW","Under review")],default="PENDING",max_length=10)),
      ("payment_order_id",models.CharField(blank=True,max_length=100)),("payment_id",models.CharField(blank=True,max_length=100)),
      ("created_at",models.DateTimeField(auto_now_add=True)),
    ])]
