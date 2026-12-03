# FormSaathi — Independent Candidate Profile Support

A Django-based independent career-support profile form. FormSaathi is **not affiliated with HDFC Bank or any other bank, employer, or government department**. Submitting this form does not apply for a job or send information to an employer.

## Features
- Clean, mobile-friendly, bilingual (Hindi/English) candidate form
- Basic contact details and independent service request
- Optional candidate photo upload (JPG/PNG, up to 2 MB)
- Optional resume upload (PDF, up to 5 MB)
- Unique reference ID after submission
- Downloadable PDF submission record with the candidate photo when uploaded
- Django admin dashboard for viewing submitted records
- No payment gateway, QR payment, recruitment fee, or checkout flow

## Windows setup (PowerShell)
Use the virtual environment's `python` command after activating it:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000 and the admin dashboard at http://127.0.0.1:8000/admin/.

## Upload storage
During local development, uploaded files are stored under the `media/` directory. Before production, configure private object storage or protected media delivery, access controls, retention/deletion rules, HTTPS, backups, and a privacy notice. Candidate photos and resumes are personal data; restrict admin access and do not expose uploads publicly.

## Before production
- Set a strong random `SECRET_KEY`, set `DEBUG=False`, and configure `ALLOWED_HOSTS`.
- Configure a production database, HTTPS, secure cookies, email, and protected media storage.
- Add accurate business identity, contact details, terms, privacy notice, data retention and deletion process.
- Do not use another organisation's logo or imply that FormSaathi is an official recruitment portal.
- Never request passwords, OTPs, UPI PINs, card PINs, Aadhaar/PAN numbers, or bank credentials.
- A FormSaathi PDF is only a record of information received by FormSaathi. It is not an employer application acknowledgement, job offer, or selection confirmation.

## Recruitment safety
HDFC Bank's official careers page states that it does not levy fees or solicit candidate payments at any stage of recruitment or hiring. Candidates should apply and verify opportunities only through the employer's official careers channel: https://www.hdfc.bank.in/careers
