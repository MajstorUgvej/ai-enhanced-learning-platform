from django.contrib import admin
from django.contrib.auth.models import Group

from .models import User

# We don't use groups
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Read-only until M1, when changes go through services."""

    list_display = ["last_name", "first_name", "email", "account_type", "index", "is_active"]
    list_filter = ["account_type", "is_active"]
    search_fields = ["first_name", "last_name", "email", "index"]
    ordering = ["last_name", "first_name"]
    fields = readonly_fields = [
        "first_name",
        "last_name",
        "email",
        "account_type",
        "index",
        "cognito_sub",
        "is_active",
        "last_login",
        "created_at",
    ]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
