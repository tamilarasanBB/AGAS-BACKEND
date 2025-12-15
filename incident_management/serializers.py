from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class IncidentTypeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IncidentTypeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class IncidentTypeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncidentTypeMasterLive  # Replace with your model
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


class IncidentTypeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IncidentTypeMasterTemp
        fields = "__all__"
        
class IncidentTypeMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = IncidentTypeMasterLive
        exclude = ["branch"]

class IncidentTypeMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = IncidentTypeMasterTemp
        fields = "__all__"


class IncidentTypeMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = IncidentTypeMasterTemp
        fields = "__all__"

class IncidentTypeMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = IncidentTypeMasterLive
        fields = "__all__"



class ContributingFactorsMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ContributingFactorsMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ContributingFactorsMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContributingFactorsMasterLive  # Replace with your model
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


class ContributingFactorsMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ContributingFactorsMasterTemp
        fields = "__all__"
        
class ContributingFactorsMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = ContributingFactorsMasterLive
        exclude = ["branch"]

class ContributingFactorsMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = ContributingFactorsMasterTemp
        fields = "__all__"


class ContributingFactorsMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ContributingFactorsMasterTemp
        fields = "__all__"

class ContributingFactorsMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ContributingFactorsMasterLive
        fields = "__all__"


from incident_management.serializers import *

class IncidentCreationFormLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IncidentCreationFormLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["incident_type"] = str(instance.incident_type) if  instance.incident_type else None

        return rep


class IncidentCreationFormExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IncidentCreationFormLive  # Replace with your model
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


class IncidentCreationFormTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IncidentCreationFormTemp
        fields = "__all__"
        
class IncidentCreationFormLiveSerializerView(serializers.ModelSerializer):

    incident_type = serializers.StringRelatedField()

    class Meta:
        model = IncidentCreationFormLive
        exclude = ["branch"]

class IncidentCreationFormTempSerializerView(serializers.ModelSerializer):

    incident_type = serializers.StringRelatedField()

    class Meta:
        model = IncidentCreationFormTemp
        fields = "__all__"


class IncidentCreationFormTempPASerializer(serializers.ModelSerializer):
    incident_type = IncidentTypeMasterLiveSerializer()

    class Meta:
        model = IncidentCreationFormTemp
        fields = "__all__"

class IncidentCreationFormLiveViewSerializer(serializers.ModelSerializer):
    incident_type = IncidentTypeMasterLiveSerializer()

    class Meta:
        model = IncidentCreationFormLive
        fields = "__all__"


from incident_management.serializers import *

class InvestigationFormLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationFormLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["incident_id"] = str(instance.incident_id) if  instance.incident_id else None
        rep["contributing_factors"] = str(instance.contributing_factors) if  instance.contributing_factors else None

        return rep


class InvestigationFormExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationFormLive  # Replace with your model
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


class InvestigationFormTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationFormTemp
        fields = "__all__"
        
class InvestigationFormLiveSerializerView(serializers.ModelSerializer):

    incident_id = serializers.StringRelatedField()
    contributing_factors = serializers.StringRelatedField()

    class Meta:
        model = InvestigationFormLive
        exclude = ["branch"]

class InvestigationFormTempSerializerView(serializers.ModelSerializer):

    incident_id = serializers.StringRelatedField()
    contributing_factors = serializers.StringRelatedField()

    class Meta:
        model = InvestigationFormTemp
        fields = "__all__"


class InvestigationFormTempPASerializer(serializers.ModelSerializer):
    incident_id = IncidentCreationFormLiveSerializer()
    contributing_factors = ContributingFactorsMasterLiveSerializer()

    class Meta:
        model = InvestigationFormTemp
        fields = "__all__"

class InvestigationFormLiveViewSerializer(serializers.ModelSerializer):
    incident_id = IncidentCreationFormLiveSerializer()
    contributing_factors = ContributingFactorsMasterLiveSerializer()

    class Meta:
        model = InvestigationFormLive
        fields = "__all__"

