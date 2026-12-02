# Django Developer Portfolio Starter

A responsive Django portfolio starter with:
- Animated home page and profile photo upload
- Dynamic projects managed through Django Admin
- Resume PDF upload/replacement through Django Admin
- Contact/feedback form saved in the database and emailed to the site owner
- Portfolio visit notifications with a 24-hour per-session cooldown
- Skills managed through Django Admin

## 1. Setup (Windows)

```bash
py -m venv myenv
myenv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ and the admin at http://127.0.0.1:8000/admin/.

## 2. Add your content

Log in to Django Admin:
- Add a Profile record and upload your photo.
- Add Skill records.
- Add Project records with optional image, GitHub URL and live demo URL.
- Add a Resume record and upload your latest PDF. Mark it active.

## 3. Email notifications

For Gmail, enable 2-Step Verification and create a Google App Password. Do not use your normal Gmail password.

Set these environment variables before running Django:
- `EMAIL_HOST_USER`
- `EMAIL_HOST_PASSWORD`
- `DEFAULT_FROM_EMAIL`
- `PORTFOLIO_NOTIFICATION_EMAIL`

For a quick local test, email settings are configured to print messages to the terminal when credentials are not set. In production, set `DJANGO_DEBUG=False`, a strong `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, HTTPS, and a production database.

## 4. Visitor notification behavior

A notification is sent for the first portfolio visit in a browser session, then suppressed for 24 hours to avoid email flooding. This is approximate visit analytics, not a unique-human identity system. IP addresses are not stored. Add a privacy notice to your deployed site.

## 5. Uploads and deployment

Uploaded profile/project images and resumes are stored under `media/`. Configure persistent media storage and secure file serving on your hosting provider before deployment. Never commit real secrets or uploaded private files to Git.
