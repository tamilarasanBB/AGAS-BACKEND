from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from master.serializers import *

class BookedAppointmentsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BookedAppointmentsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doctor_name"] = str(instance.doctor_name) if  instance.doctor_name else None

        return rep


class BookedAppointmentsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookedAppointmentsLive  # Replace with your model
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


class BookedAppointmentsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BookedAppointmentsTemp
        fields = "__all__"
        
class BookedAppointmentsLiveSerializerView(serializers.ModelSerializer):

    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = BookedAppointmentsLive
        exclude = ["branch"]

class BookedAppointmentsTempSerializerView(serializers.ModelSerializer):

    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = BookedAppointmentsTemp
        fields = "__all__"


class BookedAppointmentsTempPASerializer(serializers.ModelSerializer):
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = BookedAppointmentsTemp
        fields = "__all__"

class BookedAppointmentsLiveViewSerializer(serializers.ModelSerializer):
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = BookedAppointmentsLive
        fields = "__all__"


from appointment.serializers import *

class AppointmentPrescriptionLiveSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    arrival = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AppointmentPrescriptionLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["appoint_id"] = str(instance.appoint_id) if  instance.appoint_id else None

        return rep


class AppointmentPrescriptionExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppointmentPrescriptionLive  # Replace with your model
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


class AppointmentPrescriptionTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    arrival = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AppointmentPrescriptionTemp
        fields = "__all__"
        
class AppointmentPrescriptionLiveSerializerView(serializers.ModelSerializer):
    
    class Meta:
        model = AppointmentPrescriptionLive
        exclude = ["branch"]

class AppointmentPrescriptionTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    arrival = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    appoint_id = serializers.StringRelatedField()

    class Meta:
        model = AppointmentPrescriptionTemp
        fields = "__all__"


class AppointmentPrescriptionTempPASerializer(serializers.ModelSerializer):
    appoint_id = BookedAppointmentsLiveSerializer()
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    arrival = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AppointmentPrescriptionTemp
        fields = "__all__"

class AppointmentPrescriptionLiveViewSerializer(serializers.ModelSerializer):
    appoint_id = BookedAppointmentsLiveSerializer()
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    arrival = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AppointmentPrescriptionLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class FileRequestMRDLiveSerializer(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestMRDLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["requester_department"] = str(instance.requester_department) if  instance.requester_department else None
        rep["doctor_name"] = str(instance.doctor_name) if  instance.doctor_name else None

        return rep


class FileRequestMRDExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileRequestMRDLive  # Replace with your model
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


class FileRequestMRDTempSerializer(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestMRDTemp
        fields = "__all__"
        
class FileRequestMRDLiveSerializerView(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    requester_department = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = FileRequestMRDLive
        exclude = ["branch"]

class FileRequestMRDTempSerializerView(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    requester_department = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = FileRequestMRDTemp
        fields = "__all__"


class FileRequestMRDTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    requester_department = ClinicalDepartmentLiveSerializer()
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = FileRequestMRDTemp
        fields = "__all__"

class FileRequestMRDLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    requester_department = ClinicalDepartmentLiveSerializer()
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = FileRequestMRDLive
        fields = "__all__"



class AvailabilityIntradayScheduleMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AvailabilityIntradayScheduleMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class AvailabilityIntradayScheduleMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvailabilityIntradayScheduleMasterLive  # Replace with your model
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


class AvailabilityIntradayScheduleMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AvailabilityIntradayScheduleMasterTemp
        fields = "__all__"
        
class AvailabilityIntradayScheduleMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = AvailabilityIntradayScheduleMasterLive
        exclude = ["branch"]

class AvailabilityIntradayScheduleMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = AvailabilityIntradayScheduleMasterTemp
        fields = "__all__"


class AvailabilityIntradayScheduleMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = AvailabilityIntradayScheduleMasterTemp
        fields = "__all__"

class AvailabilityIntradayScheduleMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = AvailabilityIntradayScheduleMasterLive
        fields = "__all__"

