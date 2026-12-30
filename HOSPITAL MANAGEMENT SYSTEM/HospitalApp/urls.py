
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    DepartmentViewSet,
    DoctorViewSet,
    PatientViewSet,
    AppointmentViewSet,
    MedicalRecordViewSet,
    PrescriptionViewSet,
    BillingViewSet,
)

router = DefaultRouter()

router.register('departments', DepartmentViewSet)
router.register('doctors', DoctorViewSet)
router.register('patients', PatientViewSet)
router.register('appointments', AppointmentViewSet)
router.register('medical-records', MedicalRecordViewSet)
router.register('prescriptions', PrescriptionViewSet)
router.register('billings', BillingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
