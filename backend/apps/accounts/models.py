from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from django.db.models import Q
from django.db.models.functions import Lower

from .managers import UserManager


class AccountType(models.TextChoices):
    ADMIN = "admin", "Admin"
    STUDENT = "student", "Student"
    TA = "ta", "TA"
    TEACHER = "teacher", "Teacher"


class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True)
    # The user's permanent ID in Cognito. The Admin has none.
    cognito_sub = models.CharField(max_length=255, unique=True, null=True, blank=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    # Student index number, e.g. RA122021
    index = models.CharField(max_length=30, unique=True, null=True, blank=True)
    account_type = models.CharField(max_length=10, choices=AccountType)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    class Meta:
        constraints = [
            models.CheckConstraint(
                name="user_account_type_valid",
                condition=Q(account_type__in=AccountType.values),
            ),
            models.CheckConstraint(
                name="user_email_lowercase",
                condition=Q(email=Lower("email")),
            ),
            # "!" marks a password that can never be used
            models.CheckConstraint(
                name="user_only_admin_has_password",
                condition=Q(account_type=AccountType.ADMIN) | Q(password__startswith="!"),
            ),
            models.CheckConstraint(
                name="user_admin_has_no_cognito_sub",
                condition=~Q(account_type=AccountType.ADMIN) | Q(cognito_sub__isnull=True),
            ),
            models.CheckConstraint(
                name="user_only_admin_is_superuser",
                condition=Q(account_type=AccountType.ADMIN) | Q(is_superuser=False),
            ),
            models.CheckConstraint(
                name="user_index_only_student_or_ta",
                condition=Q(account_type__in=[AccountType.STUDENT, AccountType.TA])
                | Q(index__isnull=True),
                violation_error_message="Only students and TAs can have an index.",
            ),
            models.CheckConstraint(
                name="user_index_alphanumeric",
                condition=Q(index__regex=r"^[A-Z0-9]+$"),
                violation_error_message="The index can contain only letters A-Z and digits.",
            ),
            models.CheckConstraint(
                name="user_cognito_sub_not_empty",
                condition=~Q(cognito_sub=""),
            ),
        ]

    @property
    def is_staff(self):
        """Django asks this before letting a user into the admin panel."""
        return self.account_type == AccountType.ADMIN

    def clean(self):
        super().clean()
        self.email = self.email.lower()
        self.index = self.index.upper() if self.index else None
        self.cognito_sub = self.cognito_sub or None
