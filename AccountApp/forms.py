
from django.contrib.auth.forms import UserCreationForm
from django import forms

from .models import Doctor, Patient, Specialty


# Form de création d'un médecin
class DoctorCreationForm(UserCreationForm):

    class Meta:
        model = Doctor
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'license_number',
            'phone',
            'specialties',
        )


# Form de création d'un patient
class PatientCreationForm(UserCreationForm):

    class Meta:
        model = Patient
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'national_id',
            'phone',
            'birth_date',
        )


# Form de création d'une spécialité
class SpecialtyForm(forms.ModelForm):

    class Meta:
        model = Specialty
        fields = ('name',)

