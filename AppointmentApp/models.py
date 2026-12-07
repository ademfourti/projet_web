from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirme'
        CANCELLED = 'CANCELLED', 'Annule'

    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctor = models.ForeignKey(
        'AccountApp.Doctor',
        on_delete=models.CASCADE,
        related_name='appointments',
    )
    patient = models.ForeignKey(
        'AccountApp.Patient',
        on_delete=models.CASCADE,
        related_name='appointments',
    )
    appointment_date = models.DateTimeField()

    class Meta:
        ordering = ('-appointment_date',)
        constraints = [
            models.UniqueConstraint(
                fields=('doctor', 'appointment_date'),
                name='unique_doctor_appointment',
            ),
        ]

    def __str__(self):
        return f'{self.patient} - {self.doctor} - {self.appointment_date:%d/%m/%Y %H:%M}'

    def clean(self):
        super().clean()
        if self.appointment_date is None:
            return

        date_changed = True
        if self.pk:
            original = Appointment.objects.filter(pk=self.pk).values_list(
                'appointment_date',
                flat=True,
            ).first()
            date_changed = original != self.appointment_date

        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError({
                'appointment_date':
                    'La date du rendez-vous doit etre posterieure a la date et heure actuelles.',
            })