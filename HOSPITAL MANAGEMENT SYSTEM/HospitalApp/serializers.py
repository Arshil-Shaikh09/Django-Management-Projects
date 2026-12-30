
from rest_framework import serializers
from django.utils import timezone

from .models import (
    Department,
    Doctor,
    Patient,
    Appointment,
    MedicalRecord,
    Prescription,
    Billing,
)


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'


class DoctorSerializer(serializers.ModelSerializer):
    def validate_email(self, value):
        if not value.endswith('@gmail.com'):
            raise serializers.ValidationError(
                "Email must end with @gmail.com."
            )
        return value

    class Meta:
        model = Doctor
        fields = '__all__'


class PatientSerializer(serializers.ModelSerializer):
    def validate_age(self, value):
        if value < 1 or value > 100:
            raise serializers.ValidationError(
                "Age must be between 1 and 100."
            )
        return value

    class Meta:
        model = Patient
        fields = '__all__'


class AppointmentSerializer(serializers.ModelSerializer):
    def validate_appointment_date(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError(
                "Appointment date cannot be in the past."
            )
        return value

    class Meta:
        model = Appointment
        fields = '__all__'


class MedicalRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalRecord
        fields = '__all__'


class PrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescription
        fields = '__all__'


class BillingSerializer(serializers.ModelSerializer):
    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Billing amount must be greater than zero."
            )
        return value

    class Meta:
        model = Billing
        fields = '__all__'
