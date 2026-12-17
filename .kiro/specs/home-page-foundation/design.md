# Design: Home page foundation

## Structure after this spec

```
friend_website/
  manage.py
  templates/                      PROJECT: shared layout
    base.html
  elemental_flow_practice/        PROJECT: configuration only
    static/                       PROJECT: shared assets
      css/site.css
    settings.py                   DIRS, STATICFILES_DIRS
    urls.py                       include('home_page.urls')
  home_page/                      APP: the home page feature
    views.py                      home view
    urls.py                       path('', views.home, name='home')
    templates/home_page/
      home.html                   extends base.html
```

## Request flow

`GET /` -> project `urls.py` -> `include('home_page.urls')` -> app `urls.py` matches `''` -> `views.home` -> `render('home_page/home.html')` -> HTML.

## Key snippets

Project `urls.py`:
```python
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home_page.urls')),
]
```

App `urls.py`:
```python
from django.urls import path
from . import views

app_name = 'home_page'

urlpatterns = [
    path('', views.home, name='home'),
]
```

App `views.py`:
```python
from django.shortcuts import render

def home(request):
    return render(request, 'home_page/home.html')
```

Settings additions:
```python
TEMPLATES[0]['DIRS'] = [BASE_DIR / 'templates']
STATICFILES_DIRS = [BASE_DIR / 'elemental_flow_practice' / 'static']
```

## Decisions

- Shared layout and assets live at project level because they serve every app.
- Page templates live inside their app, under a folder with the app's name, to avoid name clashes between apps.
- The home page is mounted at the site root (`''`) because it is the landing page. Other apps get a prefix such as `contact/`.
