# 🌐 Django Development

> The batteries-included web framework for perfectionists with deadlines.

## 🎯 Overview

Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It ships with an ORM, admin panel, auth, and security out of the box — ideal for full-featured web applications.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + OOP] --> B[Django Basics & MTV]
    B --> C[Models & ORM]
    C --> D[Views & Templates]
    D --> E[Forms & Auth]
    E --> F[Django REST Framework]
    F --> G[Middleware, Signals, Caching]
    G --> H[Celery + Redis]
    H --> I[Docker & Deployment]
    I --> J[Scaling & Performance]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | Project/app structure, MTV, URLs, views, templates |
| Intermediate | Models, ORM queries, forms, admin, auth, sessions |
| Advanced | DRF APIs, middleware, signals, caching, Celery, Channels |
| Expert | Deployment, Docker, CI/CD, scaling, security hardening |

## 🧠 Required Skills

- Python & OOP fundamentals
- HTTP, REST, request/response cycle
- Relational databases & SQL
- HTML/CSS basics (for templates)
- Git, Linux basics, Docker

## 📚 Topic Notes

### Django Basics
Django follows the **MTV** (Model-Template-View) pattern. A *project* contains multiple *apps*. Key files: `settings.py`, `urls.py`, `models.py`, `views.py`.

### MTV Architecture
- **Model** — data layer (ORM classes mapped to DB tables).
- **Template** — presentation layer (HTML with Django template language).
- **View** — business logic; receives a request, returns a response.
- The URL dispatcher routes requests to views.

### Models
Python classes subclassing `models.Model`; each attribute is a DB column. Run `makemigrations` + `migrate` to sync schema.

```python
from django.db import models
class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
```

### Views
Function-based or class-based. Return `HttpResponse`/`render`/`JsonResponse`.

### Templates
Django Template Language: `{{ variable }}`, `{% for %}`, `{% if %}`, template inheritance with `{% extends %}` and `{% block %}`.

### ORM
Object-Relational Mapper: query the DB with Python. `Post.objects.filter(title__icontains="x").order_by("-created")`. Beware the **N+1 problem** — use `select_related`/`prefetch_related`.

### Authentication
Built-in `User` model, login/logout views, `@login_required`, permissions and groups.

### REST APIs & Django REST Framework (DRF)
DRF adds serializers, viewsets, routers, authentication, and browsable APIs. Core pieces: `Serializer`/`ModelSerializer`, `APIView`/`ViewSet`, permissions, throttling.

### Middleware
Hooks that process every request/response (auth, sessions, CORS, security headers). Order matters.

### Signals
Decoupled notifications (`post_save`, `pre_delete`) to trigger logic when events occur. Use sparingly.

### Celery & Redis
Offload slow tasks (emails, reports) to background workers. Celery is the task queue; Redis/RabbitMQ is the broker.

### Docker
Containerize the app + DB + worker for consistent dev/prod environments via `docker-compose`.

### Deployment & Scaling
Gunicorn/Uvicorn behind Nginx; static files via WhiteNoise/CDN; Postgres; horizontal scaling with stateless app servers; caching with Redis.

## 🛠️ Recommended Projects

- Blog with auth & comments
- E-commerce site with cart & payments
- REST API backend (DRF) for a mobile app
- Real-time app with Django Channels

## 🎤 Interview Topics

- MTV vs MVC; request/response lifecycle
- ORM queries, migrations, N+1 problem
- Class-based vs function-based views
- DRF serializers, authentication, throttling
- Middleware, signals, caching strategies
- Security: CSRF, SQL injection, XSS protections

➡️ See [django-interview-questions.md](../07-interview-preparation/django-interview-questions.md)

## 📦 Best Libraries

`djangorestframework`, `celery`, `redis`, `django-allauth`, `django-filter`, `django-environ`, `gunicorn`, `whitenoise`, `pytest-django`, `django-debug-toolbar`.

## ✅ Best Practices

- Keep settings per-environment (`django-environ`).
- Never commit `SECRET_KEY`/`.env`.
- Use `select_related`/`prefetch_related` to avoid N+1.
- Write tests; use migrations properly.
- Set `DEBUG=False` in production; configure `ALLOWED_HOSTS`.

---

[⬅️ Back to main README](../README.md)
