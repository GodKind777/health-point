from django.contrib import admin
from .models import Appointment, ContactMessage

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient_name', 'doctor', 'date', 'time', 'status', 'patient_phone', 'created_at')
    list_filter = ('status', 'doctor', 'date')
    search_fields = ('patient_name', 'patient_email', 'patient_phone', 'reason')
    list_editable = ('status',)
    ordering = ('-date', '-time')
    date_hierarchy = 'date'

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    ordering = ('-created_at',)

admin.site.site_header = "HealthPoint Clinic Admin"
admin.site.site_title = "HealthPoint Clinic"
admin.site.index_title = "Clinic Management Dashboard"
