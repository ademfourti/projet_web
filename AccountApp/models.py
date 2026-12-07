from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models
from django.utils import timezone


phone_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='Le numero de telephone doit contenir exactement 8 chiffres.',
)

national_id_validator = RegexValidator(
    regex=r'^\d{8}$',
    message='Le CIN doit contenir exactement 8 chiffres.',
)


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError('La date de naissance doit etre anterieure a la date du jour.')


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = 'Specialite'
        verbose_name_plural = 'Specialites'
        ordering = ('name',)

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    phone = models.CharField(
        max_length=8,
        unique=True,
        validators=[phone_validator],
    )
    specialties = models.ManyToManyField(Specialty, related_name='doctors')

    class Meta:
        verbose_name = 'Medecin'
        verbose_name_plural = 'Medecins'

    def __str__(self):
        name = f'{self.first_name} {self.last_name}'.strip()
        return name or self.username


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[national_id_validator],
    )
    phone = models.CharField(
        max_length=8,
        unique=True,
        validators=[phone_validator],
    )
    birth_date = models.DateField(validators=[validate_past_date])

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'

    def __str__(self):
        name = f'{self.first_name} {self.last_name}'.strip()
        return name or self.username
            
