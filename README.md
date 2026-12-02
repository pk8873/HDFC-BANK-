# FormSaathi — Independent Online Form Portal

An independent, generic form-submission website built with Django. It is not affiliated with HDFC Bank or any bank, government body, or employer.

## Features
- Public information page and application form
- INR 500 clearly disclosed independent service charge
- Application records and unique application IDs
- Payment status tracking
- Django admin dashboard
- PDF acknowledgement receipt after submission

## Payment status
Real payments are **not enabled by default**. Configure a Razorpay account and its TEST keys before testing checkout. Never collect real money until your service, fee, refund policy, privacy notice, business identity, and payment gateway account are properly set up. Never ask for OTP, UPI PIN, card PIN, or banking passwords.

## Windows setup
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
py -3.12 manage.py migrate
py -3.12 manage.py createsuperuser
py -3.12 manage.py runserver
```
Open http://127.0.0.1:8000 and admin at http://127.0.0.1:8000/admin/.

## Before production
- Set a strong SECRET_KEY and DEBUG=False.
- Configure PostgreSQL, HTTPS, ALLOWED_HOSTS and email.
- Set Razorpay TEST keys first; verify payment signatures server-side.
- Add your actual service description, legal business details, privacy, terms, cancellation/refund and contact pages.
- Have the payment provider approve your business category and website.
- Do not represent this portal as an official bank or government application portal.
