---
inclusion: always
---

# Django: project vs app

The user is learning Django. When helping, always say WHERE (project or app folder), WHEN (which step), and WHY. Keep explanations short and tied to the actual files in this repo.

## Mental model

- **Project** = the whole website. One per site. Holds configuration only.
  Here: `elemental_flow_practice/` (settings.py, urls.py, wsgi.py, asgi.py).
- **App** = one feature or area of the site (home page, blog, shop, contact). Holds the code for that feature. A project has many apps.
  Here: `home_page/`.
- Rule of thumb: if it configures the whole site, it goes in the project. If it is a feature (pages, data, forms), it goes in an app.

## What goes where

| Thing | Location | Notes |
|---|---|---|
| `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, database, `INSTALLED_APPS`, static/media settings | project `settings.py` | Site-wide config |
| Root URL table (`include()` each app) | project `urls.py` | Only routes to apps, no page logic |
| Page logic (views) | app `views.py` | One function or class per page |
| App URL table (`path()` to views) | app `urls.py` | Create this file if missing; Django does not generate it |
| Database tables (models) | app `models.py` | Then run makemigrations and migrate |
| Admin registration | app `admin.py` | Makes models editable at /admin/ |
| Forms | app `forms.py` | Create when needed |
| HTML templates | `<app>/templates/<app>/page.html` | Namespaced by app name |
| Site-wide base layout | project-level `templates/base.html` | Needs `DIRS` set in settings |
| CSS/JS/images for an app | `<app>/static/<app>/...` | Use `{% load static %}` |
| Site-wide static files | project-level `static/` | Needs `STATICFILES_DIRS` in settings |

## Request flow (what happens when a visitor opens a page)

1. Browser requests `/about/`.
2. Project `urls.py` (ROOT_URLCONF) matches the prefix and `include()`s the app's urls.
3. App `urls.py` matches the rest and picks a view.
4. App `views.py` view runs. It may read or write models.
5. View calls `render(request, "app/page.html", context)`.
6. Template produces HTML, returned to the browser.

## One-time project setup (already done for this repo)

Run from the repo root, with the venv active:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install django
pip freeze > requirements.txt
django-admin startproject elemental_flow_practice .
python manage.py startapp home_page
```

The trailing `.` in `startproject` keeps `manage.py` in the repo root. Do not re-run these.

## Adding a new app (repeat per feature)

1. `python manage.py startapp <name>` (repo root, venv active).
2. Add `'<name>'` to `INSTALLED_APPS` in project `settings.py`.
3. Create `<name>/urls.py` with `app_name = '<name>'` and `urlpatterns = []`.
4. Add `path('<prefix>/', include('<name>.urls'))` to project `urls.py`.
5. Then follow "Adding a new page" below.

## Adding a new page (repeat per page)

1. View in app `views.py`.
2. Template in `<app>/templates/<app>/<page>.html`.
3. URL in app `urls.py` with a `name=`.
4. Check the app is included in project `urls.py`.
5. `python manage.py runserver` and open the URL.

## Changing the database

1. Edit app `models.py`.
2. `python manage.py makemigrations`
3. `python manage.py migrate`
4. Register in `admin.py` if the owner should edit it.

Run these every time a model changes. Never edit files in `migrations/` by hand.

## Commands cheat sheet

| Command | When |
|---|---|
| `python manage.py runserver` | Start dev server (user runs it in their own terminal) |
| `python manage.py startapp <name>` | New feature area |
| `python manage.py makemigrations` | After editing models |
| `python manage.py migrate` | Apply migrations (also first setup) |
| `python manage.py createsuperuser` | Create an admin login, once |
| `python manage.py check` | Quick config sanity check |
| `python manage.py shell` | Try ORM queries interactively |
| `pip install <pkg>` then `pip freeze > requirements.txt` | Add a dependency |

## Rules for the assistant

- Always state whether a change is in the project or in an app, and which file.
- Do not skip registering an app in `INSTALLED_APPS` or including its urls; these are the most common beginner errors.
- Use Windows PowerShell syntax. Never start `runserver` as a blocking command; tell the user to run it.
- Never commit `db.sqlite3`, `.venv`, or real secrets. Move `SECRET_KEY` and `DEBUG` to environment variables before deployment.
- Prefer small steps, and after each step say how the user can see it work.
