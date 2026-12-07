from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0
    fields = (
        'appointment_date',
        'doctor',
        'duration_minutes',
        'status',
        'reason',
        'prescription',
    )
    readonly_fields = ('created_at', 'updated_at')


class AppointmentDateFilter(admin.SimpleListFilter):
    title = 'date du rendez-vous'
    parameter_name = 'appointment_period'

    def lookups(self, request, model_admin):
        return (
            ('today', "Aujourd'hui"),
            ('week', 'Cette semaine'),
            ('upcoming', 'A venir'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'week':
            week_end = today + timedelta(days=6)
            return queryset.filter(
                appointment_date__date__gte=today,
                appointment_date__date__lte=week_end,
            )
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)
        return queryset


@admin.action(description='Confirmer les rendez-vous selectionnes')
def confirm_appointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.action(description='Annuler les rendez-vous selectionnes')
def cancel_appointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CANCELLED)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'appointment_date',
        'doctor',
        'patient',
        'duration_minutes',
        'status',
    )
    list_filter = ('status', 'doctor', AppointmentDateFilter)
    search_fields = (
        'patient__last_name',
        'patient__national_id',
        'doctor__last_name',
        'doctor__license_number',
    )
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')
    autocomplete_fields = ('doctor', 'patient')
    actions = [confirm_appointments, cancel_appointments]
    fieldsets = (
        ('Participants', {
            'fields': ('doctor', 'patient'),
        }),
        ('Planification', {
            'fields': ('appointment_date', 'duration_minutes', 'status'),
        }),
        ('Dossier', {
            'fields': ('reason', 'prescription'),
        }),
        ('Suivi', {
            'fields': ('created_at', 'updated_at'),
        }),
    )
