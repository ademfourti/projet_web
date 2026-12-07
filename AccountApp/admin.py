from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

from .models import Doctor, Patient, Specialty
from AppointmentApp.admin import AppointmentInline


User = get_user_model()


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('license_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    filter_horizontal = ('specialties',)
    fieldsets = (
        ('Compte', {
            'fields': (
                'username',
                'first_name',
                'last_name',
                'email',
                'is_active',
            ),
        }),
        ('Medecin', {
            'fields': ('license_number', 'phone', 'specialties'),
        }),
    )
    add_fieldsets = fieldsets

    def get_readonly_fields(self, request, obj=None):
        return ('license_number',) if obj else ()


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        'last_name',
        'first_name',
        'national_id',
        'phone',
        'birth_date',
    )
    list_filter = ()
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    inlines = [AppointmentInline]
    fieldsets = (
        ('Compte', {
            'fields': (
                'username',
                'first_name',
                'last_name',
                'email',
                'is_active',
            ),
        }),
        ('Patient', {
            'fields': ('national_id', 'phone', 'birth_date'),
        }),
    )
    add_fieldsets = fieldsets

    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {
            'fields': ('first_name', 'last_name', 'email'),
        }),
    )
