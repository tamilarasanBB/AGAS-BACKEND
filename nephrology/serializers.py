from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class AccessSiteInfectionLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteInfectionLive
        fields = "__all__"

   


class AccessSiteInfectionExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessSiteInfectionLive  # Replace with your model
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


class AccessSiteInfectionTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteInfectionTemp
        fields = "__all__"
        
class AccessSiteInfectionLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = AccessSiteInfectionLive
        exclude = ["branch"]

class AccessSiteInfectionTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = AccessSiteInfectionTemp
        fields = "__all__"


class AccessSiteInfectionTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteInfectionTemp
        fields = "__all__"

class AccessSiteInfectionLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteInfectionLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class AddDrugsDialysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = AddDrugsDialysisLive
        fields = '__all__'

class AddDrugsDialysisSerializersview(serializers.ModelSerializer):
    doctor = DoctorTableLiveSerializerView()
    class Meta:
        model = AddDrugsDialysisLive
        fields = '__all__'

class AddDrugsDialysisLiveSerializer(serializers.ModelSerializer):
    # date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AddDrugsDialysisLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id.visit_id ) if  instance.visit_id else None
        rep["medicine_name"] = str(instance.medicine_name) if  instance.medicine_name else None
        rep["doctor"] = str(instance.doctor) if  instance.doctor else None

        return rep


class AddDrugsDialysisExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AddDrugsDialysisLive  # Replace with your model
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


class AddDrugsDialysisTempSerializer(serializers.ModelSerializer):
    # date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AddDrugsDialysisTemp
        fields = "__all__"
        
class AddDrugsDialysisLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    medicine_name = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()

    class Meta:
        model = AddDrugsDialysisLive
        exclude = ["branch"]

class AddDrugsDialysisTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    medicine_name = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()

    class Meta:
        model = AddDrugsDialysisTemp
        fields = "__all__"


class AddDrugsDialysisTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    medicine_name = MachineNameLiveSerializer()
    doctor = DoctorTableLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AddDrugsDialysisTemp
        fields = "__all__"

class AddDrugsDialysisLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    medicine_name = MachineNameLiveSerializer()
    doctor = DoctorTableLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AddDrugsDialysisLive
        fields = "__all__"


from registration.serializers import *

class IntraDialysisPerHourInputLivesSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = IntraDialysisPerHourInputLive
        fields = "__all__"

class IntraDialysisPerHourInputLivesSerializerviews(serializers.ModelSerializer):

    class Meta:
        model = IntraDialysisPerHourInputLive
        fields = "__all__"

class IntraDialysisPerHourInputLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IntraDialysisPerHourInputLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None

        return rep


class IntraDialysisPerHourInputExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IntraDialysisPerHourInputLive  # Replace with your model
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


class IntraDialysisPerHourInputTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IntraDialysisPerHourInputTemp
        fields = "__all__"
        
class IntraDialysisPerHourInputLiveSerializerView(serializers.ModelSerializer):

    # uhid = serializers.StringRelatedField()
    # visit_id = serializers.StringRelatedField()

    class Meta:
        model = IntraDialysisPerHourInputLive
        exclude = ["branch"]

class IntraDialysisPerHourInputTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = IntraDialysisPerHourInputTemp
        fields = "__all__"


class IntraDialysisPerHourInputTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = IntraDialysisPerHourInputTemp
        fields = "__all__"

class IntraDialysisPerHourInputLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = IntraDialysisPerHourInputLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class PermanentAccessLivesapiSerializer(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessLive
        fields = "__all__"

class PermanentAccessLivesSerializer(serializers.ModelSerializer):
    access_site =AccessSiteLiveSerializerView()
    doctor_name = DoctorTableLiveSerializerView()
    prim_aces = PermanentAccessMasterLiveSerializerView()

    class Meta:
        model = PermanentAccessLive
        fields = "__all__"

class PermanentAccessLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["prim_aces"] = str(instance.prim_aces) if  instance.prim_aces else None
        rep["doctor_name"] = str(instance.doctor_name) if  instance.doctor_name else None
        rep["access_site"] = str(instance.access_site) if  instance.access_site else None

        return rep


class PermanentAccessExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PermanentAccessLive  # Replace with your model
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


class PermanentAccessTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessTemp
        fields = "__all__"
        
class PermanentAccessLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    prim_aces = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()
    access_site = serializers.StringRelatedField()

    class Meta:
        model = PermanentAccessLive
        exclude = ["branch"]

class PermanentAccessTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    prim_aces = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()
    access_site = serializers.StringRelatedField()

    class Meta:
        model = PermanentAccessTemp
        fields = "__all__"


class PermanentAccessTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    prim_aces = PermanentAccessMasterLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()
    access_site = AccessSiteLiveSerializer()

    class Meta:
        model = PermanentAccessTemp
        fields = "__all__"

class PermanentAccessLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    prim_aces = PermanentAccessMasterLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()
    access_site = AccessSiteLiveSerializer()

    class Meta:
        model = PermanentAccessLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *
class PostDialysisDetailsLivesSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    status = DialysisStatusMasterLiveSerializerView()
    closing_attendent = ClosingAttendentLiveSerializerView()
    completion_status = CompletionStatusMasterLiveSerializerView()
    shift = DialysisShiftMasterLiveSerializerView()
    bruit_thrill = BruitThrillLiveSerializerView()
    class Meta:
        model = PostDialysisDetailsLive
        fields = "__all__"

class PostDialysisDetailsoNELiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostDialysisDetailsLive
        fields = "__all__"

class PostDialysisDetailsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostDialysisDetailsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["status"] = str(instance.status) if  instance.status else None
        rep["closing_attendent"] = str(instance.closing_attendent) if  instance.closing_attendent else None
        rep["completion_status"] = str(instance.completion_status) if  instance.completion_status else None
        rep["shift"] = str(instance.shift) if  instance.shift else None
        rep["dialyzer_rating"] = str(instance.dialyzer_rating) if  instance.dialyzer_rating else None
        rep["bruit_thrill"] = str(instance.bruit_thrill) if  instance.bruit_thrill else None

        return rep


class PostDialysisDetailsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostDialysisDetailsLive  # Replace with your model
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


class PostDialysisDetailsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostDialysisDetailsTemp
        fields = "__all__"
        
class PostDialysisDetailsLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    status = serializers.StringRelatedField()
    closing_attendent = serializers.StringRelatedField()
    completion_status = serializers.StringRelatedField()
    shift = serializers.StringRelatedField()
    dialyzer_rating = serializers.StringRelatedField()
    bruit_thrill = serializers.StringRelatedField()

    class Meta:
        model = PostDialysisDetailsLive
        exclude = ["branch"]

class PostDialysisDetailsTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    status = serializers.StringRelatedField()
    closing_attendent = serializers.StringRelatedField()
    completion_status = serializers.StringRelatedField()
    shift = serializers.StringRelatedField()
    dialyzer_rating = serializers.StringRelatedField()
    bruit_thrill = serializers.StringRelatedField()

    class Meta:
        model = PostDialysisDetailsTemp
        fields = "__all__"


class PostDialysisDetailsTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    status = DialysisStatusMasterLiveSerializer()
    closing_attendent = ClosingAttendentLiveSerializer()
    completion_status = CompletionStatusMasterLiveSerializer()
    shift = DialysisShiftMasterLiveSerializer()
    dialyzer_rating = DialyzerRatingMasterLiveSerializer()
    bruit_thrill = BruitThrillLiveSerializer()

    class Meta:
        model = PostDialysisDetailsTemp
        fields = "__all__"

class PostDialysisDetailsLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    status = DialysisStatusMasterLiveSerializer()
    closing_attendent = ClosingAttendentLiveSerializer()
    completion_status = CompletionStatusMasterLiveSerializer()
    shift = DialysisShiftMasterLiveSerializer()
    dialyzer_rating = DialyzerRatingMasterLiveSerializer()
    bruit_thrill = BruitThrillLiveSerializer()

    class Meta:
        model = PostDialysisDetailsLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class PostDialysisDischargeSheetLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostDialysisDischargeSheetLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["access"] = str(instance.access) if  instance.access else None
        rep["status"] = str(instance.status) if  instance.status else None
        rep["duration"] = str(instance.duration) if  instance.duration else None

        return rep


class PostDialysisDischargeSheetExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostDialysisDischargeSheetLive  # Replace with your model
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


class PostDialysisDischargeSheetTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostDialysisDischargeSheetTemp
        fields = "__all__"
        
class PostDialysisDischargeSheetLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    access = serializers.StringRelatedField()
    status = serializers.StringRelatedField()
    duration = serializers.StringRelatedField()

    class Meta:
        model = PostDialysisDischargeSheetLive
        exclude = ["branch"]

class PostDialysisDischargeSheetTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    access = serializers.StringRelatedField()
    status = serializers.StringRelatedField()
    duration = serializers.StringRelatedField()

    class Meta:
        model = PostDialysisDischargeSheetTemp
        fields = "__all__"


class PostDialysisDischargeSheetTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    access = DialysisAccessMasterLiveSerializer()
    status = DialysisStatusMasterLiveSerializer()
    duration = DialysisDurationLiveSerializer()

    class Meta:
        model = PostDialysisDischargeSheetTemp
        fields = "__all__"

class PostDialysisDischargeSheetLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    access = DialysisAccessMasterLiveSerializer()
    status = DialysisStatusMasterLiveSerializer()
    duration = DialysisDurationLiveSerializer()

    class Meta:
        model = PostDialysisDischargeSheetLive
        fields = "__all__"


from registration.serializers import *

class PreDialysisAssessmentLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreDialysisAssessmentLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["uhid"] = str(instance.uhid) if  instance.uhid else None
    #     rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None

    #     return rep


class PreDialysisAssessmentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreDialysisAssessmentLive  # Replace with your model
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


class PreDialysisAssessmentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreDialysisAssessmentTemp
        fields = "__all__"
        
class PreDialysisAssessmentLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PreDialysisAssessmentLive
        exclude = ["branch"]

class PreDialysisAssessmentTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PreDialysisAssessmentTemp
        fields = "__all__"


class PreDialysisAssessmentTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PreDialysisAssessmentTemp
        fields = "__all__"

class PreDialysisAssessmentLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PreDialysisAssessmentLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *
from nephrology.serializers import *

class PreDialysisDetailsLivesSerializer(serializers.ModelSerializer):
    # uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = PreDialysisDetailsLive
        fields = "__all__"
        
class PreDialysisDetailsLiSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    status = DialysisStatusMasterLiveSerializerView()
    physian = DoctorTableLiveSerializerView()
    primary_dialysis_theraphy = PrimaryDialysisTheropistLiveSerializerView()
    secondry_dialysis_theraphy = SecondryDialysisTheropistLiveSerializerView()
    cannulation_nurse = CannulationNurseLiveSerializerView()
    location = LocationMasterLiveSerializerView()
    asset_type = AssetTypeLiveSerializerView()
    machine_name = MachineNameLiveSerializerView()
    bruit_thrill = BruitThrillLiveSerializerView()
    access_site = AccessSiteLiveSerializerView()
    dialysis_type = DialysateTypeLiveSerializerView()
    completion_status = CompletionStatusMasterLiveSerializerView()
    needle_type = NeedleTypeLiveSerializerView()
    dialyser = DialyzerLiveSerializerView()
    rating= RatingLiveSerializerView()
    anticoagulation = AnticoagulationLiveSerializerView()
    heparin_type = HeparinTypeLiveSerializerView()
    
    

    class Meta:
        model = PreDialysisDetailsLive
        fields = "__all__"
        

class PreDialysisDetailsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreDialysisDetailsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id.visit_id) if  instance.visit_id else None
        rep["status"] = str(instance.status) if  instance.status else None
        rep["physian"] = str(instance.physian) if  instance.physian else None
        rep["primary_dialysis_theraphy"] = str(instance.primary_dialysis_theraphy) if  instance.primary_dialysis_theraphy else None
        rep["secondry_dialysis_theraphy"] = str(instance.secondry_dialysis_theraphy) if  instance.secondry_dialysis_theraphy else None
        rep["cannulation_nurse"] = str(instance.cannulation_nurse) if  instance.cannulation_nurse else None
        rep["location"] = str(instance.location) if  instance.location else None
        rep["machine_name"] = str(instance.machine_name) if  instance.machine_name else None
        rep["asset_type"] = str(instance.asset_type) if  instance.asset_type else None
        rep["bruit_thrill"] = str(instance.bruit_thrill) if  instance.bruit_thrill else None
        rep["access_site"] = str(instance.access_site) if  instance.access_site else None
        rep["access_site_infection"] = str(instance.access_site_infection) if  instance.access_site_infection else None
        rep["iso_uf"] = str(instance.iso_uf) if  instance.iso_uf else None
        rep["dialysis_type"] = str(instance.dialysis_type) if  instance.dialysis_type else None
        rep["completion_status"] = str(instance.completion_status) if  instance.completion_status else None
        rep["needle_type"] = str(instance.needle_type) if  instance.needle_type else None
        rep["dialyser"] = str(instance.dialyser) if  instance.dialyser else None
        rep["rating"] = str(instance.rating) if  instance.rating else None
        rep["anticoagulation"] = str(instance.anticoagulation) if  instance.anticoagulation else None
        rep["heparin_type"] = str(instance.heparin_type) if  instance.heparin_type else None

        return rep


class PreDialysisDetailsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreDialysisDetailsLive  # Replace with your model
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


class PreDialysisDetailsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreDialysisDetailsTemp
        fields = "__all__"
        
class PreDialysisDetailsLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    status = serializers.StringRelatedField()
    physian = serializers.StringRelatedField()
    primary_dialysis_theraphy = serializers.StringRelatedField()
    secondry_dialysis_theraphy = serializers.StringRelatedField()
    cannulation_nurse = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    machine_name = serializers.StringRelatedField()
    asset_type = serializers.StringRelatedField()
    bruit_thrill = serializers.StringRelatedField()
    access_site = serializers.StringRelatedField()
    access_site_infection = serializers.StringRelatedField()
    iso_uf = serializers.StringRelatedField()
    dialysis_type = serializers.StringRelatedField()
    completion_status = serializers.StringRelatedField()
    needle_type = serializers.StringRelatedField()
    dialyser = serializers.StringRelatedField()
    rating = serializers.StringRelatedField()
    anticoagulation = serializers.StringRelatedField()
    heparin_type = serializers.StringRelatedField()

    class Meta:
        model = PreDialysisDetailsLive
        exclude = ["branch"]

class PreDialysisDetailsTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    status = serializers.StringRelatedField()
    physian = serializers.StringRelatedField()
    primary_dialysis_theraphy = serializers.StringRelatedField()
    secondry_dialysis_theraphy = serializers.StringRelatedField()
    cannulation_nurse = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    machine_name = serializers.StringRelatedField()
    asset_type = serializers.StringRelatedField()
    bruit_thrill = serializers.StringRelatedField()
    access_site = serializers.StringRelatedField()
    access_site_infection = serializers.StringRelatedField()
    iso_uf = serializers.StringRelatedField()
    dialysis_type = serializers.StringRelatedField()
    completion_status = serializers.StringRelatedField()
    needle_type = serializers.StringRelatedField()
    dialyser = serializers.StringRelatedField()
    rating = serializers.StringRelatedField()
    anticoagulation = serializers.StringRelatedField()
    heparin_type = serializers.StringRelatedField()

    class Meta:
        model = PreDialysisDetailsTemp
        fields = "__all__"


class PreDialysisDetailsTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    status = DialysisStatusMasterLiveSerializer()
    physian = DoctorTableLiveSerializer()
    primary_dialysis_theraphy = PrimaryDialysisTheropistLiveSerializer()
    secondry_dialysis_theraphy = SecondryDialysisTheropistLiveSerializer()
    cannulation_nurse = CannulationNurseLiveSerializer()
    location = LocationMasterLiveSerializer()
    machine_name = MachineNameLiveSerializer()
    asset_type = AssetTypeLiveSerializer()
    bruit_thrill = BruitThrillLiveSerializer()
    access_site = AccessSiteLiveSerializer()
    access_site_infection = AccessSiteInfectionLiveSerializer()
    iso_uf = IsoUfLiveSerializer()
    dialysis_type = DialysateTypeLiveSerializer()
    completion_status = CompletionStatusMasterLiveSerializer()
    needle_type = NeedleTypeLiveSerializer()
    dialyser = DialyzerLiveSerializer()
    rating = RatingLiveSerializer()
    anticoagulation = AnticoagulationLiveSerializer()
    heparin_type = HeparinTypeLiveSerializer()

    class Meta:
        model = PreDialysisDetailsTemp
        fields = "__all__"

class PreDialysisDetailsLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    status = DialysisStatusMasterLiveSerializer()
    physian = DoctorTableLiveSerializer()
    primary_dialysis_theraphy = PrimaryDialysisTheropistLiveSerializer()
    secondry_dialysis_theraphy = SecondryDialysisTheropistLiveSerializer()
    cannulation_nurse = CannulationNurseLiveSerializer()
    location = LocationMasterLiveSerializer()
    machine_name = MachineNameLiveSerializer()
    asset_type = AssetTypeLiveSerializer()
    bruit_thrill = BruitThrillLiveSerializer()
    access_site = AccessSiteLiveSerializer()
    access_site_infection = AccessSiteInfectionLiveSerializer()
    iso_uf = IsoUfLiveSerializer()
    dialysis_type = DialysateTypeLiveSerializer()
    completion_status = CompletionStatusMasterLiveSerializer()
    needle_type = NeedleTypeLiveSerializer()
    dialyser = DialyzerLiveSerializer()
    rating = RatingLiveSerializer()
    anticoagulation = AnticoagulationLiveSerializer()
    heparin_type = HeparinTypeLiveSerializer()

    class Meta:
        model = PreDialysisDetailsLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class PreEquipPreparaPreDialysisLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationPreDialysisLive
        fields = "__all__"    
        

class PreEquipPreparationPreDialysisLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationPreDialysisLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["pre_equip_name"] = str(instance.pre_equip_name) if  instance.pre_equip_name else None

        return rep


class PreEquipPreparationPreDialysisExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreEquipPreparationPreDialysisLive  # Replace with your model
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


class PreEquipPreparationPreDialysisTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationPreDialysisTemp
        fields = "__all__"
        
class PreEquipPreparationPreDialysisLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    pre_equip_name = serializers.StringRelatedField()

    class Meta:
        model = PreEquipPreparationPreDialysisLive
        exclude = ["branch"]

class PreEquipPreparationPreDialysisTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    pre_equip_name = serializers.StringRelatedField()

    class Meta:
        model = PreEquipPreparationPreDialysisTemp
        fields = "__all__"


class PreEquipPreparationPreDialysisTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    pre_equip_name = PreEquipPreparationMasterLiveSerializer(many = True)

    class Meta:
        model = PreEquipPreparationPreDialysisTemp
        fields = "__all__"

class PreEquipPreparationPreDialysisLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    pre_equip_name = PreEquipPreparationMasterLiveSerializer(many = True)

    class Meta:
        model = PreEquipPreparationPreDialysisLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class PrescriptionDialysisLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PrescriptionDialysisLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["dr_name"] = str(instance.dr_name) if  instance.dr_name else None
        rep["day1"] = str(instance.day1) if  instance.day1 else None
        rep["shift1"] = str(instance.shift1) if  instance.shift1 else None
        rep["duration"] = str(instance.duration) if  instance.duration else None
        rep["day2"] = str(instance.day2) if  instance.day2 else None
        rep["weekly_frequency"] = str(instance.weekly_frequency) if  instance.weekly_frequency else None
        rep["shift2"] = str(instance.shift2) if  instance.shift2 else None
        rep["day3"] = str(instance.day3) if  instance.day3 else None
        rep["shift3"] = str(instance.shift3) if  instance.shift3 else None
        rep["dialysis_membrane"] = str(instance.dialysis_membrane) if  instance.dialysis_membrane else None
        rep["day4"] = str(instance.day4) if  instance.day4 else None
        rep["shift4"] = str(instance.shift4) if  instance.shift4 else None
        rep["day5"] = str(instance.day5) if  instance.day5 else None
        rep["shift5"] = str(instance.shift5) if  instance.shift5 else None
        rep["dialysis_type"] = str(instance.dialysis_type) if  instance.dialysis_type else None
        rep["dialyzer"] = str(instance.dialyzer) if  instance.dialyzer else None
        rep["heparin_type"] = str(instance.heparin_type) if  instance.heparin_type else None

        return rep


class PrescriptionDialysisExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrescriptionDialysisLive  # Replace with your model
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


class PrescriptionDialysisTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PrescriptionDialysisTemp
        fields = "__all__"
        
class PrescriptionDialysisLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    dr_name = serializers.StringRelatedField()
    day1 = serializers.StringRelatedField()
    shift1 = serializers.StringRelatedField()
    duration = serializers.StringRelatedField()
    day2 = serializers.StringRelatedField()
    weekly_frequency = serializers.StringRelatedField()
    shift2 = serializers.StringRelatedField()
    day3 = serializers.StringRelatedField()
    shift3 = serializers.StringRelatedField()
    dialysis_membrane = serializers.StringRelatedField()
    day4 = serializers.StringRelatedField()
    shift4 = serializers.StringRelatedField()
    day5 = serializers.StringRelatedField()
    shift5 = serializers.StringRelatedField()
    dialysis_type = serializers.StringRelatedField()
    dialyzer = serializers.StringRelatedField()
    heparin_type = serializers.StringRelatedField()

    class Meta:
        model = PrescriptionDialysisLive
        exclude = ["branch"]

class PrescriptionDialysisTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    dr_name = serializers.StringRelatedField()
    day1 = serializers.StringRelatedField()
    shift1 = serializers.StringRelatedField()
    duration = serializers.StringRelatedField()
    day2 = serializers.StringRelatedField()
    weekly_frequency = serializers.StringRelatedField()
    shift2 = serializers.StringRelatedField()
    day3 = serializers.StringRelatedField()
    shift3 = serializers.StringRelatedField()
    dialysis_membrane = serializers.StringRelatedField()
    day4 = serializers.StringRelatedField()
    shift4 = serializers.StringRelatedField()
    day5 = serializers.StringRelatedField()
    shift5 = serializers.StringRelatedField()
    dialysis_type = serializers.StringRelatedField()
    dialyzer = serializers.StringRelatedField()
    heparin_type = serializers.StringRelatedField()

    class Meta:
        model = PrescriptionDialysisTemp
        fields = "__all__"


class PrescriptionDialysisTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    dr_name = DoctorTableLiveSerializer()
    day1 = DialysisDayMasterLiveSerializer()
    shift1 = DialysisShiftMasterLiveSerializer()
    duration = DialysisDurationLiveSerializer()
    day2 = DialysisDayMasterLiveSerializer()
    weekly_frequency = WeeklyFrequencyLiveSerializer()
    shift2 = DialysisShiftMasterLiveSerializer()
    day3 = DialysisDayMasterLiveSerializer()
    shift3 = DialysisShiftMasterLiveSerializer()
    dialysis_membrane = DialysisMembraneMasterLiveSerializer()
    day4 = DialysisDayMasterLiveSerializer()
    shift4 = DialysisShiftMasterLiveSerializer()
    day5 = DialysisDayMasterLiveSerializer()
    shift5 = DialysisShiftMasterLiveSerializer()
    dialysis_type = DialysateTypeLiveSerializer()
    dialyzer = DialyzerLiveSerializer()
    heparin_type = HeparinTypeLiveSerializer()

    class Meta:
        model = PrescriptionDialysisTemp
        fields = "__all__"

class PrescriptionDialysisLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    dr_name = DoctorTableLiveSerializer()
    day1 = DialysisDayMasterLiveSerializer()
    shift1 = DialysisShiftMasterLiveSerializer()
    duration = DialysisDurationLiveSerializer()
    day2 = DialysisDayMasterLiveSerializer()
    weekly_frequency = WeeklyFrequencyLiveSerializer()
    shift2 = DialysisShiftMasterLiveSerializer()
    day3 = DialysisDayMasterLiveSerializer()
    shift3 = DialysisShiftMasterLiveSerializer()
    dialysis_membrane = DialysisMembraneMasterLiveSerializer()
    day4 = DialysisDayMasterLiveSerializer()
    shift4 = DialysisShiftMasterLiveSerializer()
    day5 = DialysisDayMasterLiveSerializer()
    shift5 = DialysisShiftMasterLiveSerializer()
    dialysis_type = DialysateTypeLiveSerializer()
    dialyzer = DialyzerLiveSerializer()
    heparin_type = HeparinTypeLiveSerializer()

    class Meta:
        model = PrescriptionDialysisLive
        fields = "__all__"

class PrescriptionDialysisLivesSerializer(serializers.ModelSerializer):
    
    dr_name = DoctorTableLiveSerializer()
    day1 = DialysisDayMasterLiveViewSerializer()
    day2 = DialysisDayMasterLiveViewSerializer()
    day3 = DialysisDayMasterLiveViewSerializer()
    day4 = DialysisDayMasterLiveViewSerializer()
    day5 = DialysisDayMasterLiveViewSerializer()
    # shift1 = ShiftMasterLiveSerializerView()
    # shift2 = ShiftMasterLiveSerializerView()
    # shift3 = ShiftMasterLiveSerializerView()
    # shift4 = ShiftMasterLiveSerializerView()
    # shift5 = ShiftMasterLiveSerializerView()
    dialyzer = DialyzerLiveSerializerView()
    dialysis_type = DialysateTypeLiveSerializerView()
    dialysis_membrane = DialysisMembraneMasterLiveSerializerView()
    weekly_frequency = WeeklyFrequencyLiveSerializerView()
    duration = DialysisDurationLiveSerializerView()
    

    class Meta:
        model = PrescriptionDialysisLive
        fields = "__all__"
        


class PrescriptionDialysisLivesSerializerFully(serializers.ModelSerializer):
    class Meta:
        model = PrescriptionDialysisLive
        fields = ['code','branch','uhid','visit_id','dr_name','prescription_date','s_date','e_date','dry_weight','dry_weight_date','diagnosis','day1','shift1','duration','day2','weekly_frequency','shift2','day3','shift3','dialysis_membrane','day4','shift4','day5','shift5','dialysis_type','dialyzer','dialysate_temperature','k_meql','ca_meal','mg_meal','glucose','target_bvp','dialysate_flow','profile1','blood_flow','profile2','bicarb','profile3','na_meql','profile4','uf_rate','ufr_profile','heparin_type','initial_dose','interim_dose','total_heparin_bolus','hourly','cut_off_time','heparin_profile','comments','is_deactivate']


class IntraDialysisLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IntraDialysisLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        return rep


class IntraDialysisExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IntraDialysisLive  # Replace with your model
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


class IntraDialysisTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IntraDialysisTemp
        fields = "__all__"
        
class IntraDialysisLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = IntraDialysisLive
        exclude = ["branch"]

class IntraDialysisTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = IntraDialysisTemp
        fields = "__all__"


class IntraDialysisTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = IntraDialysisTemp
        fields = "__all__"

class IntraDialysisLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = IntraDialysisLive
        fields = "__all__"

#mani



class TemporaryAccessLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["temp_aces"] = str(instance.temp_aces) if  instance.temp_aces else None
        rep["doctor_name"] = str(instance.doctor_name) if  instance.doctor_name else None
        rep["access_site"] = str(instance.access_site) if  instance.access_site else None

        return rep


class TemporaryAccessExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TemporaryAccessLive  # Replace with your model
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


class TemporaryAccessTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessTemp
        fields = "__all__"
        
class TemporaryAccessLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    temp_aces = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()
    access_site = serializers.StringRelatedField()

    class Meta:
        model = TemporaryAccessLive
        exclude = ["branch"]
        
        
