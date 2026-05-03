from rest_framework import serializers
from .models import Doctor,Patient,Medicine,Appointments,Billing,User_register

class DoctorSerializers(serializers.ModelSerializer):
    class Meta:
        model=Doctor
        fields='__all__'
class PatientSerializers(serializers.ModelSerializer):
    class Meta:
        model=Patient
        fields='__all__'

class MedicineSerializers(serializers.ModelSerializer):
    class Meta:
        model=Medicine
        fields='__all__'
class AppointmentsSerializers(serializers.ModelSerializer):
    class Meta:
        model=Appointments
        fields='__all__'
class BillingSerializers(serializers.ModelSerializer):
    class Meta:
        model=Billing
        fields='__all__'
class User_registerSerializers(serializers.ModelSerializer):
    class Meta:
        model=User_register
        fields='__all__'







