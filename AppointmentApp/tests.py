from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from AccountApp.models import Doctor, Patient
from .models import Appointment


class AppointmentModelTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create_user(
            username='doctor_rdv',
            password='test-password',
            license_number='654321',
            phone='22112233',
            first_name='Nadia',
            last_name='Hamdi',
        )
        self.patient = Patient.objects.create_user(
            username='patient_rdv',
            password='test-password',
            national_id='87654321',
            phone='21112233',
            birth_date='1990-01-01',
            first_name='Mouna',
            last_name='Ayari',
        )

    def test_future_appointment_is_valid(self):
        appointment = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=2),
            reason='Consultation',
        )

        appointment.full_clean()

    def test_past_appointment_can_be_modified(self):
        appointment = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() - timedelta(days=2),
            reason='Consultation passée',
        )
        appointment.reason = 'Ordonnance ajoutée'
        appointment.full_clean()

    def test_changing_future_appointment_to_past_is_rejected(self):
        appointment = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            appointment_date=timezone.now() + timedelta(days=2),
            reason='Consultation',
        )
        appointment.appointment_date = timezone.now() - timedelta(hours=1)

        with self.assertRaises(ValidationError):
            appointment.full_clean()
