from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class BedMasterMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedMasterMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BedMasterMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BedMasterMainLive  # Replace with your model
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


class BedMasterMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedMasterMainTemp
        fields = "__all__"
        
class BedMasterMainLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = BedMasterMainLive
        exclude = ["branch"]

class BedMasterMainTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = BedMasterMainTemp
        fields = "__all__"


class BedMasterMainTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BedMasterMainTemp
        fields = "__all__"

class BedMasterMainLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedMasterMainLive
        fields = "__all__"


from master.serializers import *

class BedAllotmentsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedAllotmentsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["room_nos"] = str(instance.room_nos) if  instance.room_nos else None

        return rep


class BedAllotmentsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BedAllotmentsLive  # Replace with your model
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


class BedAllotmentsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedAllotmentsTemp
        fields = "__all__"
        
class BedAllotmentsLiveSerializerView(serializers.ModelSerializer):

    room_nos = serializers.StringRelatedField()

    class Meta:
        model = BedAllotmentsLive
        exclude = ["branch"]

class BedAllotmentsTempSerializerView(serializers.ModelSerializer):

    room_nos = serializers.StringRelatedField()

    class Meta:
        model = BedAllotmentsTemp
        fields = "__all__"


class BedAllotmentsTempPASerializer(serializers.ModelSerializer):
    room_nos = RoomNumberMasterLiveSerializer()

    class Meta:
        model = BedAllotmentsTemp
        fields = "__all__"

class BedAllotmentsLiveViewSerializer(serializers.ModelSerializer):
    room_nos = RoomNumberMasterLiveSerializer()

    class Meta:
        model = BedAllotmentsLive
        fields = "__all__"


from master.serializers import *

class AdmissionWardCategoryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionWardCategoryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["ward_type"] = str(instance.ward_type) if  instance.ward_type else None

        return rep


class AdmissionWardCategoryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionWardCategoryLive  # Replace with your model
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


class AdmissionWardCategoryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionWardCategoryTemp
        fields = "__all__"
        
class AdmissionWardCategoryLiveSerializerView(serializers.ModelSerializer):

    ward_type = serializers.StringRelatedField()

    class Meta:
        model = AdmissionWardCategoryLive
        exclude = ["branch"]

class AdmissionWardCategoryTempSerializerView(serializers.ModelSerializer):

    ward_type = serializers.StringRelatedField()

    class Meta:
        model = AdmissionWardCategoryTemp
        fields = "__all__"


class AdmissionWardCategoryTempPASerializer(serializers.ModelSerializer):
    ward_type = AdmissionWardTypeLiveSerializer()

    class Meta:
        model = AdmissionWardCategoryTemp
        fields = "__all__"

class AdmissionWardCategoryLiveViewSerializer(serializers.ModelSerializer):
    ward_type = AdmissionWardTypeLiveSerializer()

    class Meta:
        model = AdmissionWardCategoryLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *
from in_patient.serializers import *

class   AdmissionInfosLiveSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = AdmissionInfosLive
        fields = "__all__"
        
        
class   AdmissionTrackingLiveSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    req_ward_type = AdmissionWardTypeLiveSerializer()
    req_ward_cate = AdmissionWardCateLiveSerializer()
    primary_doctor = DoctorTableLiveSerializer()
    department = ClinicalDepartmentLiveSerializer()
    secondary_doctor = DoctorTableLiveSerializer()
    ref_hospital = HospitalMasterLiveSerializer()
    admission_charge = ServiceMasterLiveSerializer()
    bed_no = BedMasterMainLiveSerializer()
    discharge_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    co_pay_patient = CoPayMasterLiveSerializer()
    tariff_name = BillingGroupLiveSerializer()
    insurance_name = CorporateMasterLiveSerializer()
    package = IpdPackageMasterLiveSerializer()
    
    class Meta:
        model = AdmissionTracking
        fields = "__all__"
        
class   AdmissionTrackingSerializer(serializers.ModelSerializer):  
    class Meta:
        model = AdmissionTracking
        fields = "__all__"     
        
class   AdmissionInfosLivePUTSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = AdmissionInfosLive
        exclude = ['code']

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["uhid"] = str(instance.uhid) if  instance.uhid else None
    #     rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
    #     rep["title"] = str(instance.uhid.title) if  instance.uhid.title else None
    #     rep["firstname"] = str(instance.uhid.first_name) if  instance.uhid.first_name else None
    #     rep["middlename"] = str(instance.uhid.middle_name) if  instance.uhid.middle_name else None
    #     rep["lastname"] = str(instance.uhid.last_name) if  instance.uhid.last_name else None
    #     rep["age"] = str(instance.uhid.age) if  instance.uhid.age else None
    #     rep["gender"] = str(instance.uhid.gender) if  instance.uhid.gender else None

    #     rep["req_ward_type"] = str(instance.req_ward_type) if  instance.req_ward_type else None
    #     rep["req_ward_type_code"] = str(instance.req_ward_type.code) if  instance.req_ward_type else None
    #     rep["req_ward_cate"] = str(instance.req_ward_cate) if  instance.req_ward_type else None
    #     rep["req_ward_cate_code"] = str(instance.req_ward_cate.code) if  instance.req_ward_cate else None
    #     rep["primary_doctor"] = str(instance.primary_doctor) if  instance.primary_doctor else None
    #     rep["primary_doctor_code"] = str(instance.primary_doctor.code) if  instance.primary_doctor else None
    #     rep["department"] = str(instance.department) if  instance.department else None
    #     rep["secondary_doctor"] = str(instance.secondary_doctor) if  instance.secondary_doctor else None
    #     rep["secondary_doctor_code"] = str(instance.secondary_doctor.code) if  instance.secondary_doctor else None

    #     rep["ref_hospital"] = str(instance.ref_hospital) if  instance.ref_hospital else None
    #     rep["admission_charge"] = str(instance.admission_charge) if  instance.admission_charge else None
    #     rep["admission_charge_code"] = str(instance.admission_charge.code) if  instance.admission_charge else None

    #     rep["bed_no"] = str(instance.bed_no) if  instance.bed_no else None
    #     rep["bed_no_code"] = str(instance.bed_no.code) if  instance.bed_no.code else None
    #     rep["co_pay_patient"] = str(instance.co_pay_patient) if  instance.co_pay_patient else None
    #     rep["tariff_name"] = str(instance.tariff_name) if  instance.tariff_name else None
    #     rep["tariff_name_code"] = str(instance.tariff_name.code) if  instance.tariff_name else None

    #     rep["insurance_name"] = str(instance.insurance_name) if  instance.insurance_name else None
    #     rep["insurance_name_code"] = str(instance.insurance_name.code) if  instance.insurance_name else None
    #     rep["package"] = str(instance.package) if  instance.package else None

        # return rep


class AdmissionInfosExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionInfosLive  # Replace with your model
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


class AdmissionInfosTempSerializer(serializers.ModelSerializer):
    admission_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    discharge_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AdmissionInfosTemp
        fields = "__all__"
        
class AdmissionInfosLiveSerializerView(serializers.ModelSerializer):
    admission_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    discharge_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    req_ward_type = serializers.StringRelatedField()
    req_ward_cate = serializers.StringRelatedField()
    primary_doctor = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    secondary_doctor = serializers.StringRelatedField()
    ref_hospital = serializers.StringRelatedField()
    admission_charge = serializers.StringRelatedField()
    bed_no = serializers.StringRelatedField()
    co_pay_patient = serializers.StringRelatedField()
    tariff_name = serializers.StringRelatedField()
    insurance_name = serializers.StringRelatedField()
    package = serializers.StringRelatedField()

    class Meta:
        model = AdmissionInfosLive
        exclude = ["branch"]

class AdmissionInfosTempSerializerView(serializers.ModelSerializer):
    admission_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    discharge_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    req_ward_type = serializers.StringRelatedField()
    req_ward_cate = serializers.StringRelatedField()
    primary_doctor = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    secondary_doctor = serializers.StringRelatedField()
    ref_hospital = serializers.StringRelatedField()
    admission_charge = serializers.StringRelatedField()
    bed_no = serializers.StringRelatedField()
    co_pay_patient = serializers.StringRelatedField()
    tariff_name = serializers.StringRelatedField()
    insurance_name = serializers.StringRelatedField()
    package = serializers.StringRelatedField()

    class Meta:
        model = AdmissionInfosTemp
        fields = "__all__"


class AdmissionInfosTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    req_ward_type = AdmissionWardTypeLiveSerializer()
    req_ward_cate = AdmissionWardCateLiveSerializer()
    primary_doctor = DoctorTableLiveSerializer()
    department = ClinicalDepartmentLiveSerializer()
    secondary_doctor = DoctorTableLiveSerializer()
    ref_hospital = HospitalMasterLiveSerializer()
    admission_charge = ServiceMasterLiveSerializer()
    bed_no = BedMasterMainLiveSerializer()
    discharge_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    co_pay_patient = CoPayMasterLiveSerializer()
    tariff_name = BillingGroupLiveSerializer()
    insurance_name = CorporateMasterLiveSerializer()
    package = IpdPackageMasterLiveSerializer()

    class Meta:
        model = AdmissionInfosTemp
        fields = "__all__"

class AdmissionInfosLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    req_ward_type = AdmissionWardTypeLiveSerializer()
    req_ward_cate = AdmissionWardCateLiveSerializer()
    primary_doctor = DoctorTableLiveSerializer()
    department = ClinicalDepartmentLiveSerializer()
    secondary_doctor = DoctorTableLiveSerializer()
    ref_hospital = HospitalMasterLiveSerializer()
    admission_charge = ServiceMasterLiveSerializer()
    bed_no = BedMasterMainLiveSerializer()
    discharge_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    co_pay_patient = CoPayMasterLiveSerializer()
    tariff_name = BillingGroupLiveSerializer()
    insurance_name = CorporateMasterLiveSerializer()
    package = IpdPackageMasterLiveSerializer()

    class Meta:
        model = AdmissionInfosLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *

class AdmissionStatusLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionStatusLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None

        return rep


class AdmissionStatusExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionStatusLive  # Replace with your model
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


class AdmissionStatusTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionStatusTemp
        fields = "__all__"
        
class AdmissionStatusLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()

    class Meta:
        model = AdmissionStatusLive
        exclude = ["branch"]

class AdmissionStatusTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()

    class Meta:
        model = AdmissionStatusTemp
        fields = "__all__"


class AdmissionStatusTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()

    class Meta:
        model = AdmissionStatusTemp
        fields = "__all__"

class AdmissionStatusLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()

    class Meta:
        model = AdmissionStatusLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class BedTransferLiveSerializer(serializers.ModelSerializer):
    # transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BedTransferLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["admission_id_code"] = str(instance.admission_id.code) if  instance.admission_id else None

        rep["from_ward_type"] = str(instance.from_ward_type) if  instance.from_ward_type else None
        rep["from_ward_type_code"] = str(instance.from_ward_type.code) if  instance.from_ward_type else None
        rep["from_ward_cat"] = str(instance.from_ward_cat) if  instance.from_ward_cat else None
        rep["from_ward_cat_code"] = str(instance.from_ward_cat.code) if  instance.from_ward_cat else None
        rep["from_bed_no"] = str(instance.from_bed_no) if  instance.from_bed_no else None
        rep["to_ward_type"] = str(instance.to_ward_type) if  instance.to_ward_type else None
        rep["to_ward_type_code"] = str(instance.to_ward_type.code) if  instance.to_ward_type else None
        rep["to_ward_cat"] = str(instance.to_ward_cat) if  instance.to_ward_cat else None
        rep["to_ward_cat_code"] = str(instance.to_ward_cat.code) if  instance.to_ward_cat else None
        rep["to_bed_no"] = str(instance.to_bed_no) if  instance.to_bed_no else None

        return rep


class BedTransferExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BedTransferLive  # Replace with your model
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


class BedTransferTempSerializer(serializers.ModelSerializer):
    # transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BedTransferTemp
        fields = "__all__"
        
class BedTransferLiveSerializerView(serializers.ModelSerializer):
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    from_ward_type = serializers.StringRelatedField()
    from_ward_cat = serializers.StringRelatedField()
    from_bed_no = serializers.StringRelatedField()
    to_ward_type = serializers.StringRelatedField()
    to_ward_cat = serializers.StringRelatedField()
    to_bed_no = serializers.StringRelatedField()

    class Meta:
        model = BedTransferLive
        exclude = ["branch"]

class BedTransferTempSerializerView(serializers.ModelSerializer):
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    from_ward_type = serializers.StringRelatedField()
    from_ward_cat = serializers.StringRelatedField()
    from_bed_no = serializers.StringRelatedField()
    to_ward_type = serializers.StringRelatedField()
    to_ward_cat = serializers.StringRelatedField()
    to_bed_no = serializers.StringRelatedField()

    class Meta:
        model = BedTransferTemp
        fields = "__all__"


class BedTransferTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    from_ward_type = AdmissionWardTypeLiveSerializer()
    from_ward_cat = AdmissionWardCateLiveSerializer()
    from_bed_no = BedMasterMainLiveSerializer()
    to_ward_type = AdmissionWardTypeLiveSerializer()
    to_ward_cat = AdmissionWardCateLiveSerializer()
    to_bed_no = BedMasterMainLiveSerializer()
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BedTransferTemp
        fields = "__all__"

class BedTransferLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    from_ward_type = AdmissionWardTypeLiveSerializer()
    from_ward_cat = AdmissionWardCateLiveSerializer()
    from_bed_no = BedMasterMainLiveSerializer()
    to_ward_type = AdmissionWardTypeLiveSerializer()
    to_ward_cat = AdmissionWardCateLiveSerializer()
    to_bed_no = BedMasterMainLiveSerializer()
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BedTransferLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class ConsultationMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsultationMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None

        return rep


class ConsultationMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultationMainLive  # Replace with your model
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


class ConsultationMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsultationMainTemp
        fields = "__all__"
        
class ConsultationMainLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ConsultationMainLive
        exclude = ["branch"]

class ConsultationMainTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ConsultationMainTemp
        fields = "__all__"


class ConsultationMainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ConsultationMainTemp
        fields = "__all__"

class ConsultationMainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ConsultationMainLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class ConsultationTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsultationTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None

        return rep


class ConsultationTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultationTempLive  # Replace with your model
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


class ConsultationTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsultationTempTemp
        fields = "__all__"
        
class ConsultationTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ConsultationTempLive
        exclude = ["branch"]

class ConsultationTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ConsultationTempTemp
        fields = "__all__"


class ConsultationTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ConsultationTempTemp
        fields = "__all__"

class ConsultationTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ConsultationTempLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class DoctorTransferLiveSerializer(serializers.ModelSerializer):
    # transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorTransferLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["admission_id_code"] = str(instance.admission_id.code) if  instance.admission_id else None

        rep["from_doctor"] = str(instance.from_doctor) if  instance.from_doctor else None
        rep["from_doctor_code"] = str(instance.from_doctor.code) if  instance.from_doctor else None
        rep["from_department"] = str(instance.from_department) if  instance.from_department else None
        rep["to_doctor"] = str(instance.to_doctor) if  instance.to_doctor else None
        rep["to_doctor_code"] = str(instance.to_doctor.code) if  instance.to_doctor else None
        rep["to_department"] = str(instance.to_department) if  instance.to_department else None

        return rep


class DoctorTransferExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorTransferLive  # Replace with your model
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


class DoctorTransferTempSerializer(serializers.ModelSerializer):
    # transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorTransferTemp
        fields = "__all__"
        
class DoctorTransferLiveSerializerView(serializers.ModelSerializer):
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    from_doctor = serializers.StringRelatedField()
    from_department = serializers.StringRelatedField()
    to_doctor = serializers.StringRelatedField()
    to_department = serializers.StringRelatedField()

    class Meta:
        model = DoctorTransferLive
        exclude = ["branch"]

class DoctorTransferTempSerializerView(serializers.ModelSerializer):
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    from_doctor = serializers.StringRelatedField()
    from_department = serializers.StringRelatedField()
    to_doctor = serializers.StringRelatedField()
    to_department = serializers.StringRelatedField()

    class Meta:
        model = DoctorTransferTemp
        fields = "__all__"


class DoctorTransferTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    from_doctor = DoctorTableLiveSerializer()
    from_department = ClinicalDepartmentLiveSerializer()
    to_doctor = DoctorTableLiveSerializer()
    to_department = ClinicalDepartmentLiveSerializer()
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorTransferTemp
        fields = "__all__"

class DoctorTransferLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    from_doctor = DoctorTableLiveSerializer()
    from_department = ClinicalDepartmentLiveSerializer()
    to_doctor = DoctorTableLiveSerializer()
    to_department = ClinicalDepartmentLiveSerializer()
    transfer_datatime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorTransferLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class InvestigationMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None

        return rep


class InvestigationMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationMainLive  # Replace with your model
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


class InvestigationMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationMainTemp
        fields = "__all__"
        
class InvestigationMainLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = InvestigationMainLive
        exclude = ["branch"]

class InvestigationMainTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = InvestigationMainTemp
        fields = "__all__"


class InvestigationMainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = InvestigationMainTemp
        fields = "__all__"

class InvestigationMainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = InvestigationMainLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class InvestigationTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["admission_id_code"] = str(instance.admission_id.code) if  instance.admission_id else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None
        rep["service_name_code"] = str(instance.service_name.code) if  instance.service_name else None


        return rep


class InvestigationTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationTempLive  # Replace with your model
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


class InvestigationTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationTempTemp
        fields = "__all__"
        
class InvestigationTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = InvestigationTempLive
        exclude = ["branch"]

class InvestigationTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = InvestigationTempTemp
        fields = "__all__"


class InvestigationTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = InvestigationTempTemp
        fields = "__all__"

class InvestigationTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = InvestigationTempLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class IpdAdvancdPayLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdAdvancdPayLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["mode_type"] = str(instance.mode_type) if  instance.mode_type else None

        return rep


class IpdAdvancdPayExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IpdAdvancdPayLive  # Replace with your model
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


class IpdAdvancdPayTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdAdvancdPayTemp
        fields = "__all__"
        
class IpdAdvancdPayLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    mode_type = serializers.StringRelatedField()

    class Meta:
        model = IpdAdvancdPayLive
        exclude = ["branch"]

class IpdAdvancdPayTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    mode_type = serializers.StringRelatedField()

    class Meta:
        model = IpdAdvancdPayTemp
        fields = "__all__"


class IpdAdvancdPayTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    mode_type = PaymentModeLiveSerializer()

    class Meta:
        model = IpdAdvancdPayTemp
        fields = "__all__"

class IpdAdvancdPayLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    mode_type = PaymentModeLiveSerializer()

    class Meta:
        model = IpdAdvancdPayLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *

class IpdAdvancedPayLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdAdvancedPayLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None

        return rep


class IpdAdvancedPayExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IpdAdvancedPayLive  # Replace with your model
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


class IpdAdvancedPayTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdAdvancedPayTemp
        fields = "__all__"
        
class IpdAdvancedPayLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()

    class Meta:
        model = IpdAdvancedPayLive
        exclude = ["branch"]

class IpdAdvancedPayTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()

    class Meta:
        model = IpdAdvancedPayTemp
        fields = "__all__"


class IpdAdvancedPayTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()

    class Meta:
        model = IpdAdvancedPayTemp
        fields = "__all__"

class IpdAdvancedPayLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()

    class Meta:
        model = IpdAdvancedPayLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *

class IPDBillingMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDBillingMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None

        return rep


class IPDBillingMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IPDBillingMainLive  # Replace with your model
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


class IPDBillingMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDBillingMainTemp
        fields = "__all__"
        
class IPDBillingMainLiveSerializerView(serializers.ModelSerializer):

    # uhid = serializers.StringRelatedField()
    # admission_id = serializers.StringRelatedField()

    class Meta:
        model = IPDBillingMainLive
        exclude = ["branch"]

class IPDBillingMainTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()

    class Meta:
        model = IPDBillingMainTemp
        fields = "__all__"


class IPDBillingMainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = IPDBillingMainTemp
        fields = "__all__"

class IPDBillingMainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = IPDBillingMainLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class IPDBillingTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDBillingTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None

        return rep


class IPDBillingTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IPDBillingTempLive  # Replace with your model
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


class IPDBillingTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDBillingTempTemp
        fields = "__all__"
        
class IPDBillingTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = IPDBillingTempLive
        exclude = ["branch"]

class IPDBillingTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = IPDBillingTempTemp
        fields = "__all__"


class IPDBillingTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = IPDBillingTempTemp
        fields = "__all__"

class IPDBillingTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = IPDBillingTempLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class MedicationMainLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = MedicationMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["mediaction_name"] = str(instance.mediaction_name) if  instance.mediaction_name else None

        return rep


class MedicationMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicationMainLive  # Replace with your model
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


class MedicationMainTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = MedicationMainTemp
        fields = "__all__"
        
class MedicationMainLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    mediaction_name = serializers.StringRelatedField()

    class Meta:
        model = MedicationMainLive
        exclude = ["branch"]

class MedicationMainTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    mediaction_name = serializers.StringRelatedField()

    class Meta:
        model = MedicationMainTemp
        fields = "__all__"


class MedicationMainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    mediaction_name = InventoryItemMasterLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = MedicationMainTemp
        fields = "__all__"

class MedicationMainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    mediaction_name = InventoryItemMasterLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = MedicationMainLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class MedicationTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = MedicationTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["admission_id_code"] = str(instance.admission_id.code) if  instance.admission_id else None

        rep["mediaction_name"] = str(instance.mediaction_name) if  instance.mediaction_name else None
        rep["mediaction_name_code"] = str(instance.mediaction_name.code) if  instance.mediaction_name else None


        return rep


class MedicationTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicationTempLive  # Replace with your model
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


class MedicationTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = MedicationTempTemp
        fields = "__all__"
        
class MedicationTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    mediaction_name = serializers.StringRelatedField()

    class Meta:
        model = MedicationTempLive
        exclude = ["branch"]

class MedicationTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    mediaction_name = serializers.StringRelatedField()

    class Meta:
        model = MedicationTempTemp
        fields = "__all__"


class MedicationTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    mediaction_name = InventoryItemMasterLiveSerializer()

    class Meta:
        model = MedicationTempTemp
        fields = "__all__"

class MedicationTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    mediaction_name = InventoryItemMasterLiveSerializer()

    class Meta:
        model = MedicationTempLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class ProcedureMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProcedureMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None

        return rep


class ProcedureMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcedureMainLive  # Replace with your model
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


class ProcedureMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProcedureMainTemp
        fields = "__all__"
        
class ProcedureMainLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ProcedureMainLive
        exclude = ["branch"]

class ProcedureMainTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ProcedureMainTemp
        fields = "__all__"


class ProcedureMainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProcedureMainTemp
        fields = "__all__"

class ProcedureMainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProcedureMainLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class ProcedureTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProcedureTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["admission_id_code"] = str(instance.admission_id.code) if  instance.admission_id else None

        rep["service_name"] = str(instance.service_name) if  instance.service_name else None
        rep["service_name_code"] = str(instance.service_name.code) if  instance.service_name else None


        return rep


class ProcedureTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcedureTempLive  # Replace with your model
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


class ProcedureTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProcedureTempTemp
        fields = "__all__"
        
class ProcedureTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ProcedureTempLive
        exclude = ["branch"]

class ProcedureTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ProcedureTempTemp
        fields = "__all__"


class ProcedureTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProcedureTempTemp
        fields = "__all__"

class ProcedureTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProcedureTempLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class IpdBillingPayDetailLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdBillingPayDetailLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["ipd_bill_no"] = str(instance.ipd_bill_no) if  instance.ipd_bill_no else None
        rep["mode_type"] = str(instance.mode_type) if  instance.mode_type else None

        return rep


class IpdBillingPayDetailExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IpdBillingPayDetailLive  # Replace with your model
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


class IpdBillingPayDetailTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdBillingPayDetailTemp
        fields = "__all__"
        
class IpdBillingPayDetailLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    ipd_bill_no = serializers.StringRelatedField()
    mode_type = serializers.StringRelatedField()

    class Meta:
        model = IpdBillingPayDetailLive
        exclude = ["branch"]

class IpdBillingPayDetailTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    ipd_bill_no = serializers.StringRelatedField()
    mode_type = serializers.StringRelatedField()

    class Meta:
        model = IpdBillingPayDetailTemp
        fields = "__all__"


class IpdBillingPayDetailTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    ipd_bill_no = IPDBillingMainLiveSerializer()
    mode_type = PaymentModeLiveSerializer()

    class Meta:
        model = IpdBillingPayDetailTemp
        fields = "__all__"

class IpdBillingPayDetailLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    ipd_bill_no = IPDBillingMainLiveSerializer()
    mode_type = PaymentModeLiveSerializer()

    class Meta:
        model = IpdBillingPayDetailLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class IPDBillingSubLiveSerializer(serializers.ModelSerializer):
    service_request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = IPDBillingSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["ipd_bill_no"] = str(instance.ipd_bill_no) if  instance.ipd_bill_no else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None

        return rep


class IPDBillingSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IPDBillingSubLive  # Replace with your model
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


class IPDBillingSubTempSerializer(serializers.ModelSerializer):
    service_request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = IPDBillingSubTemp
        fields = "__all__"
        
class IPDBillingSubLiveSerializerView(serializers.ModelSerializer):
    # service_request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    # uhid = serializers.StringRelatedField()
    # admission_id = serializers.StringRelatedField()
    # ipd_bill_no = serializers.StringRelatedField()
    # service_name = serializers.StringRelatedField()

    class Meta:
        model = IPDBillingSubLive
        exclude = ["branch"]

class IPDBillingSubTempSerializerView(serializers.ModelSerializer):
    service_request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    ipd_bill_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = IPDBillingSubTemp
        fields = "__all__"


class IPDBillingSubTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    ipd_bill_no = IPDBillingMainLiveSerializer()
    service_name = ServiceMasterLiveSerializer()
    service_request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = IPDBillingSubTemp
        fields = "__all__"

class IPDBillingSubLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    ipd_bill_no = IPDBillingMainLiveSerializer()
    service_name = ServiceMasterLiveSerializer()
    service_request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = IPDBillingSubLive
        fields = "__all__"

