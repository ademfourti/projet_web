from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from .models import Doctor, Patient, Specialty


class AccountModelsTests(TestCase):
    def test_specialty_is_created_and_linked_to_doctor(self):
        specialty = Specialty.objects.create(name='Cardiologie')
        doctor = Doctor.objects.create_user(
            username='doctor_test',
            password='test-password',
            first_name='Sara',
            last_name='Ben Ali',
            license_number='123456',
            phone='22112233',
        )
        doctor.specialties.add(specialty)

        self.assertIn(doctor, specialty.doctors.all())

    def test_birth_date_must_be_in_the_past(self):
        patient = Patient(
            username='patient_test',
            first_name='Ali',
            last_name='Trabelsi',
            national_id='12345678',
            phone='21112233',
            birth_date=timezone.localdate() + timedelta(days=1),
        )

        with self.assertRaises(ValidationError):
            patient.full_clean()
