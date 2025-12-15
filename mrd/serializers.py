from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class ChecklistComplaintsMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistComplaintsMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ChecklistComplaintsMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistComplaintsMasterLive  # Replace with your model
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


class ChecklistComplaintsMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistComplaintsMasterTemp
        fields = "__all__"
        
class ChecklistComplaintsMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = ChecklistComplaintsMasterLive
        exclude = ["branch"]

class ChecklistComplaintsMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = ChecklistComplaintsMasterTemp
        fields = "__all__"


class ChecklistComplaintsMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistComplaintsMasterTemp
        fields = "__all__"

class ChecklistComplaintsMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistComplaintsMasterLive
        fields = "__all__"


from master.serializers import *

class MRDRackMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = MRDRackMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["wing_name"] = str(instance.wing_name) if  instance.wing_name else None
        rep["floor_name"] = str(instance.floor_name) if  instance.floor_name else None
        rep["room_number"] = str(instance.room_number) if  instance.room_number else None

        return rep


class MRDRackMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MRDRackMasterLive  # Replace with your model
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


class MRDRackMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = MRDRackMasterTemp
        fields = "__all__"
        
class MRDRackMasterLiveSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()

    class Meta:
        model = MRDRackMasterLive
        exclude = ["branch"]

class MRDRackMasterTempSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()

    class Meta:
        model = MRDRackMasterTemp
        fields = "__all__"


class MRDRackMasterTempPASerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()

    class Meta:
        model = MRDRackMasterTemp
        fields = "__all__"

class MRDRackMasterLiveViewSerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()

    class Meta:
        model = MRDRackMasterLive
        fields = "__all__"


from master.serializers import *

class BirthRegistrationsLiveSerializer(serializers.ModelSerializer):
    mother_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    father_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BirthRegistrationsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["gender"] = str(instance.gender) if  instance.gender else None
        rep["city"] = str(instance.city) if  instance.city else None
        rep["state"] = str(instance.state) if  instance.state else None

        return rep


class BirthRegistrationsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BirthRegistrationsLive  # Replace with your model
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


class BirthRegistrationsTempSerializer(serializers.ModelSerializer):
    mother_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    father_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BirthRegistrationsTemp
        fields = "__all__"
        
class BirthRegistrationsLiveSerializerView(serializers.ModelSerializer):
    mother_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    father_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    gender = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()

    class Meta:
        model = BirthRegistrationsLive
        exclude = ["branch"]

class BirthRegistrationsTempSerializerView(serializers.ModelSerializer):
    mother_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    father_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    gender = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()

    class Meta:
        model = BirthRegistrationsTemp
        fields = "__all__"


class BirthRegistrationsTempPASerializer(serializers.ModelSerializer):
    gender = GenderMasterLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    mother_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    father_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BirthRegistrationsTemp
        fields = "__all__"

class BirthRegistrationsLiveViewSerializer(serializers.ModelSerializer):
    gender = GenderMasterLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    mother_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    father_dob = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BirthRegistrationsLive
        fields = "__all__"


from master.serializers import *

class DeathRegistrationsLiveSerializer(serializers.ModelSerializer):
    date_signed = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DeathRegistrationsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["gender"] = str(instance.gender) if  instance.gender else None
        rep["city"] = str(instance.city) if  instance.city else None
        rep["state"] = str(instance.state) if  instance.state else None

        return rep


class DeathRegistrationsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeathRegistrationsLive  # Replace with your model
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


class DeathRegistrationsTempSerializer(serializers.ModelSerializer):
    date_signed = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DeathRegistrationsTemp
        fields = "__all__"
        
class DeathRegistrationsLiveSerializerView(serializers.ModelSerializer):
    date_signed = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    gender = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()

    class Meta:
        model = DeathRegistrationsLive
        exclude = ["branch"]