class TemporaryAccessLiveSerializerViews(serializers.ModelSerializer):

    # uhid = serializers.StringRelatedField()
    # visit_id = serializers.StringRelatedField()
    # temp_aces = serializers.StringRelatedField()
    # doctor_name = serializers.StringRelatedField()
    # access_site = serializers.StringRelatedField()

    class Meta:
        model = TemporaryAccessLive
        exclude = ["branch"]

class TemporaryAccessTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    temp_aces = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()
    access_site = serializers.StringRelatedField()

    class Meta:
        model = TemporaryAccessTemp
        fields = "__all__"


class TemporaryAccessTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    temp_aces = TemporaryAccessMasterLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()
    access_site = AccessSiteLiveSerializer()

    class Meta:
        model = TemporaryAccessTemp
        fields = "__all__"

class TemporaryAccessLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    temp_aces = TemporaryAccessMasterLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()
    access_site = AccessSiteLiveSerializer()

    class Meta:
        model = TemporaryAccessLive
        fields = "__all__"


class SessionNoteLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = SessionNoteLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None

        return rep


class SessionNoteExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SessionNoteLive  # Replace with your model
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


class SessionNoteTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = SessionNoteTemp
        fields = "__all__"
        
class SessionNoteLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = SessionNoteLive
        exclude = ["branch"]

class SessionNoteTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = SessionNoteTemp
        fields = "__all__"


class SessionNoteTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = SessionNoteTemp
        fields = "__all__"

class SessionNoteLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = SessionNoteLive
        fields = "__all__"
        
        
        
class PatientVisitMainsLiveSerializers(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = PatientVisitMainsLive
        fields = '__all__'

    def get_patient_name(self, obj):
        if obj.uhid:
            return f"{obj.uhid.first_name} {obj.uhid.last_name}".strip()
        return ""
    
    
class TemporaryAccessMasterSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = TemporaryAccessLive
        fields = "__all__"
        
        
class TemporaryAccessMasSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    doctor_name = DoctorTableLiveSerializerView()
    access_site = AccessSiteLiveSerializerView()
    temp_aces = TemporaryAccessLiveSerializerView()
    class Meta:
        model = TemporaryAccessLive
        fields = "__all__"

class TemporaryAccessMasterAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = TemporaryAccessLive
        fields = "__all__"



class PostDialysisDischargeSheetSerializer(serializers.ModelSerializer):
    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    access = serializers.StringRelatedField()
    status = serializers.StringRelatedField()
    duration = serializers.StringRelatedField()
    class Meta:
        model = PostDialysisDischargeSheetLive
        fields = "__all__"

class PostDialysisDischargeSheetAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = PostDialysisDischargeSheetLive
        fields = "__all__"
        
        
        
class PostDialysisDischargeSheetsSerializer(serializers.ModelSerializer):
    
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    duration = DialysisDurationLiveSerializer()
    access = DialysisAccessMasterLiveSerializer()
    status = DialysisStatusMasterLiveSerializer()
    # duration = DialysisDurationLiveSerializer()
    
    class Meta:
        model = PostDialysisDischargeSheetLive
        fields = "__all__"
        
        
        
        
class PostEquipPreparationMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostEquipPreparationMasterLive
        fields = "__all__"

class PostEquipPreparationMasterAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = PostEquipPreparationMasterLive
        fields = "__all__"
        
        
class PostEquipPreparationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostEquip_preparationLive
        fields = "__all__"

class PostEquipPreparationAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = PostEquip_preparationLive
        fields = "__all__"
        
        
class IntraDialysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = IntraDialysisLive
        fields = "__all__"

class IntraDialysisAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = IntraDialysisLive
        fields = "__all__"






class SessionNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = SessionNoteLive
        fields = "__all__"

class SessionNoteAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = SessionNoteLive
        fields = "__all__"
        
        
class IncidentSerializer(serializers.ModelSerializer):
    # session = serializers.StringRelatedField()
    class Meta:
        model = IncidentLive
        fields = "__all__"

class IncidentAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = IncidentLive
        fields = "__all__"
        
        
class IntraDialysisNewSerializer(serializers.ModelSerializer):
    class Meta:
        model = IntraDialysisNewLive
        fields = "__all__"

class IntraDialysisNewAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = IntraDialysisNewLive
        fields = "__all__"
