from rest_framework import serializers
from registration.models import *
from user_management.serializers import UserSerializer
from master.serializers import *



class PatientsRegistrationsAllInOneLiveUpdatedSerializer(serializers.ModelSerializer):
    registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        
    # Plain CharFields (no .code)
        rep["first_name"] = str(instance.first_name) if instance.first_name else None
        rep["first_name_code"] = instance.first_name  # just duplicate value

        rep["title"] = str(instance.title) if instance.title else None
        rep["title_code"] = str(instance.title.code) if getattr(instance.title, "code", None) else None

        rep["gender"] = str(instance.gender) if instance.gender else None
        rep["gender_code"] = str(instance.gender.code) if getattr(instance.gender, "code", None) else None

        rep["blood_group"] = str(instance.blood_group) if instance.blood_group else None
        rep["blood_group_code"] = str(instance.blood_group.code) if getattr(instance.blood_group, "code", None) else None

        rep["marital_status"] = str(instance.marital_status) if instance.marital_status else None
        rep["marital_status_code"] = str(instance.marital_status.code) if getattr(instance.marital_status, "code", None) else None

        rep["referred_by"] = str(instance.referred_by) if instance.referred_by else None
        rep["referred_by_code"] = str(instance.referred_by.code) if getattr(instance.referred_by, "code", None) else None

        # ForeignKeys (only if related model has .code)
        rep["city"] = str(instance.city) if instance.city else None
        rep["city_code"] = str(instance.city.code) if getattr(instance.city, "code", None) else None

        rep["state"] = str(instance.state) if instance.state else None
        rep["state_code"] = str(instance.state.code) if getattr(instance.state, "code", None) else None

        rep["country"] = str(instance.country) if instance.country else None
        rep["country_code"] = str(instance.country.code) if getattr(instance.country, "code", None) else None

        rep["relationship"] = str(instance.relationship) if instance.relationship else None
        rep["relationship_code"] = str(instance.relationship.code) if getattr(instance.relationship, "code", None) else None

        rep["billing_group"] = str(instance.billing_group) if instance.billing_group else None
        rep["billing_group_code"] = str(instance.billing_group.code) if getattr(instance.billing_group, "code", None) else None

        rep["nhif_ins_cor_name"] = str(instance.nhif_ins_cor_name) if instance.nhif_ins_cor_name else None
        rep["nhif_ins_cor_name_code"] = str(instance.nhif_ins_cor_name.code) if getattr(instance.nhif_ins_cor_name, "code", None) else None

        rep["relation"] = str(instance.relation) if instance.relation else None
        rep["relation_code"] = str(instance.relation.code) if getattr(instance.relation, "code", None) else None

        return rep



class PatientsRegistrationsAllInOneLiveSerializer(serializers.ModelSerializer):
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["title"] = str(instance.title) if  instance.title else None
        rep["title_code"] = str(instance.title.code) if  instance.title else None
        rep["gender"] = str(instance.gender) if  instance.gender else None
        rep["gender_code"] = str(instance.gender.code) if  instance.gender else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_group_code"] = str(instance.blood_group.code) if  instance.blood_group else None
        rep["marital_status"] = str(instance.marital_status) if  instance.marital_status else None
        rep["marital_status_code"] = str(instance.marital_status.code) if  instance.marital_status else None
        rep["referred_by"] = str(instance.referred_by) if  instance.referred_by else None
        rep["referred_by_code"] = str(instance.referred_by.code) if  instance.referred_by else None
        rep["city"] = str(instance.city) if  instance.city else None
        rep["city_code"] = str(instance.city.code) if  instance.city else None
        rep["state"] = str(instance.state) if  instance.state else None
        rep["state_code"] = str(instance.state.code) if  instance.state else None
        rep["country"] = str(instance.country) if  instance.country else None
        rep["country_code"] = str(instance.country.code) if  instance.country else None
        rep["relationship"] = str(instance.relationship) if  instance.relationship else None
        rep["relationship_code"] = str(instance.relationship.code) if  instance.relationship else None
        rep["billing_group"] = str(instance.billing_group) if  instance.billing_group else None
        rep["billing_group_code"] = str(instance.billing_group.code) if  instance.billing_group else None
        rep["nhif_ins_cor_name"] = str(instance.nhif_ins_cor_name) if  instance.nhif_ins_cor_name else None
        rep["nhif_ins_cor_name_code"] = str(instance.nhif_ins_cor_name.code) if  instance.nhif_ins_cor_name else None
        rep["relation"] = str(instance.relation) if  instance.relation else None
        rep["relation_code"] = str(instance.relation.code) if  instance.relation else None

        return rep


class PatientsRegistrationsAllInOneExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientsRegistrationsAllInOneLive  # Replace with your model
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


class PatientsRegistrationsAllInOneTempSerializer(serializers.ModelSerializer):
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientsRegistrationsAllInOneTemp
        fields = "__all__"
        
class PatientsRegistrationsAllInOneLiveSerializerView(serializers.ModelSerializer):
    registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    title = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    marital_status = serializers.StringRelatedField()
    referred_by = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()
    country = serializers.StringRelatedField()
    relationship = serializers.StringRelatedField()
    billing_group = serializers.StringRelatedField()
    nhif_ins_cor_name = serializers.StringRelatedField()
    relation = serializers.StringRelatedField()

    class Meta:
        model = PatientsRegistrationsAllInOneLive
        exclude = ["branch"]

class PatientsRegistrationsAllInOneTempSerializerView(serializers.ModelSerializer):
    registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    title = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    marital_status = serializers.StringRelatedField()
    referred_by = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()
    country = serializers.StringRelatedField()
    relationship = serializers.StringRelatedField()
    billing_group = serializers.StringRelatedField()
    nhif_ins_cor_name = serializers.StringRelatedField()
    relation = serializers.StringRelatedField()

    class Meta:
        model = PatientsRegistrationsAllInOneTemp
        fields = "__all__"


class PatientsRegistrationsAllInOneTempPASerializer(serializers.ModelSerializer):
    # title = TitleMasterLiveSerializer()
    # gender = GenderMasterLiveSerializer()
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # blood_group = BloodMasterLiveSerializer()
    # marital_status = MaritalStatusMasterLiveSerializer()
    # referred_by = ReferredByMasterLiveSerializer()
    # city = CityMasterLiveSerializer()
    # state = StateMasterLiveSerializer()
    # country = CountryMasterLiveSerializer()
    # relationship = RelationMasterLiveSerializer()
    # billing_group = BillingGroupLiveSerializer()
    # nhif_ins_cor_name = CorporateMasterLiveSerializer()
    # relation = RelationMasterLiveSerializer()
    # update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientsRegistrationsAllInOneTemp
        fields = "__all__"


class PatientsRegistrationsAllInOneLiveViewSerializer(serializers.ModelSerializer):
    title = TitleMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()
    registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    blood_group = BloodMasterLiveSerializer()
    marital_status = MaritalStatusMasterLiveSerializer()
    referred_by = ReferredByMasterLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    country = CountryMasterLiveSerializer()
    relationship = RelationMasterLiveSerializer()
    billing_group = BillingGroupLiveSerializer()
    nhif_ins_cor_name = CorporateMasterLiveSerializer()
    relation = RelationMasterLiveSerializer()
    update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = "__all__"


class PatientsRegistrationsAllInOneSerializer(serializers.ModelSerializer):
    # title = TitleMasterLiveSerializer()
    # gender = GenderMasterLiveSerializer()
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # blood_group = BloodMasterLiveSerializer()
    # marital_status = MaritalStatusMasterLiveSerializer()
    # referred_by = ReferredByMasterLiveSerializer()
    # city = CityMasterLiveSerializer()
    # state = StateMasterLiveSerializer()
    # country = CountryMasterLiveSerializer()
    # relationship = RelationMasterLiveSerializer()
    # billing_group = BillingGroupLiveSerializer()
    # nhif_ins_cor_name = CorporateMasterLiveSerializer()
    # relation = RelationMasterLiveSerializer()
    # update_status = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = "__all__"


