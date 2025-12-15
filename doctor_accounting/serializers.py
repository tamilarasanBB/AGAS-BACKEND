from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from master.serializers import *

class DoctorAccountingLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorAccountingLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None
        rep["tariff_id"] = str(instance.tariff_id) if  instance.tariff_id else None
        rep["doctor_id"] = str(instance.doctor_id) if  instance.doctor_id else None

        return rep


class DoctorAccountingExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorAccountingLive  # Replace with your model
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


class DoctorAccountingTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorAccountingTemp
        fields = "__all__"
        
class DoctorAccountingLiveSerializerView(serializers.ModelSerializer):

    service_name = serializers.StringRelatedField()
    tariff_id = serializers.StringRelatedField()
    doctor_id = serializers.StringRelatedField()

    class Meta:
        model = DoctorAccountingLive
        exclude = ["branch"]

class DoctorAccountingTempSerializerView(serializers.ModelSerializer):

    service_name = serializers.StringRelatedField()
    tariff_id = serializers.StringRelatedField()
    doctor_id = serializers.StringRelatedField()

    class Meta:
        model = DoctorAccountingTemp
        fields = "__all__"


class DoctorAccountingTempPASerializer(serializers.ModelSerializer):
    service_name = ServiceMasterLiveSerializer()
    tariff_id = TariffMasterLiveSerializer()
    doctor_id = DoctorTableLiveSerializer()

    class Meta:
        model = DoctorAccountingTemp
        fields = "__all__"

class DoctorAccountingLiveViewSerializer(serializers.ModelSerializer):
    service_name = ServiceMasterLiveSerializer()
    tariff_id = TariffMasterLiveSerializer()
    doctor_id = DoctorTableLiveSerializer()

    class Meta:
        model = DoctorAccountingLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class DoctorAccountingTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorAccountingTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None
        rep["service_charge"] = str(instance.service_charge) if  instance.service_charge else None

        return rep


class DoctorAccountingTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorAccountingTempLive  # Replace with your model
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


class DoctorAccountingTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorAccountingTempTemp
        fields = "__all__"
        
class DoctorAccountingTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()
    service_charge = serializers.StringRelatedField()

    class Meta:
        model = DoctorAccountingTempLive
        exclude = ["branch"]

class DoctorAccountingTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()
    service_charge = serializers.StringRelatedField()

    class Meta:
        model = DoctorAccountingTempTemp
        fields = "__all__"


class DoctorAccountingTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    service_name = ServiceMasterLiveSerializer()
    service_charge = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = DoctorAccountingTempTemp
        fields = "__all__"

class DoctorAccountingTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    service_name = ServiceMasterLiveSerializer()
    service_charge = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = DoctorAccountingTempLive
        fields = "__all__"

