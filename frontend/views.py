import requests
from django.shortcuts import render


def front_posts(request):
    url = 'http://127.0.0.1:8000/api/posts/?format=json'
    posts = requests.get(url).json()
    context = {'posts': posts}
    return render(request, 'frontend/front_post_list.html', context)
