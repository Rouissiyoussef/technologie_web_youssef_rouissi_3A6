from django.contrib import admin

from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "appointment_date",
        "doctor",
        "patient",
        "reason",
        "status",
        "duration_minutes",
    )
    list_filter = ("status", "appointment_date", "doctor")
    search_fields = (
        "doctor__username",
        "doctor__first_name",
        "doctor__last_name",
        "patient__username",
        "patient__first_name",
        "patient__last_name",
        "patient__national_id",
        "reason",
    )
    ordering = ("appointment_date",)
    list_select_related = ("doctor", "patient")
    autocomplete_fields = ("doctor", "patient")
    readonly_fields = ("created_at", "updated_at")