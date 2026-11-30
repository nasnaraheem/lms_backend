from rest_framework import serializers
from enrollment_management.models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):

    class Mete:

        model=Enrollment
        fields="__all__"
        read_only_fields=[fields]