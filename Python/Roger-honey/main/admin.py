from django.contrib import admin

from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("full_name", "topic", "email", "status", "created_at")
    list_filter = ("status", "topic", "created_at")
    search_fields = ("full_name", "email", "phone", "order_number", "message")
    readonly_fields = ("created_at", "updated_at")
    list_select_related = False
    date_hierarchy = "created_at"
    ordering = ("-created_at",)
    list_per_page = 25
    fieldsets = (
        ("Дані заявника", {"fields": ("full_name", "email", "phone")}),
        ("Деталі скарги", {"fields": ("topic", "order_number", "message")}),
        ("Опрацювання", {"fields": ("status", "created_at", "updated_at")}),
    )
