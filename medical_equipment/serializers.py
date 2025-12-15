from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from master.serializers import *

class MaintenanceDetailsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = MaintenanceDetailsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["schedule_name"] = str(instance.schedule_name) if  instance.schedule_name else None

        return rep


class MaintenanceDetailsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MaintenanceDetailsLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class MaintenanceDetailsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = MaintenanceDetailsTemp
        fields = "__all__"
        
class MaintenanceDetailsLiveSerializerView(serializers.ModelSerializer):

    schedule_name = serializers.StringRelatedField()

    class Meta:
        model = MaintenanceDetailsLive
        exclude = ["branch"]

class MaintenanceDetailsTempSerializerView(serializers.ModelSerializer):

    schedule_name = serializers.StringRelatedField()

    class Meta:
        model = MaintenanceDetailsTemp
        fields = "__all__"


class MaintenanceDetailsTempPASerializer(serializers.ModelSerializer):
    schedule_name = ScheduleMasterLiveSerializer()

    class Meta:
        model = MaintenanceDetailsTemp
        fields = "__all__"

class MaintenanceDetailsLiveViewSerializer(serializers.ModelSerializer):
    schedule_name = ScheduleMasterLiveSerializer()

    class Meta:
        model = MaintenanceDetailsLive
        fields = "__all__"



class UnplannedMaintenanceLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = UnplannedMaintenanceLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class UnplannedMaintenanceExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnplannedMaintenanceLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class UnplannedMaintenanceTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = UnplannedMaintenanceTemp
        fields = "__all__"
        
class UnplannedMaintenanceLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = UnplannedMaintenanceLive
        exclude = ["branch"]

class UnplannedMaintenanceTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = UnplannedMaintenanceTemp
        fields = "__all__"


class UnplannedMaintenanceTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = UnplannedMaintenanceTemp
        fields = "__all__"

class UnplannedMaintenanceLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = UnplannedMaintenanceLive
        fields = "__all__"



class PreventMaintenanceLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreventMaintenanceLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PreventMaintenanceExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreventMaintenanceLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PreventMaintenanceTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreventMaintenanceTemp
        fields = "__all__"
        
class PreventMaintenanceLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = PreventMaintenanceLive
        exclude = ["branch"]

class PreventMaintenanceTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = PreventMaintenanceTemp
        fields = "__all__"


class PreventMaintenanceTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PreventMaintenanceTemp
        fields = "__all__"

class PreventMaintenanceLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreventMaintenanceLive
        fields = "__all__"



class ValidationCalibrationLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ValidationCalibrationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ValidationCalibrationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ValidationCalibrationLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ValidationCalibrationTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ValidationCalibrationTemp
        fields = "__all__"
        
class ValidationCalibrationLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')


    class Meta:
        model = ValidationCalibrationLive
        exclude = ["branch"]

class ValidationCalibrationTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')


    class Meta:
        model = ValidationCalibrationTemp
        fields = "__all__"


class ValidationCalibrationTempPASerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ValidationCalibrationTemp
        fields = "__all__"

class ValidationCalibrationLiveViewSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ValidationCalibrationLive
        fields = "__all__"

