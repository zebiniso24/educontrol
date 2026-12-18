# EduControl — foundation (Phase 1)

EduControl is a Django modular-monolith foundation for a multi-tenant education-center SaaS.

## Included in this foundation
- Django project configuration and environment-based settings
- Custom user model
- Organization registration flow (creator becomes owner)
- Multi-organization Membership model and role choices
- Organization-scoped dashboard and student list foundation
- Tenant-scoped query helper and permission mixins
- Login, logout, registration templates
- Basic tests for organization isolation and registration
- `.env.example`, `.gitignore`, requirements and setup instructions

This is **Phase 1 foundation**, not the complete product described in the master specification. Payments, Telegram, attendance, billing, subscriptions, Celery, exports and production deployment are not implemented yet.

## Local setup (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations accounts organizations students
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

## First organization
Use `/accounts/register/`. The registering user creates an organization and is assigned the `owner` role.

## Important security notes
- Organization membership is resolved on the server; ordinary forms do not choose an organization.
- Tenant-owned querysets must always be filtered by the active organization.
- The current foundation selects the first active membership. A future organization switcher should use a server-validated selection stored in the session.
- Do not expose Django's development server publicly. Configure HTTPS, secure cookies, a production database, backups, logging, rate limits and secret management before a real pilot.

## Environment
See `.env.example`. Never commit `.env`.
