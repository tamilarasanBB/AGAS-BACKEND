from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class SurgicalSafetyChecklistIdentityChoicesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = SurgicalSafetyChecklistIdentityChoicesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class SurgicalSafetyChecklistIdentityChoicesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SurgicalSafetyChecklistIdentityChoicesLive  # Replace with your model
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


class SurgicalSafetyChecklistIdentityChoicesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = SurgicalSafetyChecklistIdentityChoicesTemp
        fields = "__all__"
        
class SurgicalSafetyChecklistIdentityChoicesLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = SurgicalSafetyChecklistIdentityChoicesLive
        exclude = ["branch"]

class SurgicalSafetyChecklistIdentityChoicesTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = SurgicalSafetyChecklistIdentityChoicesTemp
        fields = "__all__"


class SurgicalSafetyChecklistIdentityChoicesTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = SurgicalSafetyChecklistIdentityChoicesTemp
        fields = "__all__"

class SurgicalSafetyChecklistIdentityChoicesLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = SurgicalSafetyChecklistIdentityChoicesLive
        fields = "__all__"


from master.serializers import *

class AvailableDayScheduleMasterTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AvailableDayScheduleMasterTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doctor_id"] = str(instance.doctor_id) if  instance.doctor_id else None

        return rep


class AvailableDayScheduleMasterTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AvailableDayScheduleMasterTempLive  # Replace with your model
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


class AvailableDayScheduleMasterTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AvailableDayScheduleMasterTempTemp
        fields = "__all__"
        
class AvailableDayScheduleMasterTempLiveSerializerView(serializers.ModelSerializer):

    doctor_id = serializers.StringRelatedField()

    class Meta:
        model = AvailableDayScheduleMasterTempLive
        exclude = ["branch"]

class AvailableDayScheduleMasterTempTempSerializerView(serializers.ModelSerializer):

    doctor_id = serializers.StringRelatedField()

    class Meta:
        model = AvailableDayScheduleMasterTempTemp
        fields = "__all__"


class AvailableDayScheduleMasterTempTempPASerializer(serializers.ModelSerializer):
    doctor_id = DoctorTableLiveSerializer()

    class Meta:
        model = AvailableDayScheduleMasterTempTemp
        fields = "__all__"

class AvailableDayScheduleMasterTempLiveViewSerializer(serializers.ModelSerializer):
    doctor_id = DoctorTableLiveSerializer()

    class Meta:
        model = AvailableDayScheduleMasterTempLive
        fields = "__all__"


from master.serializers import *

class OPDoctorsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OPDoctorsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doctor_id"] = str(instance.doctor_id) if  instance.doctor_id else None

        return rep


class OPDoctorsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OPDoctorsLive  # Replace with your model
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


class OPDoctorsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OPDoctorsTemp
        fields = "__all__"
        
class OPDoctorsLiveSerializerView(serializers.ModelSerializer):

    doctor_id = serializers.StringRelatedField()

    class Meta:
        model = OPDoctorsLive
        exclude = ["branch"]

class OPDoctorsTempSerializerView(serializers.ModelSerializer):

    doctor_id = serializers.StringRelatedField()

    class Meta:
        model = OPDoctorsTemp
        fields = "__all__"


class OPDoctorsTempPASerializer(serializers.ModelSerializer):
    doctor_id = DoctorTableLiveSerializer()

    class Meta:
        model = OPDoctorsTemp
        fields = "__all__"

class OPDoctorsLiveViewSerializer(serializers.ModelSerializer):
    doctor_id = DoctorTableLiveSerializer()

    class Meta:
        model = OPDoctorsLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *

class AdmittedOTBookingLiveSerializer(serializers.ModelSerializer):
    date_booking = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AdmittedOTBookingLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["op_theater"] = str(instance.op_theater) if  instance.op_theater else None
        rep["surgery_procedure"] = str(instance.surgery_procedure) if  instance.surgery_procedure else None
        rep["group"] = str(instance.group) if  instance.group else None
        rep["subgroup"] = str(instance.subgroup) if  instance.subgroup else None

        return rep


class AdmittedOTBookingExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmittedOTBookingLive  # Replace with your model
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


class AdmittedOTBookingTempSerializer(serializers.ModelSerializer):
    date_booking = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = AdmittedOTBookingTemp
        fields = "__all__"
        
class AdmittedOTBookingLiveSerializerView(serializers.ModelSerializer):
    date_booking = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_theater = serializers.StringRelatedField()
    surgery_procedure = serializers.StringRelatedField()
    group = serializers.StringRelatedField()
    subgroup = serializers.StringRelatedField()

    class Meta:
        model = AdmittedOTBookingLive
        exclude = ["branch"]

