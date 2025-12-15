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


class FileTitleMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileTitleMaster
        fields = "__all__"

class HRShiftMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = HRShiftMasterLive
        fields = "__all__"

class LeaveMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveMaster
        fields = "__all__"

class EmployeeAttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeAttendance
        fields = "__all__"

class EmployeeBankDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeBankDetail
        fields = "__all__"

class EmployeePermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeePermission
        fields = "__all__"

class UploadDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadDocument
        fields = "__all__"

class EmployeePaymentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeePaymentDetail
        fields = "__all__"

class EmployeeSalaryStructureSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeSalaryStructure
        fields = "__all__"

class TrainingEvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingEvaluation
        fields = "__all__"

class ShiftAssignLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShiftAssignLive
        fields = "__all__"

class EmployeeDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeDetail
        fields = "__all__"

class EmployeeLeavesSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeLeaves
        fields = "__all__"
