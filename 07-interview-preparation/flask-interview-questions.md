# 🍶 Flask Interview Questions

> Common Flask interview questions with concise answers.

## 🟢 Fundamentals

1. **What is Flask?**
   A lightweight WSGI micro-framework providing routing and templating, leaving other choices (ORM, auth) to you.

2. **Flask vs Django?**
   Flask is minimal/flexible (assemble your stack); Django is batteries-included (ORM, admin, auth built in). Flask suits small apps/microservices; Django suits large full-featured apps.

3. **What is a route in Flask?**
   A URL mapped to a view function via `@app.route("/path")`, optionally with methods and dynamic segments.

4. **What is Jinja2?**
   Flask's templating engine — renders HTML with `{{ }}` expressions, `{% %}` tags, filters, and inheritance.

5. **What is the request context?**
   Flask pushes an application and request context per request, making `request`, `session`, and `g` available.

## 🟡 Intermediate

6. **What are Blueprints?**
   A way to organize routes/views into reusable modular components registered on the app — essential for larger projects.

7. **What is the application factory pattern?**
   A `create_app()` function that builds and configures the app, enabling multiple configs (testing/prod) and avoiding circular imports.

8. **How do you handle databases in Flask?**
   Typically with `Flask-SQLAlchemy` (ORM) + `Flask-Migrate` for migrations.

9. **How does Flask handle sessions?**
   Via signed cookies (client-side) by default; configurable to server-side stores.

10. **`g` vs `session` vs `request`?**
    `request` holds the incoming request; `session` persists across requests per user; `g` is per-request global storage.

## 🔴 Advanced

11. **What is WSGI?**
    The Web Server Gateway Interface — the standard between Python web apps and servers (Gunicorn/uWSGI). Flask is a WSGI app.

12. **How do you build a REST API in Flask?**
    Define resource routes returning `jsonify`; use `Flask-RESTful`/`Flask-Smorest` and `marshmallow` for serialization/validation.

13. **How do you secure a Flask app?**
    `Flask-WTF` CSRF protection, password hashing, input validation, HTTPS, secure session config, and rate limiting.

14. **How do you deploy Flask?**
    Behind Gunicorn/uWSGI + Nginx, environment-based config, often containerized with Docker.

15. **How do extensions work?**
    Extensions (`Flask-*`) integrate via the app/extension pattern, often initialized with `ext.init_app(app)` in the factory.

## ✅ Best Practices

- Use the application factory + blueprints.
- Keep config in environment variables.
- Validate input and handle errors via error handlers.
- Don't run the dev server in production.
- Use migrations for schema changes.

---

[⬅️ Back to Interview Prep](./README.md)
