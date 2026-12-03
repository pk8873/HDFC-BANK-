from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("applications", "0002_candidate_files_and_remove_payments"),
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
                ],
                max_length=160,
            ),
        ),
    ]
