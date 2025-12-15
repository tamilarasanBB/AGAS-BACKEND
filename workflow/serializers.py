from rest_framework import serializers
from mainapp.models import *
from .models import *


class UserSerializer(serializers.ModelSerializer):
    roles = serializers.StringRelatedField()
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = User
        fields = "__all__"

class SequenceSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = Sequence
        fields="__all__"


class WorkflowCategorySerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = WorkflowCategory
        fields = "__all__"


class WorkflowGroupSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = WorkflowGroup
        fields = "__all__"


class WorkflowUserGroupMappingSerializer(serializers.ModelSerializer):
    workflow_group=WorkflowGroupSerializer()
    user=UserSerializer()
    sequence=SequenceSerializer()
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = WorkflowUserGroupMapping
        fields = "__all__"


class WorkflowSetupSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = WorkflowSetup
        fields = "__all__"


class UserApprovalLimitSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserApprovalLimit
        fields = "__all__"


class ReferenceTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReferenceType
        fields = "__all__"


class ModelRegistrationSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = ModelRegistration
        fields = "__all__"

class WorkflowMappingSerializer(serializers.ModelSerializer):
    workflow=WorkflowSetupSerializer()
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = WorkflowMapping
        fields = "__all__"

    