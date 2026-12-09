

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserChangeForm

from .models import User, Doctor, Patient, Specialty
from .forms import DoctorCreationForm, PatientCreationForm


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    pass


@admin.register(Doctor)
class DoctorAdmin(UserAdmin):
    add_form = DoctorCreationForm
    form = UserChangeForm
    model = Doctor

    list_filter = ('specialties',)

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations du médecin', {
            'fields': (
                'first_name',
                'last_name',
                'email',
                'license_number',
                'phone',
                'specialties',
            )
        }),
    )


@admin.register(Patient)
class PatientAdmin(UserAdmin):
    add_form = PatientCreationForm
    form = UserChangeForm
    model = Patient

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations du patient', {
            'fields': (
                'first_name',
                'last_name',
                'email',
                'national_id',
                'phone',
                'birth_date',
            )
        }),
    )


admin.site.register(Specialty)
