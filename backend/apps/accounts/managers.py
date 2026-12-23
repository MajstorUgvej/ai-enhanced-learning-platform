from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **fields):
        """Without a password, the user can't log in with one (everyone except the Admin)."""
        if not email:
            raise ValueError("A user needs an email.")
        user = self.model(email=email, **fields)
        user.set_password(password)
        user.clean()
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **fields):
        """Called by `manage.py createsuperuser`."""
        return self.create_user(email, password, account_type="admin", is_superuser=True, **fields)

    def get_by_natural_key(self, email):
        """Finds the user at login. Emails are stored in lowercase."""
        return self.get(email=email.lower())
