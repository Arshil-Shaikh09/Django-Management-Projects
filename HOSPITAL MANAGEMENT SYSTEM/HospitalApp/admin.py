
from django.contrib import admin
from .models import (
    Department,
    Doctor,
    Patient,
    Appointment,
    MedicalRecord,
    Prescription,
    Billing,
)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description')
    search_fields = ('name',)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'first_name', 'last_name',
        'email', 'phone_number', 'specialization', 'department'
    )
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ('department', 'specialization')


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'first_name', 'last_name',
        'email', 'phone_number', 'age', 'gender'
    )
    search_fields = ('first_name', 'last_name', 'email', 'phone_number')
    list_filter = ('gender',)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'patient', 'doctor',
        'appointment_date', 'appointment_time', 'status'
    )
    search_fields = ('patient__first_name', 'doctor__first_name')
    list_filter = ('status', 'appointment_date')


@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'record_date')
    search_fields = ('patient__first_name', 'diagnosis')


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'medical_record', 'medicine_name', 'dosage', 'duration'
    )
    search_fields = ('medicine_name',)


@admin.register(Billing)
class BillingAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'patient', 'appointment',
        'amount', 'payment_status', 'billing_date'
    )
    search_fields = ('patient__first_name',)
    list_filter = ('payment_status', 'billing_date')
