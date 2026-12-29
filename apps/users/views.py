from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from apps.blog.models import Post

from .forms import ProfileUpdateForm, UserRegisterForm, UserUpdateForm


class RegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = "registration/register_form.html"
    success_url = reverse_lazy("users-login")


class ProfileView(ListView):
    model = Post
    context_object_name = "posts"
    ordering = ("-date_posted",)
    paginate_by = 4

    def get_queryset(self):
        """Get author data for displaying profile."""
        self.author = get_object_or_404(
            User, username=self.kwargs["username"]
        )  # Get author if exists
        return (
            super().get_queryset().filter(author=self.author)
        )  # Filter db posts on author

    def get_context_data(self, **kwargs):
        """Get author posts."""
        context = super().get_context_data(**kwargs)
        context["author"] = self.author
        return context


@login_required
def profile_update(request):
    if request.method == "POST":
        # Pass in new data to forms
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST, request.FILES, instance=request.user.profile
        )

        # If valid, update and redirect to profile view
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Your account has been updated!")
            return redirect("users-profile", username=request.user.username)

    else:
        # Create forms
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {"user_form": user_form, "profile_form": profile_form}

    return render(request, "users/profile_update.html", context)
