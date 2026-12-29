from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse_lazy
from django.utils import timezone


class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self) -> str:
        return self.title  # post name is title

    def get_absolute_url(self):
        """Redirect to post instance on creation."""
        return reverse_lazy("post-detail", kwargs={"pk": self.pk})
