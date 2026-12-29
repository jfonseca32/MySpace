from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .models import Post


class PostListView(ListView):
    model = Post
    context_object_name = "posts"
    ordering = ("-date_posted",)
    paginate_by = 4


class PostDetailView(DetailView):
    model = Post


class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ("title", "content")

    def form_valid(self, form):
        """Assign form's author to current request's user and validate."""
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    fields = ("title", "content")

    def form_valid(self, form):
        """Assign form's author to current request's user and validate."""
        form.instance.author = self.request.user
        return super().form_valid(form)

    def test_func(self):
        """Check if user making request on post instance is author of that post."""
        post = self.get_object()
        return self.request.user == post.author


class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post

    def test_func(self):
        """Check if user making request on post instance is author of that post."""
        post = self.get_object()
        return self.request.user == post.author
