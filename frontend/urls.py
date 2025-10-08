from django.urls import path, include
from .views import front_posts

urlpatterns = [
    path('posts/', front_posts, name='front_posts'),
]
