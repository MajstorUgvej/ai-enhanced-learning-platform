import pytest

from apps.accounts.models import User

PASSWORD = "a-long-test-password"


@pytest.fixture
def make_user(db):
    """Creates users with different emails; a test sets only what it cares about."""
    count = 0

    def make(**fields):
        nonlocal count
        count += 1
        defaults = {
            "email": f"user{count}@example.com",
            "first_name": "Ana",
            "last_name": "Anić",
            "account_type": "student",
        }
        return User.objects.create_user(**(defaults | fields))

    return make


@pytest.fixture
def admin(db):
    return User.objects.create_superuser(
        email="admin@example.com", password=PASSWORD, first_name="Ada", last_name="Min"
    )