from registration.serializers import *

class EstimateBillMainsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EstimateBillMainsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None

        return rep


class EstimateBillMainsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstimateBillMainsLive  # Replace with your model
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


class EstimateBillMainsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EstimateBillMainsTemp
        fields = "__all__"
        
class EstimateBillMainsLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = EstimateBillMainsLive
        exclude = ["branch"]

class EstimateBillMainsTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = EstimateBillMainsTemp
        fields = "__all__"


class EstimateBillMainsTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()

    class Meta:
        model = EstimateBillMainsTemp
        fields = "__all__"

class EstimateBillMainsLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()

    class Meta:
        model = EstimateBillMainsLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class EstimateBillSubLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EstimateBillSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["billing_group"] = str(instance.billing_group) if  instance.billing_group else None

        return rep


class EstimateBillSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstimateBillSubLive  # Replace with your model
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


class EstimateBillSubTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EstimateBillSubTemp
        fields = "__all__"
        
class EstimateBillSubLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    billing_group = serializers.StringRelatedField()

    class Meta:
        model = EstimateBillSubLive
        exclude = ["branch"]

class EstimateBillSubTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    billing_group = serializers.StringRelatedField()

    class Meta:
        model = EstimateBillSubTemp
        fields = "__all__"


class EstimateBillSubTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    # billing_group = BillingGroupLiveSerializer()

    class Meta:
        model = EstimateBillSubTemp
        fields = "__all__"

class EstimateBillSubLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    # billing_group = BillingGroupLiveSerializer()

    class Meta:
        model = EstimateBillSubLive
        fields = "__all__"


from registration.serializers import *

class EstimateBillTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EstimateBillTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None

        return rep


class EstimateBillTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstimateBillTempLive  # Replace with your model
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


class EstimateBillTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EstimateBillTempTemp
        fields = "__all__"
        
class EstimateBillTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = EstimateBillTempLive
        exclude = ["branch"]

class EstimateBillTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = EstimateBillTempTemp
        fields = "__all__"


class EstimateBillTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()

    class Meta:
        model = EstimateBillTempTemp
        fields = "__all__"

class EstimateBillTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()

    class Meta:
        model = EstimateBillTempLive
        fields = "__all__"


from registration.serializers import *

class PatientBarCodeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientBarCodeLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None

        return rep


class PatientBarCodeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientBarCodeLive  # Replace with your model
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


class PatientBarCodeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientBarCodeTemp
        fields = "__all__"
        
class PatientBarCodeLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = PatientBarCodeLive
        exclude = ["branch"]

class PatientBarCodeTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = PatientBarCodeTemp
        fields = "__all__"


class PatientBarCodeTempPASerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientBarCodeTemp
        fields = "__all__"

class PatientBarCodeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientBarCodeLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class PatientVisitMainsLiveSerializers(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField()

    class Meta:
        model = PatientVisitMainsLive
        fields = '__all__'

    def get_patient_name(self, obj):
        if obj.uhid:
            return f"{obj.uhid.first_name} {obj.uhid.last_name}".strip()
        return ""


class PatientVisitMainsLiveSerializer(serializers.ModelSerializer):
    # visit_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()

    class Meta:
        model = PatientVisitMainsLive
        fields = "__all__"
        extra_kwargs = {
            "doctor": {"required": False, "allow_null": True},
            "insurance_name": {"required": False, "allow_null": True},
            "billing_group": {"required": False, "allow_null": True},
            "description": {"required": False, "allow_blank": True, "allow_null": True},
        }

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid.uhid)if instance.uhid else None
        rep["patient_name"] = str(instance.uhid.first_name)if instance.uhid else None
        rep["ph_no"] = str(instance.uhid.patient_phone)if instance.uhid else None


        rep["visit_type"] = str(instance.visit_type.visit_type) if  instance.visit_type else None
        rep["billing_group"] = str(instance.billing_group) if  instance.billing_group else None
        rep["insurance_name"] = str(instance.insurance_name.corporate_name) if  instance.insurance_name else None
        rep["doctor"] = str(instance.doctor) if  instance.doctor else None
        rep["clinical_department"] = str(instance.clinical_department.clinical_department) if  instance.clinical_department else None

        return rep


class PatientVisitMainsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientVisitMainsLive  # Replace with your model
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


class PatientVisitMainsTempSerializer(serializers.ModelSerializer):
    # visit_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientVisitMainsTemp
        fields = "__all__"
        
class PatientVisitMainsLiveSerializerView(serializers.ModelSerializer):
    visit_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_type = serializers.StringRelatedField()
    billing_group = serializers.StringRelatedField()
    insurance_name = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()
    clinical_department = serializers.StringRelatedField()

    class Meta:
        model = PatientVisitMainsLive
        exclude = ["branch"]

class PatientVisitMainsTempSerializerView(serializers.ModelSerializer):
    visit_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_type = serializers.StringRelatedField()
    billing_group = serializers.StringRelatedField()
    insurance_name = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()
    clinical_department = serializers.StringRelatedField()

    class Meta:
        model = PatientVisitMainsTemp
        fields = "__all__"


class PatientVisitMainsTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # visit_type = VisitTypeMasterLiveSerializer()
    # billing_group = BillingGroupLiveSerializer()
    # insurance_name = CorporateMasterLiveSerializer()
    # doctor = DoctorTableLiveSerializer()
    # clinical_department = ClinicalDepartmentLiveSerializer()

    class Meta:
        model = PatientVisitMainsTemp
        fields = "__all__"

class PatientVisitMainsLiveViewSerializer(serializers.ModelSerializer): #use
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    visit_type = VisitTypeMasterLiveSerializer()
    billing_group = BillingGroupLiveSerializer()
    insurance_name = CorporateMasterLiveSerializer()
    doctor = DoctorTableLiveSerializer()
    clinical_department = ClinicalDepartmentLiveSerializer()

    class Meta:
        model = PatientVisitMainsLive
        fields = "__all__"
        
class PatientVisitMainsLiveFilterSerializer(serializers.ModelSerializer): #use
    
    class Meta:
        model = PatientVisitMainsLive
        fields = "__all__"


from registration.serializers import *

class OpdBillingMainLiveSerializer(serializers.ModelSerializer):
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdBillingMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        # rep["visit_no"] = str(instance.visit_no) if  instance.visit_no else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.visit_no else None
        # rep["visit_no_code"] = str(instance.visit_no.code) if  instance.visit_no else None

        return rep

class OpdBillingSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdBillingMainLive
        fields = "__all__"
        extra_kwargs = {
            "payment_mode": {"required": False, "allow_blank": True, "allow_null": True},
            "insurance_amt": {"required": False, "allow_null": True},
        }

class OpdBillingMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdBillingMainLive  # Replace with your model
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

class OpdBillingMainTempSerializer(serializers.ModelSerializer):
    # bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdBillingMainTemp
        fields = "__all__"
        
class OpdBillingMainLiveSerializerView(serializers.ModelSerializer):
    # bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_no = serializers.StringRelatedField()

    class Meta:
        model = OpdBillingMainLive
        exclude = ["branch"]

class OpdBillingMainTempSerializerView(serializers.ModelSerializer):
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_no = serializers.StringRelatedField()

    class Meta:
        model = OpdBillingMainTemp
        fields = "__all__"

class OpdBillingMainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_no = PatientVisitMainsLiveSerializer()
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdBillingMainTemp
        fields = "__all__"

class OpdBillingMainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializerView()
    visit_no = PatientVisitMainsLiveSerializer()
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdBillingMainLive
        fields = "__all__"

class OpdBillingMainLiveViewSerializer1(serializers.ModelSerializer):

    class Meta:
        model = OpdBillingMainLive
        fields = "__all__"
    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid.uhid) if  instance.uhid else None
       
        return rep
from registration.serializers import *
from master.serializers import *

class OpdBillingTemperLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdBillingTemperLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_no"] = str(instance.visit_no) if  instance.visit_no.visit_id else None
        rep["service_name"] = str(instance.service_name.code) if  instance.service_name.service_service else None
        rep["service_names"] = str(instance.service_name) if  instance.service_name.service_service else None

        return rep

class OpdBillingTemperExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdBillingTemperLive  # Replace with your model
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

class OpdBillingTemperTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdBillingTemperTemp
        fields = "__all__"
        
class OpdBillingTemperLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdBillingTemperLive
        exclude = ["branch"]

class OpdBillingTemperTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdBillingTemperTemp
        fields = "__all__"

class OpdBillingTemperTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_no = PatientVisitMainsLiveSerializer()
    # service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = OpdBillingTemperTemp
        fields = "__all__"

class OpdBillingTemperLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_no = PatientVisitMainsLiveSerializer()
    # service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = OpdBillingTemperLive
        fields = "__all__"

from registration.serializers import *

class PatientFeedbackLiveSerializer(serializers.ModelSerializer):
    # datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientFeedbackLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None

        return rep

class PatientFeedbackExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientFeedbackLive  # Replace with your model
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

class PatientFeedbackTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PatientFeedbackTemp
        fields = "__all__"
        
class PatientFeedbackLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PatientFeedbackLive
        exclude = ["branch"]

class PatientFeedbackTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PatientFeedbackTemp
        fields = "__all__"

class PatientFeedbackTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PatientFeedbackTemp
        fields = "__all__"

class PatientFeedbackLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PatientFeedbackLive
        fields = "__all__"

from registration.serializers import *

class CancelBillRemarkLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CancelBillRemarkLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None

        return rep

class CancelBillRemarkExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CancelBillRemarkLive  # Replace with your model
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

class CancelBillRemarkTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CancelBillRemarkTemp
        fields = "__all__"
        
class CancelBillRemarkLiveSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()

    class Meta:
        model = CancelBillRemarkLive
        exclude = ["branch"]

class CancelBillRemarkTempSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()

    class Meta:
        model = CancelBillRemarkTemp
        fields = "__all__"

class CancelBillRemarkTempPASerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()

    class Meta:
        model = CancelBillRemarkTemp
        fields = "__all__"

class CancelBillRemarkLiveViewSerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()

    class Meta:
        model = CancelBillRemarkLive
        fields = "__all__"

from registration.serializers import *

class OPDBillDiscountRemarkLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OPDBillDiscountRemarkLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None

        return rep


class OPDBillDiscountRemarkExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OPDBillDiscountRemarkLive  # Replace with your model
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


class OPDBillDiscountRemarkTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OPDBillDiscountRemarkTemp
        fields = "__all__"
        
class OPDBillDiscountRemarkLiveSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()

    class Meta:
        model = OPDBillDiscountRemarkLive
        exclude = ["branch"]

class OPDBillDiscountRemarkTempSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()

    class Meta:
        model = OPDBillDiscountRemarkTemp
        fields = "__all__"

class OPDBillDiscountRemarkTempPASerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()

    class Meta:
        model = OPDBillDiscountRemarkTemp
        fields = "__all__"

class OPDBillDiscountRemarkLiveViewSerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()

    class Meta:
        model = OPDBillDiscountRemarkLive
        fields = "__all__"

from registration.serializers import *
from master.serializers import *

