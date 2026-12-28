from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Profile


@receiver(post_save, sender=User)  # when user created, send signal to function
def create_profile(
    sender: type[User],
    instance: User,
    created: bool,
    **kwargs: object,
) -> None:
    """Create a profile when a user is first saved."""
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)  # when user saved, send signal to function
def save_profile(
    sender: type[User],
    instance: User,
    **kwargs: object,
) -> None:
    """Create a profile when a user is first saved."""
    instance.profile.save()