class AdmittedOTBookingTempSerializerView(serializers.ModelSerializer):
    date_booking = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_theater = serializers.StringRelatedField()
    surgery_procedure = serializers.StringRelatedField()
    group = serializers.StringRelatedField()
    subgroup = serializers.StringRelatedField()

    class Meta:
        model = AdmittedOTBookingTemp
        fields = "__all__"


class AdmittedOTBookingTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    date_booking = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    op_theater = OTMasterLiveSerializer()
    surgery_procedure = ServiceMasterLiveSerializer()
    group = ServiceDepartmentLiveSerializer()
    subgroup = ServiceSubDepartmentLiveSerializer()

    class Meta:
        model = AdmittedOTBookingTemp
        fields = "__all__"

class AdmittedOTBookingLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    date_booking = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    op_theater = OTMasterLiveSerializer()
    surgery_procedure = ServiceMasterLiveSerializer()
    group = ServiceDepartmentLiveSerializer()
    subgroup = ServiceSubDepartmentLiveSerializer()

    class Meta:
        model = AdmittedOTBookingLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from ot.serializers import *

class SurgicalSafetyChecklistLiveSerializer(serializers.ModelSerializer):
    date_of_time_surgery = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = SurgicalSafetyChecklistLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["identity"] = str(instance.identity) if  instance.identity else None
        rep["site_marketing"] = str(instance.site_marketing) if  instance.site_marketing else None
        rep["procedure"] = str(instance.procedure) if  instance.procedure else None
        rep["consent"] = str(instance.consent) if  instance.consent else None
        rep["anaesthesia_safety"] = str(instance.anaesthesia_safety) if  instance.anaesthesia_safety else None
        rep["pulse_oxidate"] = str(instance.pulse_oxidate) if  instance.pulse_oxidate else None
        rep["patient_have_allergy"] = str(instance.patient_have_allergy) if  instance.patient_have_allergy else None
        rep["difficult_airways"] = str(instance.difficult_airways) if  instance.difficult_airways else None
        rep["risk_of"] = str(instance.risk_of) if  instance.risk_of else None
        rep["conform_all_team"] = str(instance.conform_all_team) if  instance.conform_all_team else None
        rep["patient"] = str(instance.patient) if  instance.patient else None
        rep["site"] = str(instance.site) if  instance.site else None
        rep["procedure_surgeon"] = str(instance.procedure_surgeon) if  instance.procedure_surgeon else None
        rep["unexpected_steps"] = str(instance.unexpected_steps) if  instance.unexpected_steps else None
        rep["operation_duration"] = str(instance.operation_duration) if  instance.operation_duration else None
        rep["anticipated"] = str(instance.anticipated) if  instance.anticipated else None
        rep["specific_patient_concerns"] = str(instance.specific_patient_concerns) if  instance.specific_patient_concerns else None
        rep["sterility"] = str(instance.sterility) if  instance.sterility else None
        rep["equipments_received"] = str(instance.equipments_received) if  instance.equipments_received else None
        rep["antibiotics_prophylaxis"] = str(instance.antibiotics_prophylaxis) if  instance.antibiotics_prophylaxis else None
        rep["essential_imaging"] = str(instance.essential_imaging) if  instance.essential_imaging else None
        rep["procedure_done"] = str(instance.procedure_done) if  instance.procedure_done else None
        rep["instrument_sponge"] = str(instance.instrument_sponge) if  instance.instrument_sponge else None
        rep["specimen_is_labeled"] = str(instance.specimen_is_labeled) if  instance.specimen_is_labeled else None
        rep["equipment_problems"] = str(instance.equipment_problems) if  instance.equipment_problems else None
        rep["surgeon_anaesthesia_professiona"] = str(instance.surgeon_anaesthesia_professiona) if  instance.surgeon_anaesthesia_professiona else None

        return rep


class SurgicalSafetyChecklistExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SurgicalSafetyChecklistLive  # Replace with your model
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


class SurgicalSafetyChecklistTempSerializer(serializers.ModelSerializer):
    date_of_time_surgery = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = SurgicalSafetyChecklistTemp
        fields = "__all__"
        
