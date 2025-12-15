from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer
from django.core.exceptions import ValidationError


def validate_unique_active_field(model, field_name, field_value, branch):
    """
    Validate if a field's value already exists in the given model
    and if the associated record is not deactivated.
    Additionally, ensures the record belongs to the correct branch.
    """
    if field_value:
        # Build the filter condition dynamically using the field_name and include the branch
        filter_kwargs = {
            field_name: field_value,
            'is_deactivate': False,
            'branch_id': branch  # Assuming `branch` is a foreign key field in the model
        }

        existing_record = model.objects.filter(**filter_kwargs).first()

        if existing_record:
            raise ValidationError(f"An active record with {field_name} '{field_value}' already exists in the specified branch.")


class OPNurseSerializer(serializers.ModelSerializer):
    class Meta:
        model = OPNurse
        fields = "__all__"

class SurgicalSafetyChecklistIdentityChoicesSerializer(serializers.ModelSerializer):
    class Meta:
        model = SurgicalSafetyChecklistIdentityChoices
        fields = "__all__"

class AdmittedOTBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmittedOTBooking
        fields = "__all__"

class AvailableDayScheduleMasterTempSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvailableDayScheduleMasterTemp
        fields = "__all__"

class OPDoctorsSerializer(serializers.ModelSerializer):
    class Meta:
        model = OPDoctors
        fields = "__all__"

class ClinicalNotesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClinicalNotes
        fields = "__all__"

class ConsultantNotesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultantNotes
        fields = "__all__"

class NurseNotesSerializer(serializers.ModelSerializer):
    class Meta:
        model = NurseNotes
        fields = "__all__"

class PostAnaesthesiaMonitoringRecordsheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheet
        fields = "__all__"

class PreOperatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreOperating
        fields = "__all__"

class SurgicalSafetyChecklistSerializer(serializers.ModelSerializer):
    class Meta:
        model = SurgicalSafetyChecklist
        fields = "__all__"
