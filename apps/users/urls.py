from django.contrib.auth.views import (
    LoginView,
    LogoutView,
    PasswordResetCompleteView,
    PasswordResetConfirmView,
    PasswordResetDoneView,
    PasswordResetView,
)
from django.urls import path

from .views import ProfileView, RegisterView, profile_update

urlpatterns = [
    path("register", RegisterView.as_view(), name="users-register"),
    path("login/", LoginView.as_view(), name="users-login"),
    path("logout/", LogoutView.as_view(), name="users-logout"),
    path(
        "<str:username>/profile/",
        ProfileView.as_view(template_name="users/profile_detail.html"),
        name="users-profile",
    ),
    path("profile/password-reset/", PasswordResetView.as_view(), name="password_reset"),
    path(
        "profile/password-reset/done",
        PasswordResetDoneView.as_view(),
        name="password_reset_done",
    ),
    path(
        "profile/password-reset/confirm/<uidb64>/<token>/",
        PasswordResetConfirmView.as_view(),
        name="password_reset_confirm",
    ),
    path(
        "profile/password-reset/complete",
        PasswordResetCompleteView.as_view(),
        name="password_reset_complete",
    ),
    path("profile/update", profile_update, name="users-profile-update"),
]
