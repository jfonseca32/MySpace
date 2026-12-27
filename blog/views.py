from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

posts = [
    {
        "title": "Post 1",
        "author": "John Doe",
        "date_posted": "December 25, 2026",
        "content": "Helloooooo",
    },
    {
        "title": "Post 2",
        "author": "Joao",
        "date_posted": "December 20, 2026",
        "content": "Hi",
    },
    {
        "title": "Post 3",
        "author": "Carlos",
        "date_posted": "November 5, 2026",
        "content": "Hello?",
    },
]


def home(request: HttpRequest) -> HttpResponse:
    context = {"posts": posts}
    return render(request, "blog/home.html", context)


def about(request: HttpRequest) -> HttpResponse:
    return render(request, "blog/about.html")
