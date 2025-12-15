from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from master.serializers import *

class CentralisedAdminViewLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CentralisedAdminViewLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["room_number"] = str(instance.room_number) if  instance.room_number else None
        rep["doc_name"] = str(instance.doc_name) if  instance.doc_name else None

        return rep


class CentralisedAdminViewExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CentralisedAdminViewLive  # Replace with your model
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


class CentralisedAdminViewTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CentralisedAdminViewTemp
        fields = "__all__"
        
class CentralisedAdminViewLiveSerializerView(serializers.ModelSerializer):

    room_number = serializers.StringRelatedField()
    doc_name = serializers.StringRelatedField()

    class Meta:
        model = CentralisedAdminViewLive
        exclude = ["branch"]

class CentralisedAdminViewTempSerializerView(serializers.ModelSerializer):

    room_number = serializers.StringRelatedField()
    doc_name = serializers.StringRelatedField()

    class Meta:
        model = CentralisedAdminViewTemp
        fields = "__all__"


class CentralisedAdminViewTempPASerializer(serializers.ModelSerializer):
    room_number = RoomNumberMasterLiveSerializer()
    doc_name = DoctorTableLiveSerializer()

    class Meta:
        model = CentralisedAdminViewTemp
        fields = "__all__"

class CentralisedAdminViewLiveViewSerializer(serializers.ModelSerializer):
    room_number = RoomNumberMasterLiveSerializer()
    doc_name = DoctorTableLiveSerializer()

    class Meta:
        model = CentralisedAdminViewLive
        fields = "__all__"


from master.serializers import *

class ReplicatedTokenMasterConfLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReplicatedTokenMasterConfLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doctor_name"] = str(instance.doctor_name) if  instance.doctor_name else None

        return rep


class ReplicatedTokenMasterConfExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReplicatedTokenMasterConfLive  # Replace with your model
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


class ReplicatedTokenMasterConfTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReplicatedTokenMasterConfTemp
        fields = "__all__"
        
class ReplicatedTokenMasterConfLiveSerializerView(serializers.ModelSerializer):

    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = ReplicatedTokenMasterConfLive
        exclude = ["branch"]

class ReplicatedTokenMasterConfTempSerializerView(serializers.ModelSerializer):

    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = ReplicatedTokenMasterConfTemp
        fields = "__all__"


class ReplicatedTokenMasterConfTempPASerializer(serializers.ModelSerializer):
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = ReplicatedTokenMasterConfTemp
        fields = "__all__"

class ReplicatedTokenMasterConfLiveViewSerializer(serializers.ModelSerializer):
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = ReplicatedTokenMasterConfLive
        fields = "__all__"


from master.serializers import *

class TokenCreationDoneLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TokenCreationDoneLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doct_name"] = str(instance.doct_name) if  instance.doct_name else None

        return rep


class TokenCreationDoneExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TokenCreationDoneLive  # Replace with your model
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


class TokenCreationDoneTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TokenCreationDoneTemp
        fields = "__all__"
        
class TokenCreationDoneLiveSerializerView(serializers.ModelSerializer):

    doct_name = serializers.StringRelatedField()

    class Meta:
        model = TokenCreationDoneLive
        exclude = ["branch"]

class TokenCreationDoneTempSerializerView(serializers.ModelSerializer):

    doct_name = serializers.StringRelatedField()

    class Meta:
        model = TokenCreationDoneTemp
        fields = "__all__"


class TokenCreationDoneTempPASerializer(serializers.ModelSerializer):
    doct_name = DoctorTableLiveSerializer()

    class Meta:
        model = TokenCreationDoneTemp
        fields = "__all__"

class TokenCreationDoneLiveViewSerializer(serializers.ModelSerializer):
    doct_name = DoctorTableLiveSerializer()

    class Meta:
        model = TokenCreationDoneLive
        fields = "__all__"


from master.serializers import *

class TokenMasterConfLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TokenMasterConfLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doct_name"] = str(instance.doct_name) if  instance.doct_name else None
        rep["room_no"] = str(instance.room_no) if  instance.room_no else None

        return rep


class TokenMasterConfExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TokenMasterConfLive  # Replace with your model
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


class TokenMasterConfTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TokenMasterConfTemp
        fields = "__all__"
        
class TokenMasterConfLiveSerializerView(serializers.ModelSerializer):

    doct_name = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()

    class Meta:
        model = TokenMasterConfLive
        exclude = ["branch"]

class TokenMasterConfTempSerializerView(serializers.ModelSerializer):

    doct_name = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()

    class Meta:
        model = TokenMasterConfTemp
        fields = "__all__"


class TokenMasterConfTempPASerializer(serializers.ModelSerializer):
    doct_name = DoctorTableLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()

    class Meta:
        model = TokenMasterConfTemp
        fields = "__all__"

class TokenMasterConfLiveViewSerializer(serializers.ModelSerializer):
    doct_name = DoctorTableLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()

    class Meta:
        model = TokenMasterConfLive
        fields = "__all__"


from master.serializers import *
from registration.serializers import *

class TokenCreationsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TokenCreationsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doct_name"] = str(instance.doct_name) if  instance.doct_name else None
        rep["patient_name"] = str(instance.patient_name) if  instance.patient_name else None
        rep["room_no"] = str(instance.room_no) if  instance.room_no else None

        return rep


class TokenCreationsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TokenCreationsLive  # Replace with your model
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


class TokenCreationsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TokenCreationsTemp
        fields = "__all__"
        
class TokenCreationsLiveSerializerView(serializers.ModelSerializer):

    doct_name = serializers.StringRelatedField()
    patient_name = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()

    class Meta:
        model = TokenCreationsLive
        exclude = ["branch"]

class TokenCreationsTempSerializerView(serializers.ModelSerializer):

    doct_name = serializers.StringRelatedField()
    patient_name = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()

    class Meta:
        model = TokenCreationsTemp
        fields = "__all__"


class TokenCreationsTempPASerializer(serializers.ModelSerializer):
    doct_name = DoctorTableLiveSerializer()
    patient_name = PatientsRegistrationsAllInOneLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()

    class Meta:
        model = TokenCreationsTemp
        fields = "__all__"

class TokenCreationsLiveViewSerializer(serializers.ModelSerializer):
    doct_name = DoctorTableLiveSerializer()
    patient_name = PatientsRegistrationsAllInOneLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()

    class Meta:
        model = TokenCreationsLive
        fields = "__all__"


from qms.serializers import *
from master.serializers import *

class SlipCreationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = SlipCreationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["select_token_number"] = str(instance.select_token_number) if  instance.select_token_number else None
        rep["doctor_name"] = str(instance.doctor_name) if  instance.doctor_name else None
        rep["room_no"] = str(instance.room_no) if  instance.room_no else None

        return rep


class SlipCreationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SlipCreationLive  # Replace with your model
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


class SlipCreationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = SlipCreationTemp
        fields = "__all__"
        
class SlipCreationLiveSerializerView(serializers.ModelSerializer):

    select_token_number = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()

    class Meta:
        model = SlipCreationLive
        exclude = ["branch"]

class SlipCreationTempSerializerView(serializers.ModelSerializer):

    select_token_number = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()

    class Meta:
        model = SlipCreationTemp
        fields = "__all__"


class SlipCreationTempPASerializer(serializers.ModelSerializer):
    select_token_number = TokenCreationsLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()

    class Meta:
        model = SlipCreationTemp
        fields = "__all__"

class SlipCreationLiveViewSerializer(serializers.ModelSerializer):
    select_token_number = TokenCreationsLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()

    class Meta:
        model = SlipCreationLive
        fields = "__all__"


        