class OpdBillingSubLiveSerializer(serializers.ModelSerializer):
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdBillingSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None
        rep["service_name"] = str(instance.service_name) if  instance.service_name else None

        return rep

class OpdBillingSubLiveSerializer1(serializers.ModelSerializer):

    class Meta:
        model = OpdBillingSubLive
        fields = "__all__"

class OpdBillingSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdBillingSubLive  # Replace with your model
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

class OpdBillingSubTempSerializer(serializers.ModelSerializer):
    # bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdBillingSubTemp
        fields = "__all__"
        
class OpdBillingSubLiveSerializerView(serializers.ModelSerializer):
    # bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    bill_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdBillingSubLive
        exclude = ["branch"]

class OpdBillingSubTempSerializerView(serializers.ModelSerializer):
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    bill_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdBillingSubTemp
        fields = "__all__"

class OpdBillingSubTempPASerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = OpdBillingSubTemp
        fields = "__all__"

class OpdBillingSubLiveViewSerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    bill_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # service_name = ServiceChargeMasterLiveSerializer()

    class Meta:
        model = OpdBillingSubLive
        fields = "__all__"

from registration.serializers import *
from master.serializers import *

class OpdPaymentLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdPaymentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_no"] = str(instance.visit_no) if  instance.visit_no else None
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None
        rep["mode_type"] = str(instance.mode_type) if  instance.mode_type else None

        return rep

class OpdPaymentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdPaymentLive  # Replace with your model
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

class OpdPaymentTempSerializer(serializers.ModelSerializer):
    # date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = OpdPaymentTemp
        fields = "__all__"
        
class OpdPaymentLiveSerializerView(serializers.ModelSerializer):
    # date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_no = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    mode_type = serializers.StringRelatedField()

    class Meta:
        model = OpdPaymentLive
        exclude = ["branch"]

class OpdPaymentTempSerializerView(serializers.ModelSerializer):
    # date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_no = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    mode_type = serializers.StringRelatedField()

    class Meta:
        model = OpdPaymentTemp
        fields = "__all__"

class OpdPaymentTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_no = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # mode_type = PaymentModeLiveSerializer()

    class Meta:
        model = OpdPaymentTemp
        fields = "__all__"

class OpdPaymentLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveUpdatedSerializer()
    visit_no = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # mode_type = PaymentModeLiveSerializer()

    class Meta:
        model = OpdPaymentLive
        fields = "__all__"

# 27/06 tamil
class PatientProfileLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientProfileLive
        fields = '__all__'

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["title"] = str(instance.title) if instance.title else None
        rep["title_code"] = str(instance.title.code) if instance.title else None
        rep["gender"] = str(instance.gender) if instance.gender else None
        rep["gender_code"] = str(instance.gender.code) if instance.gender else None
        rep["blood_group"] = str(instance.blood_group) if instance.blood_group else None
        rep["blood_group_code"] = str(instance.blood_group.code) if instance.blood_group else None
        rep["marital_status"] = str(instance.marital_status) if instance.marital_status else None
        rep["marital_status_code"] = str(instance.marital_status.code) if instance.marital_status else None
        rep["city"] = str(instance.city) if instance.city else None
        rep["city_code"] = str(instance.city.code) if instance.city else None
        rep["state"] = str(instance.state) if instance.state else None
        rep["state_code"] = str(instance.state.code) if instance.state else None
        rep["country"] = str(instance.country) if instance.country else None
        rep["country_code"] = str(instance.country.code) if instance.country else None
        rep["relationship"] = str(instance.relationship) if instance.relationship else None
        rep["relationship_code"] = str(instance.relationship.code) if instance.relationship else None
        return rep

class PatientProfileLiveSerializerView(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    title = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    marital_status = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()
    country = serializers.StringRelatedField()
    relationship = serializers.StringRelatedField()

    class Meta:
        model = PatientProfileLive
        exclude = ["user", "uhid"]

