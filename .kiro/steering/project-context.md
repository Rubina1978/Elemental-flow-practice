---
inclusion: always
---

# Project context

- Purpose: website for a friend. Full-stack Django (server-rendered templates).
- Stack: Python, Django 5.2, SQLite (dev), Windows + PowerShell, venv at `.venv`.
- Project package: `elemental_flow_practice`. Apps: `home_page`.
- Owner is learning Django, so explain the why briefly when making changes.

## Conventions

- App names: lowercase with underscores (`home_page`, `contact`).
- URL names: always set `name=` and use `{% url 'app_name:name' %}` in templates.
- Templates: `<app>/templates/<app>/<page>.html`, extending a shared `base.html`.
- Keep views thin. Put data logic in models.
- Do not add tests, packages, or new apps unless asked.

## Current state (update as the project grows)

- `home_page` is in `INSTALLED_APPS`.
- `home_page/urls.py` is a stub and is not yet included in the project `urls.py`.
- No views, templates, or static files yet.
- Spec for next steps: `.kiro/specs/home-page-foundation/`.