class SurgicalSafetyChecklistLiveSerializerView(serializers.ModelSerializer):
    date_of_time_surgery = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    identity = serializers.StringRelatedField()
    site_marketing = serializers.StringRelatedField()
    procedure = serializers.StringRelatedField()
    consent = serializers.StringRelatedField()
    anaesthesia_safety = serializers.StringRelatedField()
    pulse_oxidate = serializers.StringRelatedField()
    patient_have_allergy = serializers.StringRelatedField()
    difficult_airways = serializers.StringRelatedField()
    risk_of = serializers.StringRelatedField()
    conform_all_team = serializers.StringRelatedField()
    patient = serializers.StringRelatedField()
    site = serializers.StringRelatedField()
    procedure_surgeon = serializers.StringRelatedField()
    unexpected_steps = serializers.StringRelatedField()
    operation_duration = serializers.StringRelatedField()
    anticipated = serializers.StringRelatedField()
    specific_patient_concerns = serializers.StringRelatedField()
    sterility = serializers.StringRelatedField()
    equipments_received = serializers.StringRelatedField()
    antibiotics_prophylaxis = serializers.StringRelatedField()
    essential_imaging = serializers.StringRelatedField()
    procedure_done = serializers.StringRelatedField()
    instrument_sponge = serializers.StringRelatedField()
    specimen_is_labeled = serializers.StringRelatedField()
    equipment_problems = serializers.StringRelatedField()
    surgeon_anaesthesia_professiona = serializers.StringRelatedField()

    class Meta:
        model = SurgicalSafetyChecklistLive
        exclude = ["branch"]

class SurgicalSafetyChecklistTempSerializerView(serializers.ModelSerializer):
    date_of_time_surgery = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    identity = serializers.StringRelatedField()
    site_marketing = serializers.StringRelatedField()
    procedure = serializers.StringRelatedField()
    consent = serializers.StringRelatedField()
    anaesthesia_safety = serializers.StringRelatedField()
    pulse_oxidate = serializers.StringRelatedField()
    patient_have_allergy = serializers.StringRelatedField()
    difficult_airways = serializers.StringRelatedField()
    risk_of = serializers.StringRelatedField()
    conform_all_team = serializers.StringRelatedField()
    patient = serializers.StringRelatedField()
    site = serializers.StringRelatedField()
    procedure_surgeon = serializers.StringRelatedField()
    unexpected_steps = serializers.StringRelatedField()
    operation_duration = serializers.StringRelatedField()
    anticipated = serializers.StringRelatedField()
    specific_patient_concerns = serializers.StringRelatedField()
    sterility = serializers.StringRelatedField()
    equipments_received = serializers.StringRelatedField()
    antibiotics_prophylaxis = serializers.StringRelatedField()
    essential_imaging = serializers.StringRelatedField()
    procedure_done = serializers.StringRelatedField()
    instrument_sponge = serializers.StringRelatedField()
    specimen_is_labeled = serializers.StringRelatedField()
    equipment_problems = serializers.StringRelatedField()
    surgeon_anaesthesia_professiona = serializers.StringRelatedField()

    class Meta:
        model = SurgicalSafetyChecklistTemp
        fields = "__all__"


class SurgicalSafetyChecklistTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    date_of_time_surgery = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    identity = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    site_marketing = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    procedure = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    consent = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    anaesthesia_safety = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    pulse_oxidate = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    patient_have_allergy = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    difficult_airways = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    risk_of = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    conform_all_team = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    patient = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    site = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    procedure_surgeon = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    unexpected_steps = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    operation_duration = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    anticipated = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    specific_patient_concerns = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    sterility = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    equipments_received = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    antibiotics_prophylaxis = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    essential_imaging = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    procedure_done = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    instrument_sponge = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    specimen_is_labeled = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    equipment_problems = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    surgeon_anaesthesia_professiona = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()

    class Meta:
        model = SurgicalSafetyChecklistTemp
        fields = "__all__"

class SurgicalSafetyChecklistLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    date_of_time_surgery = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    identity = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    site_marketing = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    procedure = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    consent = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    anaesthesia_safety = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    pulse_oxidate = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    patient_have_allergy = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    difficult_airways = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    risk_of = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    conform_all_team = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    patient = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    site = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    procedure_surgeon = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    unexpected_steps = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    operation_duration = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    anticipated = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    specific_patient_concerns = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    sterility = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    equipments_received = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    antibiotics_prophylaxis = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    essential_imaging = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    procedure_done = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    instrument_sponge = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    specimen_is_labeled = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    equipment_problems = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()
    surgeon_anaesthesia_professiona = SurgicalSafetyChecklistIdentityChoicesLiveSerializer()

    class Meta:
        model = SurgicalSafetyChecklistLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from ot.serializers import *
from master.serializers import *

class ClinicalNotesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClinicalNotesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["op_id"] = str(instance.op_id) if  instance.op_id else None
        rep["consultant"] = str(instance.consultant) if  instance.consultant else None

        return rep


class ClinicalNotesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClinicalNotesLive  # Replace with your model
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


class ClinicalNotesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClinicalNotesTemp
        fields = "__all__"
        
class ClinicalNotesLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()

    class Meta:
        model = ClinicalNotesLive
        exclude = ["branch"]

class ClinicalNotesTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()

    class Meta:
        model = ClinicalNotesTemp
        fields = "__all__"


class ClinicalNotesTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    consultant = DoctorTableLiveSerializer()

    class Meta:
        model = ClinicalNotesTemp
        fields = "__all__"

class ClinicalNotesLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    consultant = DoctorTableLiveSerializer()

    class Meta:
        model = ClinicalNotesLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from ot.serializers import *
from master.serializers import *

class ConsultantNotesLiveSerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ConsultantNotesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["op_id"] = str(instance.op_id) if  instance.op_id else None
        rep["consultant"] = str(instance.consultant) if  instance.consultant else None

        return rep


class ConsultantNotesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsultantNotesLive  # Replace with your model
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


class ConsultantNotesTempSerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ConsultantNotesTemp
        fields = "__all__"
        
class ConsultantNotesLiveSerializerView(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()

    class Meta:
        model = ConsultantNotesLive
        exclude = ["branch"]

class ConsultantNotesTempSerializerView(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()

    class Meta:
        model = ConsultantNotesTemp
        fields = "__all__"


class ConsultantNotesTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    consultant = DoctorTableLiveSerializer()

    class Meta:
        model = ConsultantNotesTemp
        fields = "__all__"

class ConsultantNotesLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    consultant = DoctorTableLiveSerializer()

    class Meta:
        model = ConsultantNotesLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from ot.serializers import *
from master.serializers import *


class NurseNotesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = NurseNotesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["op_id"] = str(instance.op_id) if  instance.op_id else None
        rep["consultant"] = str(instance.consultant) if  instance.consultant else None

        return rep


class NurseNotesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = NurseNotesLive  # Replace with your model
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


class NurseNotesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = NurseNotesTemp
        fields = "__all__"
        
class NurseNotesLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()

    class Meta:
        model = NurseNotesLive
        exclude = ["branch"]

class NurseNotesTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()

    class Meta:
        model = NurseNotesTemp
        fields = "__all__"


class NurseNotesTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    consultant = DoctorTableLiveSerializer()

    class Meta:
        model = NurseNotesTemp
        fields = "__all__"

class NurseNotesLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    consultant = DoctorTableLiveSerializer()

    class Meta:
        model = NurseNotesLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from ot.serializers import *


class PostAnaesthesiaMonitoringRecordsheetLiveSerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheetLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["op_id"] = str(instance.op_id) if  instance.op_id else None

        return rep


class PostAnaesthesiaMonitoringRecordsheetExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheetLive  # Replace with your model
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


class PostAnaesthesiaMonitoringRecordsheetTempSerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheetTemp
        fields = "__all__"
        
class PostAnaesthesiaMonitoringRecordsheetLiveSerializerView(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()

    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheetLive
        exclude = ["branch"]

class PostAnaesthesiaMonitoringRecordsheetTempSerializerView(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()

    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheetTemp
        fields = "__all__"


class PostAnaesthesiaMonitoringRecordsheetTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheetTemp
        fields = "__all__"

class PostAnaesthesiaMonitoringRecordsheetLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PostAnaesthesiaMonitoringRecordsheetLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from ot.serializers import *


class PreOperatingLiveSerializer(serializers.ModelSerializer):
    patient_npo_since_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreOperatingLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["op_id"] = str(instance.op_id) if  instance.op_id else None

        return rep


class PreOperatingExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreOperatingLive  # Replace with your model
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


class PreOperatingTempSerializer(serializers.ModelSerializer):
    patient_npo_since_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreOperatingTemp
        fields = "__all__"
        
class PreOperatingLiveSerializerView(serializers.ModelSerializer):
    patient_npo_since_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()

    class Meta:
        model = PreOperatingLive
        exclude = ["branch"]

class PreOperatingTempSerializerView(serializers.ModelSerializer):
    patient_npo_since_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    op_id = serializers.StringRelatedField()

    class Meta:
        model = PreOperatingTemp
        fields = "__all__"


class PreOperatingTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    patient_npo_since_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreOperatingTemp
        fields = "__all__"

class PreOperatingLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    op_id = AdmittedOTBookingLiveSerializer()
    patient_npo_since_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreOperatingLive
        fields = "__all__"



class OPNurseLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OPNurseLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class OPNurseExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OPNurseLive  # Replace with your model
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


class OPNurseTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OPNurseTemp
        fields = "__all__"
        
class OPNurseLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = OPNurseLive
        exclude = ["branch"]

class OPNurseTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = OPNurseTemp
        fields = "__all__"


class OPNurseTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = OPNurseTemp
        fields = "__all__"

class OPNurseLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = OPNurseLive
        fields = "__all__"

