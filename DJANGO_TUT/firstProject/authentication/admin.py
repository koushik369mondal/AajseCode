from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Author


@admin.register(Author)
class AuthorAdmin(UserAdmin):
    list_display = ("username", "email", "name", "subtitle", "is_staff")
    fieldsets = UserAdmin.fieldsets + (
        ("Author Profile", {"fields": ("name", "subtitle", "biography", "image")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Author Profile", {"fields": ("name", "subtitle", "biography", "image")}),
    )
