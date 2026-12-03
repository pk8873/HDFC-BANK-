from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [("applications", "0004_candidate_career_profile_fields")]
    operations = [
        migrations.AddField(model_name="application", name="banking_role", field=models.CharField(blank=True, choices=[("CUSTOMER_SERVICE", "Customer Service / Branch Helpdesk"), ("RELATIONSHIP", "Relationship Officer / Relationship Manager"), ("BRANCH_OPS", "Branch Operations"), ("CASH_TELLER", "Cashier / Teller (role preference only)"), ("SALES", "Banking Sales / Business Development"), ("LOAN", "Loan / Credit Processing Support"), ("BACK_OFFICE", "Back Office / Data Operations"), ("DIGITAL", "Digital Banking Support"), ("OTHER", "Other banking role")], max_length=30)),
        migrations.AddField(model_name="application", name="banking_area", field=models.CharField(blank=True, choices=[("RETAIL", "Retail Banking"), ("BRANCH", "Branch Banking"), ("CUSTOMER", "Customer Service"), ("LOANS", "Loans / Credit"), ("OPERATIONS", "Banking Operations"), ("DIGITAL", "Digital Banking"), ("SALES", "Banking Sales"), ("UNSURE", "Abhi decide nahi kiya")], max_length=20)),
        migrations.AddField(model_name="application", name="banking_exposure", field=models.CharField(blank=True, choices=[("NONE", "No prior banking experience"), ("BASIC", "Basic exposure / training"), ("WORK", "Previous banking / finance work experience")], max_length=20)),
        migrations.AddField(model_name="application", name="customer_service_experience", field=models.CharField(blank=True, choices=[("FRESHER", "Fresher / No experience"), ("UNDER_1", "1 saal se kam"), ("1_TO_3", "1–3 saal"), ("3_PLUS", "3+ saal")], max_length=20)),
        migrations.AddField(model_name="application", name="computer_skills", field=models.TextField(blank=True)),
        migrations.AddField(model_name="application", name="languages_known", field=models.CharField(blank=True, max_length=180)),
    ]
