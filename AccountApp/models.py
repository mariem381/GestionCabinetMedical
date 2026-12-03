
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone


# Modèle User
class User(AbstractUser):
    pass


# Modèle Specialty
class Specialty(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Spécialité"
        verbose_name_plural = "Spécialités"

    def __str__(self):
        return self.name


# Validateur du numéro de téléphone
phone_validator = RegexValidator(
    regex=r"^\d{8}$",
    message="Le téléphone doit contenir 8 chiffres."
)


# Modèle Doctor
class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone = models.CharField(
        max_length=8,
        validators=[phone_validator]
    )

    specialties = models.ManyToManyField(Specialty)

    class Meta:
        verbose_name = "Médecin"
        verbose_name_plural = "Médecins"

    def __str__(self):
        return self.get_full_name() or self.username


# Validation de la date de naissance
def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError(
            "La date de naissance doit être antérieure à aujourd’hui."
        )


# Modèle Patient
class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[
            RegexValidator(
                r"^\d{8}$",
                message="La CIN doit contenir 8 chiffres."
            )
        ]
    )

    phone = models.CharField(
        max_length=8,
        validators=[phone_validator]
    )

    birth_date = models.DateField(
        validators=[validate_past_date]
    )

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    def __str__(self):
        return self.get_full_name() or self.username
