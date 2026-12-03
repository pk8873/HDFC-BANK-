from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("applications", "0003_hinglish_service_labels"),
    ]

    operations = [
        migrations.AddField(model_name="application", name="qualification", field=models.CharField(blank=True, choices=[("12TH", "12th pass"), ("DIPLOMA", "Diploma"), ("GRADUATE", "Graduate"), ("POSTGRADUATE", "Postgraduate"), ("OTHER", "Other")], max_length=20)),
        migrations.AddField(model_name="application", name="specialization", field=models.CharField(blank=True, max_length=120)),
        migrations.AddField(model_name="application", name="graduation_year", field=models.CharField(blank=True, max_length=4)),
        migrations.AddField(model_name="application", name="experience", field=models.CharField(blank=True, choices=[("FRESHER", "Fresher / No experience"), ("UNDER_1", "1 saal se kam"), ("1_TO_3", "1–3 saal"), ("3_PLUS", "3+ saal")], max_length=20)),
        migrations.AddField(model_name="application", name="preferred_role", field=models.CharField(blank=True, max_length=120)),
        migrations.AddField(model_name="application", name="preferred_location", field=models.CharField(blank=True, max_length=120)),
        migrations.AddField(model_name="application", name="skills", field=models.TextField(blank=True)),
    ]
