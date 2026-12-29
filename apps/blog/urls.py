from django.urls import path
from django.views.generic import TemplateView

from .views import (
    PostCreateView,
    PostDeleteView,
    PostDetailView,
    PostListView,
    PostUpdateView,
)

urlpatterns = [
    path(
        "about/",
        TemplateView.as_view(template_name="blog/about.html"),
        name="blog-about",
    ),
    path("", PostListView.as_view(template_name="blog/home.html"), name="blog-home"),
    path("post/<int:pk>/", PostDetailView.as_view(), name="post-detail"),
    path("post/new", PostCreateView.as_view(), name="post-create"),
    path(
        "post/<int:pk>/delete",
        PostDeleteView.as_view(success_url="/"),
        name="post-delete",
    ),
    path("post/<int:pk>/update", PostUpdateView.as_view(), name="post-update"),
]
