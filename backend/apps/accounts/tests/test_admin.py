import pytest
from django.urls import reverse

from .conftest import PASSWORD

LOGIN = "/admin/login/"
HOME = "/admin/"
USERS = "/admin/accounts/user/"


def log_in(client, email, password=PASSWORD):
    return client.post(f"{LOGIN}?next={HOME}", {"username": email, "password": password})


def test_admin_logs_in_with_email_and_password(client, admin):
    assert log_in(client, admin.email).url == HOME
    assert client.get(HOME).status_code == 200


def test_deactivated_admin_cannot_log_in(client, admin):
    admin.is_active = False
    admin.save()

    log_in(client, admin.email)

    assert client.get(HOME).status_code == 302


def test_deactivating_an_admin_ends_the_open_session(client, admin):
    log_in(client, admin.email)
    admin.is_active = False
    admin.save()

    assert client.get(HOME).status_code == 302


@pytest.mark.parametrize("account_type", ["student", "ta", "teacher"])
def test_only_the_admin_enters_the_panel(client, make_user, account_type):
    # force_login skips the password, which these users don't have
    client.force_login(make_user(account_type=account_type))

    response = client.get(HOME)

    assert response.status_code == 302
    assert response.url.startswith(LOGIN)


def test_users_are_sorted_by_last_name(client, admin, make_user):
    make_user(first_name="Ana", last_name="Zorić")
    make_user(first_name="Zoran", last_name="Babić")
    client.force_login(admin)

    page = client.get(USERS).content.decode()

    assert page.index("Babić") < page.index("Zorić")


def test_search_by_index(client, admin, make_user):
    make_user(last_name="Zorić", index="RA12021")
    make_user(last_name="Babić", index="RA22021")
    client.force_login(admin)

    page = client.get(USERS, {"q": "ra12021"}).content.decode()

    assert "Zorić" in page
    assert "Babić" not in page


def test_user_page_never_shows_the_password_hash(client, admin):
    client.force_login(admin)

    page = client.get(reverse("admin:accounts_user_change", args=[admin.pk])).content.decode()

    assert admin.email in page
    assert admin.password not in page
    assert "pbkdf2" not in page


def test_users_are_read_only(client, admin, make_user):
    user = make_user()
    client.force_login(admin)

    assert client.get(f"{USERS}add/").status_code == 403
    assert client.post(f"{USERS}{user.pk}/change/", {"last_name": "New"}).status_code == 403
    assert client.post(f"{USERS}{user.pk}/delete/", {"post": "yes"}).status_code == 403
    user.refresh_from_db()
    assert user.last_name == "Anić"


def test_groups_page_is_hidden(client, admin):
    client.force_login(admin)

    assert client.get("/admin/auth/group/").status_code == 404
