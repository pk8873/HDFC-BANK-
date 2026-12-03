from django.contrib import admin
from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("application_id", "full_name", "phone", "banking_role", "purpose", "created_at")
    list_filter = ("banking_role", "banking_area", "banking_exposure", "purpose", "created_at")
    search_fields = ("full_name", "email", "phone", "application_id", "preferred_location")
    readonly_fields = ("application_id", "created_at")
