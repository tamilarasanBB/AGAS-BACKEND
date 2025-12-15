from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from master.serializers import *

class DietFoodsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DietFoodsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["diettype"] = str(instance.diettype) if  instance.diettype else None

        return rep


class DietFoodsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DietFoodsLive  # Replace with your model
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


class DietFoodsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DietFoodsTemp
        fields = "__all__"
        
class DietFoodsLiveSerializerView(serializers.ModelSerializer):

    diettype = serializers.StringRelatedField()

    class Meta:
        model = DietFoodsLive
        exclude = ["branch"]

class DietFoodsTempSerializerView(serializers.ModelSerializer):

    diettype = serializers.StringRelatedField()

    class Meta:
        model = DietFoodsTemp
        fields = "__all__"


class DietFoodsTempPASerializer(serializers.ModelSerializer):
    diettype = DietTypeMasterLiveSerializer()

    class Meta:
        model = DietFoodsTemp
        fields = "__all__"

class DietFoodsLiveViewSerializer(serializers.ModelSerializer):
    diettype = DietTypeMasterLiveSerializer()

    class Meta:
        model = DietFoodsLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class DoctorPrescriptionLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorPrescriptionLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["consultant"] = str(instance.consultant) if  instance.consultant else None
        rep["diet_type"] = str(instance.diet_type) if  instance.diet_type else None

        return rep


class DoctorPrescriptionExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorPrescriptionLive  # Replace with your model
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


class DoctorPrescriptionTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorPrescriptionTemp
        fields = "__all__"
        
class DoctorPrescriptionLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()
    diet_type = serializers.StringRelatedField()

    class Meta:
        model = DoctorPrescriptionLive
        exclude = ["branch"]

class DoctorPrescriptionTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()
    diet_type = serializers.StringRelatedField()

    class Meta:
        model = DoctorPrescriptionTemp
        fields = "__all__"


class DoctorPrescriptionTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    consultant = DoctorTableLiveSerializer()
    diet_type = DietTypeMasterLiveSerializer()

    class Meta:
        model = DoctorPrescriptionTemp
        fields = "__all__"

class DoctorPrescriptionLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    consultant = DoctorTableLiveSerializer()
    diet_type = DietTypeMasterLiveSerializer()

    class Meta:
        model = DoctorPrescriptionLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from diet.serializers import *

class FoodChartLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = FoodChartLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["food"] = str(instance.food) if  instance.food else None

        return rep


class FoodChartExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodChartLive  # Replace with your model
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


class FoodChartTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = FoodChartTemp
        fields = "__all__"
        
class FoodChartLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    food = serializers.StringRelatedField()

    class Meta:
        model = FoodChartLive
        exclude = ["branch"]

class FoodChartTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    food = serializers.StringRelatedField()

    class Meta:
        model = FoodChartTemp
        fields = "__all__"


class FoodChartTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    food = DietFoodsLiveSerializer()

    class Meta:
        model = FoodChartTemp
        fields = "__all__"

class FoodChartLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    food = DietFoodsLiveSerializer()

    class Meta:
        model = FoodChartLive
        fields = "__all__"

