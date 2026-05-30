# 🌐 Django Cheat Sheet

## Project Setup
```bash
pip install django
django-admin startproject mysite
cd mysite
python manage.py startapp blog
python manage.py runserver
```

## Common Commands
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py shell
python manage.py collectstatic
python manage.py test
```

## Model
```python
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey("auth.User", on_delete=models.CASCADE)

    def __str__(self):
        return self.title
```

## ORM Queries
```python
Post.objects.all()
Post.objects.filter(title__icontains="x")
Post.objects.exclude(author=user)
Post.objects.get(id=1)
Post.objects.order_by("-created")
Post.objects.create(title="Hi", body="...")
Post.objects.select_related("author")          # FK join
Post.objects.prefetch_related("tags")           # M2M
Post.objects.count(); .exists(); .first()
```

## View (function-based)
```python
from django.shortcuts import render, get_object_or_404

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "post.html", {"post": post})
```

## URLs
```python
from django.urls import path
urlpatterns = [
    path("posts/<int:pk>/", views.post_detail, name="post-detail"),
]
```

## Template
```django
{% extends "base.html" %}
{% block content %}
  {% for post in posts %}
    <h2>{{ post.title }}</h2>
  {% endfor %}
{% endblock %}
```

## DRF Serializer & ViewSet
```python
from rest_framework import serializers, viewsets

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = "__all__"

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
```

---

[⬅️ Back to Cheat Sheets](./README.md)
