from django.contrib import admin
from .models import Application
@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display=("application_id","full_name","phone","payment_status","created_at")
    list_filter=("payment_status","created_at")
    search_fields=("full_name","email","phone","application_id")
    readonly_fields=("application_id","created_at","payment_id","payment_order_id")
