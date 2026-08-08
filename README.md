# Django Sample Project

A basic Django project with **Home**, **About Us**, and **Contact Us** pages. The Contact Us page has a form (Name, Email, Address, Phone Number) that saves submitted data into the database via Django's ORM.

## Features
- Home, About Us, Contact Us pages (Django templates, shared base layout)
- Contact form built with Django `ModelForm`
- `Contact` model + migrations, data saved to SQLite database
- Django admin panel to view submitted contacts
- Automated tests for pages and form-to-database saving

## Project Structure
```
django_sample_project/   # Project settings & root urls
pages/                    # App: models, views, forms, urls, admin, tests
templates/                # HTML templates (base.html + pages/)
requirements.txt
manage.py
```

## Setup Instructions

### 1. Clone and create a virtual environment
```bash
git clone <your-repo-url>
cd django_sample_project
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. (Optional) Create a superuser to view submissions in admin
```bash
python manage.py createsuperuser
```

### 5. Run the development server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` for Home, `/about/` for About Us, and `/contact/` for the Contact form.

### 6. Run tests
```bash
python manage.py test
```

## Database
Submitted contact form data is saved in the `Contact` model (`pages/models.py`) with fields: `name`, `email`, `address`, `phone_number`, `submitted_at`. View saved entries at `/admin/` after creating a superuser.

## Git Workflow
This project follows a branch-based workflow — changes are developed on the `feature/django-contact-app` branch, not committed directly to `main`. Push the branch and open a Pull Request into `main` for review before merging.
