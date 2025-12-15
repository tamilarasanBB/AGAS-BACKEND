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


class BloodComponentsDaysChoicesSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodComponentsDaysChoices
        fields = "__all__"

class BloodServiceMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodServiceMaster
        fields = "__all__"

class DonorTypeMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorTypeMaster
        fields = "__all__"

class BloodComponentSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodComponent
        fields = "__all__"

class BloodComponentsMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodComponentsMaster
        fields = "__all__"

class BloodStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodStock
        fields = "__all__"

class CollectBloodEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = CollectBloodEntry
        fields = "__all__"

class CollectPlateletEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = CollectPlateletEntry
        fields = "__all__"

class DonorResultDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorResultDetail
        fields = "__all__"

class BloodDiscardSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodDiscard
        fields = "__all__"

class ComponentSeparationChildSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentSeparationChild
        fields = "__all__"

class ComponentsStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentsStock
        fields = "__all__"

class ExternalBloodIssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExternalBloodIssue
        fields = "__all__"

class BloodIssueMainSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodIssueMain
        fields = "__all__"

class InternalBloodIssueSerializer(serializers.ModelSerializer):
    class Meta:
        model = InternalBloodIssue
        fields = "__all__"

class BloodRequestWardSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodRequestWard
        fields = "__all__"

class ComponentSeparationParentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentSeparationParent
        fields = "__all__"

class ExternalBloodRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExternalBloodRequest
        fields = "__all__"

class DonorRegistrationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorRegistrations
        fields = "__all__"

class DonorVisitSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorVisit
        fields = "__all__"
