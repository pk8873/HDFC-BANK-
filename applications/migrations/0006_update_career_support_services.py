from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("applications", "0005_banking_candidate_profile_fields"),
    ]

    operations = [
        migrations.AlterField(
            model_name="application",
            name="purpose",
            field=models.CharField(
                choices=[
                    ("CAREER_PROFILE", "Career profile banana / Career profile record"),
                    ("RESUME_REVIEW", "Resume check karwana / Resume review"),
                    ("CAREER_GUIDANCE", "Career guidance lena / Career guidance"),
                    ("RESUME_INTERVIEW", "Resume review + interview preparation / ₹500 optional independent service"),
                ],
                max_length=160,
            ),
        ),
    ]