class DeathRegistrationsTempSerializerView(serializers.ModelSerializer):
    date_signed = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    gender = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()

    class Meta:
        model = DeathRegistrationsTemp
        fields = "__all__"


class DeathRegistrationsTempPASerializer(serializers.ModelSerializer):
    gender = GenderMasterLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    date_signed = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DeathRegistrationsTemp
        fields = "__all__"

class DeathRegistrationsLiveViewSerializer(serializers.ModelSerializer):
    gender = GenderMasterLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    date_signed = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DeathRegistrationsLive
        fields = "__all__"


from mrd.serializers import *
from in_patient.serializers import *
from registration.serializers import *
from master.serializers import *

class FileRequestLiveSerializer(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sended_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["complaint_name"] = str(instance.complaint_name) if  instance.complaint_name else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["doctor"] = str(instance.doctor) if  instance.doctor else None

        return rep


class FileRequestExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileRequestLive  # Replace with your model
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


class FileRequestTempSerializer(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sended_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestTemp
        fields = "__all__"
        
class FileRequestLiveSerializerView(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sended_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    complaint_name = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()

    class Meta:
        model = FileRequestLive
        exclude = ["branch"]

class FileRequestTempSerializerView(serializers.ModelSerializer):
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sended_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    complaint_name = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()

    class Meta:
        model = FileRequestTemp
        fields = "__all__"


class FileRequestTempPASerializer(serializers.ModelSerializer):
    complaint_name = ChecklistComplaintsMasterLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    doctor = DoctorTableLiveSerializer()
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sended_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestTemp
        fields = "__all__"

class FileRequestLiveViewSerializer(serializers.ModelSerializer):
    complaint_name = ChecklistComplaintsMasterLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    doctor = DoctorTableLiveSerializer()
    requested_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    sended_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestLive
        fields = "__all__"


from in_patient.serializers import *
from mrd.serializers import *

class FileRequestMRDComplaintsLiveSerializer(serializers.ModelSerializer):
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestMRDComplaintsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["complaint_name"] = str(instance.complaint_name) if  instance.complaint_name else None

        return rep


class FileRequestMRDComplaintsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileRequestMRDComplaintsLive  # Replace with your model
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


class FileRequestMRDComplaintsTempSerializer(serializers.ModelSerializer):
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestMRDComplaintsTemp
        fields = "__all__"
        
class FileRequestMRDComplaintsLiveSerializerView(serializers.ModelSerializer):
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    admission_id = serializers.StringRelatedField()
    complaint_name = serializers.StringRelatedField()

    class Meta:
        model = FileRequestMRDComplaintsLive
        exclude = ["branch"]

class FileRequestMRDComplaintsTempSerializerView(serializers.ModelSerializer):
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    admission_id = serializers.StringRelatedField()
    complaint_name = serializers.StringRelatedField()

    class Meta:
        model = FileRequestMRDComplaintsTemp
        fields = "__all__"


class FileRequestMRDComplaintsTempPASerializer(serializers.ModelSerializer):
    admission_id = AdmissionInfosLiveSerializer()
    complaint_name = ChecklistComplaintsMasterLiveSerializer()
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestMRDComplaintsTemp
        fields = "__all__"

class FileRequestMRDComplaintsLiveViewSerializer(serializers.ModelSerializer):
    admission_id = AdmissionInfosLiveSerializer()
    complaint_name = ChecklistComplaintsMasterLiveSerializer()
    sending_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    received_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = FileRequestMRDComplaintsLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *
from appointment.serializers import *

class ChecklistParentLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistParentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["doctor"] = str(instance.doctor) if  instance.doctor else None
        rep["requested_id"] = str(instance.requested_id) if  instance.requested_id else None

        return rep


class ChecklistParentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistParentLive  # Replace with your model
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


class ChecklistParentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistParentTemp
        fields = "__all__"
        
class ChecklistParentLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()
    requested_id = serializers.StringRelatedField()

    class Meta:
        model = ChecklistParentLive
        exclude = ["branch"]

class ChecklistParentTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()
    requested_id = serializers.StringRelatedField()

    class Meta:
        model = ChecklistParentTemp
        fields = "__all__"


class ChecklistParentTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    doctor = DoctorTableLiveSerializer()
    requested_id = FileRequestMRDLiveSerializer()

    class Meta:
        model = ChecklistParentTemp
        fields = "__all__"

class ChecklistParentLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    doctor = DoctorTableLiveSerializer()
    requested_id = FileRequestMRDLiveSerializer()

    class Meta:
        model = ChecklistParentLive
        fields = "__all__"


from mrd.serializers import *
from in_patient.serializers import *
from appointment.serializers import *

class ChecklistChildLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistChildLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["file_no"] = str(instance.file_no) if  instance.file_no else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["complaints"] = str(instance.complaints) if  instance.complaints else None
        rep["requested_id"] = str(instance.requested_id) if  instance.requested_id else None

        return rep


class ChecklistChildExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChecklistChildLive  # Replace with your model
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


class ChecklistChildTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChecklistChildTemp
        fields = "__all__"
        
class ChecklistChildLiveSerializerView(serializers.ModelSerializer):

    file_no = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    complaints = serializers.StringRelatedField()
    requested_id = serializers.StringRelatedField()

    class Meta:
        model = ChecklistChildLive
        exclude = ["branch"]

class ChecklistChildTempSerializerView(serializers.ModelSerializer):

    file_no = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    complaints = serializers.StringRelatedField()
    requested_id = serializers.StringRelatedField()

    class Meta:
        model = ChecklistChildTemp
        fields = "__all__"


class ChecklistChildTempPASerializer(serializers.ModelSerializer):
    file_no = ChecklistParentLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    complaints = ChecklistComplaintsMasterLiveSerializer()
    requested_id = FileRequestMRDLiveSerializer()

    class Meta:
        model = ChecklistChildTemp
        fields = "__all__"

class ChecklistChildLiveViewSerializer(serializers.ModelSerializer):
    file_no = ChecklistParentLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    complaints = ChecklistComplaintsMasterLiveSerializer()
    requested_id = FileRequestMRDLiveSerializer()

    class Meta:
        model = ChecklistChildLive
        fields = "__all__"


from mrd.serializers import *
from master.serializers import *

class FileLocationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = FileLocationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["file"] = str(instance.file) if  instance.file else None
        rep["wing_name"] = str(instance.wing_name) if  instance.wing_name else None
        rep["floor_name"] = str(instance.floor_name) if  instance.floor_name else None
        rep["room_number"] = str(instance.room_number) if  instance.room_number else None
        rep["rack_no"] = str(instance.rack_no) if  instance.rack_no else None

        return rep


class FileLocationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileLocationLive  # Replace with your model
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


class FileLocationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = FileLocationTemp
        fields = "__all__"
        
class FileLocationLiveSerializerView(serializers.ModelSerializer):

    file = serializers.StringRelatedField()
    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()
    rack_no = serializers.StringRelatedField()

    class Meta:
        model = FileLocationLive
        exclude = ["branch"]

class FileLocationTempSerializerView(serializers.ModelSerializer):

    file = serializers.StringRelatedField()
    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()
    rack_no = serializers.StringRelatedField()

    class Meta:
        model = FileLocationTemp
        fields = "__all__"


class FileLocationTempPASerializer(serializers.ModelSerializer):
    file = ChecklistParentLiveSerializer()
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()
    rack_no = MRDRackMasterLiveSerializer()

    class Meta:
        model = FileLocationTemp
        fields = "__all__"

class FileLocationLiveViewSerializer(serializers.ModelSerializer):
    file = ChecklistParentLiveSerializer()
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()
    rack_no = MRDRackMasterLiveSerializer()

    class Meta:
        model = FileLocationLive
        fields = "__all__"

