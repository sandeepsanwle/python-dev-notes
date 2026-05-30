# 🍶 Flask Development

> A lightweight, flexible micro-framework — you choose the pieces.

## 🎯 Overview

Flask is a minimal WSGI web framework. It gives you routing and templating out of the box and lets you add only what you need (ORM, auth, etc.), making it perfect for small-to-medium apps, APIs, and microservices.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + OOP] --> B[Flask Basics & Routing]
    B --> C[Templates - Jinja2]
    C --> D[Forms & Request Handling]
    D --> E[SQLAlchemy ORM]
    E --> F[Authentication]
    F --> G[Blueprints & App Factory]
    G --> H[REST APIs]
    H --> I[Deployment]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | App setup, routes, request/response, Jinja2 templates |
| Intermediate | SQLAlchemy, forms, sessions, blueprints |
| Advanced | App factory, REST APIs, auth (JWT), testing, deployment |

## 🧠 Required Skills

- Python, OOP, decorators
- HTTP & REST fundamentals
- SQL & databases
- HTML/Jinja2 templating

## 📚 Topic Notes

### Flask Basics
Create an app with `Flask(__name__)`, run with `app.run()`. Flask is unopinionated — you assemble extensions yourself.

```python
from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask!"
```

### Routing
Map URLs to view functions with `@app.route("/path")`. Support dynamic segments (`/user/<int:id>`) and HTTP methods (`methods=["GET","POST"]`).

### Templates (Jinja2)
Render HTML with `render_template`. Jinja2 supports `{{ var }}`, `{% for %}`, filters, and template inheritance.

### SQLAlchemy
The de-facto ORM (via `Flask-SQLAlchemy`). Define models, query with `Model.query`, manage sessions and migrations (`Flask-Migrate`).

### Authentication
Use `Flask-Login` for sessions or JWT for APIs. Hash passwords with `werkzeug.security` or `passlib`.

### REST APIs
Return JSON with `jsonify`; structure endpoints by resource. `Flask-RESTful`/`Flask-Smorego` help with larger APIs.

### Blueprint
Modularize routes into reusable components. Register blueprints on the app to keep large projects organized.

### Deployment
Gunicorn/uWSGI behind Nginx; environment-based config; containerize with Docker.

## 🛠️ Recommended Projects

- URL shortener
- REST API for a notes app
- Blog with auth & SQLAlchemy
- Microservice with JWT auth

## 🎤 Interview Topics

- WSGI, request context, application context
- Routing, blueprints, app factory pattern
- Jinja2 templating & autoescaping
- SQLAlchemy sessions & relationships
- Flask vs Django vs FastAPI trade-offs

➡️ See [flask-interview-questions.md](../07-interview-preparation/flask-interview-questions.md)

## 📦 Best Libraries

`Flask-SQLAlchemy`, `Flask-Migrate`, `Flask-Login`, `Flask-WTF`, `Flask-JWT-Extended`, `Flask-RESTful`, `gunicorn`, `marshmallow`.

## ✅ Best Practices

- Use the **application factory** pattern + blueprints.
- Keep config in environment variables.
- Never run the dev server in production.
- Validate input; handle errors with error handlers.
- Use migrations for schema changes.

---

[⬅️ Back to main README](../README.md)
