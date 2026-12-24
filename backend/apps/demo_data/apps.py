from django.apps import AppConfig


class DemoDataConfig(AppConfig):
    """Sample data. It may use every other app; no other app may use it."""

    name = "apps.demo_data"
