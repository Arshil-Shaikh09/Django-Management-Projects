from rest_framework import serializers
from .models import Employee, Attendance


class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = '__all__'

    def validate_email(self, value):
        if not value.endswith('@gmail.com'):
            raise serializers.ValidationError(
                "Only Gmail email addresses are allowed."
            )
        return value

    def validate_first_name(self, value):
        if not value.isalpha():
            raise serializers.ValidationError(
                "First name must contain only letters."
            )
        return value


class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Attendance
        fields = '__all__'

    def validate(self, data):
        check_in = data.get('check_in')
        check_out = data.get('check_out')

        if check_in and check_out and check_out <= check_in:
            raise serializers.ValidationError(
                "Check-out time must be after check-in time."
            )

        return data