# Django Personal Portfolio

A responsive portfolio website powered by Django, SQLite, HTML, CSS and Bootstrap 5. All portfolio content is maintained through Django Admin.

## Included sections

- Profile, headline, bio, profile photo and resume
- About, contact details and availability
- Skills with category and proficiency
- Education
- Work experience and internships
- Projects with images, technologies and links
- Certifications
- Social links
- Contact form; received messages appear in Django Admin

## 1. Requirements

- Python 3.10 or newer
- Internet connection for installing packages and loading Bootstrap/Google Fonts CDN
- Windows, macOS or Linux

## 2. Run locally (Windows)

Open PowerShell in the extracted project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell blocks activation, use Command Prompt instead:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

Log in with the superuser details you created.

## 3. Add your own information

In Admin, open **Portfolio profile** and add your name, professional headline, short bio, about text, email, phone, location, availability, profile picture and resume.

Then add entries under Skills, Education, Experiences, Projects, Certifications and Social links. Upload a relevant image while adding each project. The home page updates automatically.

Tip: Add only information you are comfortable making public. Use a professional email address and avoid publishing private home-address details.

## 4. Database and uploaded images

- Database: `db.sqlite3` (created automatically after migrations).
- Uploaded profile, resume and project files: `media/`.
- Static CSS: `static/css/`.
- Back up both `db.sqlite3` and the `media/` folder regularly.
- Do not delete `db.sqlite3` after entering your content.

## 5. Free hosting on PythonAnywhere (SQLite)

PythonAnywhere offers a free Beginner account suitable for a small portfolio. Its free tier has limits (including one web app, 512 MiB storage, restricted outbound internet and a monthly web-app renewal/expiry workflow). Check current limits before deploying. The free site normally uses `yourusername.pythonanywhere.com`.

Official guides:
- Free account features: https://help.pythonanywhere.com/pages/FreeAccountsFeatures/
- Deploy an existing Django project: https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/
- Pricing and plan limits: https://www.pythonanywhere.com/pricing/

### A. Upload the project

1. Create a free account at https://www.pythonanywhere.com/.
2. Extract this ZIP on your computer.
3. Upload the project folder contents to a folder named `portfolio_site` in your PythonAnywhere **Files** tab. Alternatively, push the project to a GitHub repository and clone it from a Bash console.
4. Start a Bash console and run:

```bash
cd ~/portfolio_site
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

Keep your SQLite database and uploaded media in your persistent home directory, not a temporary directory.

### B. Create the web app

1. Open the **Web** tab and choose **Add a new web app**.
2. Choose the free `pythonanywhere.com` domain.
3. Select **Manual configuration** (not a separate framework template).
4. Select a Python version compatible with the version installed in `requirements.txt`.
5. In the Virtualenv field, enter: `/home/YOUR_USERNAME/portfolio_site/.venv`
6. Replace `YOUR_USERNAME` below with your PythonAnywhere username.

### C. Configure the WSGI file

Open the WSGI configuration file linked from the Web tab. Replace its contents with:

```python
import os
import sys

project_home = "/home/YOUR_USERNAME/portfolio_site"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.environ["DJANGO_SECRET_KEY"] = "PASTE-A-LONG-RANDOM-SECRET-HERE"
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_ALLOWED_HOSTS"] = "YOUR_USERNAME.pythonanywhere.com"

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio.settings")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Use a unique, long secret key. Do not publish it in a public GitHub repository. Replace both username placeholders.

### D. Configure static and media files

In the PythonAnywhere **Web** tab, under **Static files**, add:

| URL | Directory |
|---|---|
| `/static/` | `/home/YOUR_USERNAME/portfolio_site/staticfiles` |
| `/media/` | `/home/YOUR_USERNAME/portfolio_site/media` |

The project uses SQLite at `portfolio_site/db.sqlite3`. Do not configure PostgreSQL or MySQL.

### E. Go live

1. Return to the Web tab and click **Reload**.
2. Open `https://YOUR_USERNAME.pythonanywhere.com/`.
3. Open `https://YOUR_USERNAME.pythonanywhere.com/admin/` and sign in.
4. Add your portfolio content and upload your profile and project images.
5. On a free account, follow PythonAnywhere's dashboard prompt to extend/renew the web app when required.

If you change Python code, reload the web app. If you change static CSS, run `python manage.py collectstatic --noinput` and reload. If you upload media from Django Admin, it is saved in the `media/` directory; confirm that the `/media/` mapping is present.

## 6. Common commands

```bash
python manage.py runserver
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
python manage.py check
```

## 7. Troubleshooting

- **No module named django:** activate the virtual environment and run `pip install -r requirements.txt`.
- **No such table:** run `python manage.py migrate`.
- **Admin CSS missing:** run `python manage.py collectstatic --noinput`, check the `/static/` mapping, and reload.
- **Images missing online:** check the `/media/` mapping and confirm files exist in `media/`.
- **DisallowedHost:** ensure `DJANGO_ALLOWED_HOSTS` exactly includes your PythonAnywhere domain.
- **500 error:** inspect the PythonAnywhere error log in the Web tab.

## Important production notes

This is a lightweight personal portfolio, not a high-traffic production system. SQLite is used as requested. Back up the database and media files before making changes. Keep Django and dependencies updated. Use a strong admin password and never share your admin credentials. PythonAnywhere free-tier limits and renewal rules can change; verify them before relying on the site long-term.
