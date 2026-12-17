# Requirements: Home page foundation

## Introduction

Get the first working page on the site and establish the project/app workflow that every later feature repeats. The user is learning Django, so each step must say which folder it belongs to.

## Requirements

### 1. Home page is reachable
**User story:** As a visitor, I want to open `/` and see the home page.

Acceptance criteria:
1. WHEN a visitor requests `/` THEN the system SHALL return an HTML page with status 200.
2. The page SHALL be rendered from a template in `home_page/templates/home_page/`.
3. The URL SHALL have the name `home` under the namespace `home_page`.

### 2. Shared layout
**User story:** As the site owner, I want one base layout so every page has the same header, footer, and styles.

Acceptance criteria:
1. A project-level `templates/base.html` SHALL define blocks for title and content.
2. Pages SHALL extend `base.html`.
3. Settings SHALL list the project `templates/` folder in `TEMPLATES['DIRS']`.

### 3. Static files
**User story:** As the site owner, I want CSS and images to load.

Acceptance criteria:
1. A project-level `elemental_flow_practice/static/` folder SHALL be configured with `STATICFILES_DIRS`.
2. The base template SHALL load a CSS file with `{% static %}`.

### 4. Learning notes
Acceptance criteria:
1. Each step in `tasks.md` SHALL name the file and whether it is project or app level.
2. The steering file `django-project-vs-app.md` SHALL stay the reference for the workflow.
