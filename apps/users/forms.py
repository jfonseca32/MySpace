from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.forms import EmailField, ModelForm

from .models import Profile


class UserRegisterForm(UserCreationForm):
    email = EmailField()  # require email

    class Meta:
        model = User  # model to work with
        fields = ("username", "email", "password1", "password2")  # fields to work with


class UserUpdateForm(ModelForm):
    email = EmailField()

    class Meta:
        model = User
        fields = ("username", "email")


class ProfileUpdateForm(ModelForm):
    class Meta:
        model = Profile
        fields = ("image", "description")
