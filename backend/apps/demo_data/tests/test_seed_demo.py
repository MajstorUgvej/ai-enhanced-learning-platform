import pytest
from django.contrib.auth import authenticate
from django.core.management import CommandError, call_command
from django.db import IntegrityError
from django.db.models import Count

from apps.accounts.models import User

PASSWORD = "a-long-test-password"
TOTAL = 34


@pytest.fixture(autouse=True)
def demo_settings(db, settings):
    settings.ALLOW_DEMO_SEED = True
    settings.DEMO_ADMIN_PASSWORD = PASSWORD


def test_creates_every_account_type():
    call_command("seed_demo")

    counts = User.objects.values_list("account_type").annotate(Count("id"))
    assert dict(counts) == {"admin": 1, "teacher": 2, "ta": 1, "student": 30}


def test_login_names_match_the_local_login_server():
    call_command("seed_demo")

    teacher = User.objects.get(cognito_sub="teacher1")
    assert teacher.email == "teacher1@example.com"
    assert teacher.account_type == "teacher"
    assert User.objects.filter(cognito_sub=None).get().account_type == "admin"


def test_admin_can_log_in():
    call_command("seed_demo")

    assert authenticate(username="admin@example.com", password=PASSWORD).is_superuser


def test_special_cases():
    call_command("seed_demo")

    assert User.objects.filter(first_name="Marko", last_name="Marković").count() == 2
    assert User.objects.filter(account_type="student", index=None).get().cognito_sub == "student29"
    assert User.objects.filter(is_active=False).get().cognito_sub == "student30"


def test_second_run_adds_nothing_and_keeps_manual_changes(capsys):
    call_command("seed_demo")
    User.objects.filter(cognito_sub="student1").update(last_name="Changed")

    call_command("seed_demo")

    assert "Users added: 0" in capsys.readouterr().out
    assert User.objects.count() == TOTAL
    assert User.objects.get(cognito_sub="student1").last_name == "Changed"


def test_adds_back_only_the_missing_user(capsys):
    call_command("seed_demo")
    User.objects.get(cognito_sub="student5").delete()

    call_command("seed_demo")

    assert "Users added: 1" in capsys.readouterr().out
    assert User.objects.filter(cognito_sub="student5").exists()


def test_never_prints_the_password(capsys):
    call_command("seed_demo")

    assert PASSWORD not in capsys.readouterr().out


@pytest.mark.parametrize(
    ("name", "value"), [("ALLOW_DEMO_SEED", False), ("DEMO_ADMIN_PASSWORD", "")]
)
def test_refuses_to_run(settings, name, value):
    setattr(settings, name, value)

    with pytest.raises(CommandError, match=name):
        call_command("seed_demo")

    assert User.objects.count() == 0


def test_adds_nothing_if_one_user_fails():
    # The last student's login name is already taken by someone else
    User.objects.create_user(
        "other@example.com",
        cognito_sub="student30",
        first_name="Ana",
        last_name="Anić",
        account_type="student",
    )

    with pytest.raises(IntegrityError):
        call_command("seed_demo")

    assert User.objects.count() == 1
