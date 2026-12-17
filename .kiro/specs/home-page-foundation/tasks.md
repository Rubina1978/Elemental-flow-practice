# Tasks: Home page foundation

Run commands from the repo root with the venv active (`.venv\Scripts\Activate.ps1`).

- [x] 1. Project level: configure shared folders
  - File: `elemental_flow_practice/settings.py`
  - Set `TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates']`
  - Add `STATICFILES_DIRS = [BASE_DIR / 'elemental_flow_practice' / 'static']` under `STATIC_URL`
  - Create folders `templates/` (repo root) and `elemental_flow_practice/static/css/`
  - Why: tells Django where site-wide templates and assets live.
  - _Requirements: 2.3, 3.1_

- [x] 2. Project level: base template and CSS
  - Files: `templates/base.html`, `elemental_flow_practice/static/css/site.css`
  - `base.html` uses `{% load static %}`, links the CSS, and defines `{% block title %}` and `{% block content %}`
  - _Requirements: 2.1, 3.2_

- [ ] 3. App level: home view
  - File: `home_page/views.py`
  - Add `home(request)` returning `render(request, 'home_page/home.html')`
  - Why: views are the page logic, and they belong to the app.
  - _Requirements: 1.1_

- [ ] 4. App level: home template
  - File: `home_page/templates/home_page/home.html` (create both folders)
  - Start with `{% extends 'base.html' %}` and fill `block content`
  - _Requirements: 1.2, 2.2_

- [ ] 5. App level: app URLs
  - File: `home_page/urls.py`
  - Add `app_name = 'home_page'` and `path('', views.home, name='home')`
  - _Requirements: 1.3_

- [ ] 6. Project level: connect the app
  - File: `elemental_flow_practice/urls.py`
  - Import `include` and add `path('', include('home_page.urls'))`
  - Why: without this, the app's URLs are never reached.
  - _Requirements: 1.1_

- [ ] 7. Verify
  - Run `python manage.py check` (expect no issues)
  - User runs `python manage.py runserver` in their own terminal and opens http://127.0.0.1:8000/
  - Expect the home page, with CSS applied.
  - _Requirements: 1.1, 3.2_

- [ ] 8. Commit
  - Make sure `.gitignore` excludes `.venv/`, `db.sqlite3`, `__pycache__/`
  - Commit the new files.

## Repeat pattern for the next feature

For a new app such as `contact`, follow "Adding a new app" then "Adding a new page" in `.kiro/steering/django-project-vs-app.md`, and create a new spec folder under `.kiro/specs/`.
