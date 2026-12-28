from django.apps import AppConfig


class UsersConfig(AppConfig):
    name = "apps.users"

    def ready(self):
        # Register the app's signal handlers at startup.
        from . import signals  # noqa: F401
