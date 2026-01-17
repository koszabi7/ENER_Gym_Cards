from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'gym_name', 'preferred_time', 'email', 'created_at')
    list_filter = ('gym_name', 'preferred_time')
    search_fields = ('name', 'email', 'gym_name')