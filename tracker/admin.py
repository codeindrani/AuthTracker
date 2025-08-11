from django.contrib import admin

# Register your models here.
from .models import UserLoginAttempt

@admin.register(UserLoginAttempt)
class UserLoginAttemptAdmin(admin.ModelAdmin):
    list_display = ('username', 'ip_address', 'timestamp', 'success')