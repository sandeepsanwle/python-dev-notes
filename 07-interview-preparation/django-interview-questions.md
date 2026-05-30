# 🌐 Django Interview Questions

> Common Django interview questions with concise answers.

## 🟢 Fundamentals

1. **What is Django and its architecture?**
   A batteries-included web framework following the **MTV** (Model-Template-View) pattern. The URL dispatcher routes requests to views, which use models (data) and templates (presentation).

2. **Project vs app?**
   A *project* is the whole web application; an *app* is a reusable module within it (e.g., `blog`, `accounts`).

3. **What is the Django ORM?**
   An Object-Relational Mapper that lets you query the database with Python classes/methods instead of raw SQL.

4. **What are migrations?**
   Version-controlled changes to the DB schema generated from model changes (`makemigrations`) and applied with `migrate`.

5. **Function-based vs class-based views?**
   FBVs are simple functions; CBVs use classes/mixins for reusable, structured views (e.g., `ListView`, `DetailView`).

## 🟡 Intermediate

6. **What is the N+1 query problem and how to fix it?**
   Executing one query per related object in a loop. Fix with `select_related` (FK/one-to-one joins) and `prefetch_related` (many-to-many/reverse FK).

7. **What is middleware?**
   Hooks that process every request/response globally (auth, sessions, security, CORS). Order in `MIDDLEWARE` matters.

8. **Explain Django signals.**
   Decoupled notifications (`post_save`, `pre_delete`) that trigger handlers on events. Use sparingly to avoid hidden coupling.

9. **How does Django handle CSRF?**
   Via a CSRF token middleware + template tag (`{% csrf_token %}`) that validates POST requests.

10. **What is `select_related` vs `prefetch_related`?**
    `select_related` uses SQL joins (single query) for FK/one-to-one; `prefetch_related` does separate queries and joins in Python for many-to-many/reverse relations.

## 🔴 Advanced

11. **What is Django REST Framework?**
    A toolkit for building Web APIs on Django: serializers, viewsets, routers, authentication, permissions, throttling, and a browsable API.

12. **How do you scale a Django app?**
    Stateless app servers behind a load balancer, caching (Redis), DB read replicas, async tasks (Celery), CDN for static files, and DB query optimization.

13. **What is Celery used for?**
    Running background/async tasks (emails, reports) outside the request cycle, using a broker like Redis/RabbitMQ.

14. **How does Django's authentication work?**
    Built-in `User` model, session-based auth by default, permissions/groups, and decorators/mixins like `login_required`/`LoginRequiredMixin`.

15. **QuerySet laziness?**
    QuerySets are lazy — not evaluated until iterated, sliced, or forced (`list()`), enabling chaining and optimization.

## 🛡️ Security & Best Practices

- Keep `SECRET_KEY` and `.env` out of version control.
- `DEBUG=False` and proper `ALLOWED_HOSTS` in production.
- Use the ORM (avoids SQL injection); escape output (XSS protection is default).
- Apply migrations; never edit the DB schema manually.
- Use `select_related`/`prefetch_related` for performance.

---

[⬅️ Back to Interview Prep](./README.md)
