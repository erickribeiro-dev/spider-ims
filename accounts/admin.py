from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


# Register the custom User model with Django's admin interface
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    pass
