import pytest
from django.contrib.auth import authenticate
from django.core.exceptions import ValidationError
from django.db import IntegrityError

from apps.accounts.models import User

from .conftest import PASSWORD

# Creating users


def test_create_user(make_user):
    user = make_user(email="ana@example.com", index="RA122021", cognito_sub="student1")

    user.refresh_from_db()
    assert user.email == "ana@example.com"
    assert user.index == "RA122021"
    assert user.cognito_sub == "student1"
    assert user.is_active
    assert not user.is_superuser


def test_create_superuser(admin):
    admin.refresh_from_db()
    assert admin.account_type == "admin"
    assert admin.is_superuser
    assert admin.cognito_sub is None


def test_email_is_required(make_user):
    with pytest.raises(ValueError, match="email"):
        make_user(email="")


def test_email_becomes_lowercase_and_index_uppercase(make_user):
    user = make_user(email="Ana@Example.com", index="ra122021")

    user.refresh_from_db()
    assert user.email == "ana@example.com"
    assert user.index == "RA122021"


def test_many_users_without_index_and_cognito_sub(make_user):
    make_user(index=None, cognito_sub=None)
    make_user(index="", cognito_sub="")

    assert User.objects.filter(index=None, cognito_sub=None).count() == 2


# Passwords and login


def test_password_is_stored_as_a_hash(admin):
    assert PASSWORD not in admin.password
    assert admin.check_password(PASSWORD)


def test_admin_logs_in_with_any_letter_case_in_the_email(admin):
    assert authenticate(username="Admin@EXAMPLE.com", password=PASSWORD) == admin


def test_wrong_password_is_rejected(admin):
    assert authenticate(username=admin.email, password="wrong") is None


def test_deactivated_admin_cannot_log_in(admin):
    admin.is_active = False
    admin.save()

    assert authenticate(username=admin.email, password=PASSWORD) is None


def test_user_without_a_password_cannot_log_in(make_user):
    user = make_user()

    assert not user.has_usable_password()
    for attempt in ["", "!", user.password]:
        assert authenticate(username=user.email, password=attempt) is None


@pytest.mark.parametrize(
    ("account_type", "expected"),
    [("admin", True), ("teacher", False), ("ta", False), ("student", False)],
)
def test_only_admin_is_staff(account_type, expected):
    assert User(account_type=account_type).is_staff is expected


# Database rules. update() skips our Python code, so only PostgreSQL can refuse.


@pytest.mark.parametrize(
    ("changes", "rule"),
    [
        ({"account_type": "boss"}, "user_account_type_valid"),
        ({"email": "Ana@example.com"}, "user_email_lowercase"),
        ({"password": "a-real-hash"}, "user_only_admin_has_password"),
        ({"password": ""}, "user_only_admin_has_password"),
        ({"account_type": "admin", "cognito_sub": "x"}, "user_admin_has_no_cognito_sub"),
        ({"is_superuser": True}, "user_only_admin_is_superuser"),
        ({"account_type": "teacher", "index": "RA1"}, "user_index_only_student_or_ta"),
        ({"account_type": "admin", "index": "RA1"}, "user_index_only_student_or_ta"),
        ({"index": ""}, "user_index_alphanumeric"),
        ({"index": "ra122021"}, "user_index_alphanumeric"),
        ({"cognito_sub": ""}, "user_cognito_sub_not_empty"),
    ],
)
def test_database_refuses_bad_data(make_user, changes, rule):
    user = make_user()

    with pytest.raises(IntegrityError, match=rule):
        User.objects.filter(pk=user.pk).update(**changes)


@pytest.mark.parametrize("index", ["RA 122021", "RA12/2021", "RA-12", "Č12", "\u041012"])
def test_index_allows_only_letters_a_to_z_and_digits(make_user, index):
    # "\u0410" is the Cyrillic letter that looks like A
    with pytest.raises(IntegrityError, match="user_index_alphanumeric"):
        make_user(index=index)


def test_bad_index_gives_a_readable_message(db):
    user = User(
        email="ana@example.com",
        password="!",
        first_name="Ana",
        last_name="Anić",
        account_type="student",
        index="RA 12/2021",
    )

    with pytest.raises(ValidationError, match="only letters A-Z and digits"):
        user.clean()
        user.validate_constraints()


@pytest.mark.parametrize("account_type", ["student", "ta"])
def test_students_and_tas_can_have_an_index(make_user, account_type):
    assert make_user(account_type=account_type, index="0122021").index == "0122021"


@pytest.mark.parametrize(
    ("field", "value"),
    [("email", "same@example.com"), ("cognito_sub", "same"), ("index", "SAME1")],
)
def test_unique_fields(make_user, field, value):
    make_user(**{field: value})

    with pytest.raises(IntegrityError, match=f"accounts_user_{field}_key"):
        make_user(**{field: value})
