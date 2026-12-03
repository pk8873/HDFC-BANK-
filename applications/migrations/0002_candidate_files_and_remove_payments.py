from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("applications", "0001_initial")]

    operations = [
        migrations.RemoveField(model_name="application", name="fee_paise"),
        migrations.RemoveField(model_name="application", name="payment_status"),
        migrations.RemoveField(model_name="application", name="payment_order_id"),
        migrations.RemoveField(model_name="application", name="payment_id"),
        migrations.AddField(
            model_name="application",
            name="candidate_photo",
            field=models.ImageField(blank=True, null=True, upload_to="candidate_photos/"),
        ),
        migrations.AddField(
            model_name="application",
            name="resume",
            field=models.FileField(blank=True, null=True, upload_to="resumes/"),
        ),
    ]
