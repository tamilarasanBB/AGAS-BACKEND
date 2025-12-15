from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from registration.serializers import *

class NursingNotesSubLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingNotesSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        return rep


class NursingNotesSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = NursingNotesSubLive  # Replace with your model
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


class NursingNotesSubTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingNotesSubTemp
        fields = "__all__"
        
class NursingNotesSubLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = NursingNotesSubLive
        exclude = ["branch"]

class NursingNotesSubTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()

    class Meta:
        model = NursingNotesSubTemp
        fields = "__all__"


class NursingNotesSubTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = NursingNotesSubTemp
        fields = "__all__"

class NursingNotesSubLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = NursingNotesSubLive
        fields = "__all__"


from registration.serializers import *

class AdviceLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdviceLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class AdviceExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdviceLive  # Replace with your model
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


class AdviceTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdviceTemp
        fields = "__all__"
        
class AdviceLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = AdviceLive
        exclude = ["branch"]

class AdviceTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = AdviceTemp
        fields = "__all__"


class AdviceTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = AdviceTemp
        fields = "__all__"

class AdviceLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = AdviceLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class CaseSummeryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CaseSummeryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None

        rep["consultant"] = str(instance.consultant) if  instance.consultant else None
        rep["consultant_code"] = str(instance.consultant.code) if  instance.consultant else None
  
        rep["department"] = str(instance.department) if  instance.department else None

        return rep


class CaseSummeryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CaseSummeryLive  # Replace with your model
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


class CaseSummeryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CaseSummeryTemp
        fields = "__all__"
        
class CaseSummeryLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()
    department = serializers.StringRelatedField()

    class Meta:
        model = CaseSummeryLive
        exclude = ["branch"]

class CaseSummeryTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    consultant = serializers.StringRelatedField()
    department = serializers.StringRelatedField()

    class Meta:
        model = CaseSummeryTemp
        fields = "__all__"


class CaseSummeryTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    consultant = DoctorTableLiveSerializer()
    department = ClinicalDepartmentLiveSerializer()

    class Meta:
        model = CaseSummeryTemp
        fields = "__all__"

class CaseSummeryLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    consultant = DoctorTableLiveSerializer()
    department = ClinicalDepartmentLiveSerializer()

    class Meta:
        model = CaseSummeryLive
        fields = "__all__"


from registration.serializers import *

class ChemotherapyTreatmentSheetLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChemotherapyTreatmentSheetLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class ChemotherapyTreatmentSheetExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChemotherapyTreatmentSheetLive  # Replace with your model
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


class ChemotherapyTreatmentSheetTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChemotherapyTreatmentSheetTemp
        fields = "__all__"
        
class ChemotherapyTreatmentSheetLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ChemotherapyTreatmentSheetLive
        exclude = ["branch"]

class ChemotherapyTreatmentSheetTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ChemotherapyTreatmentSheetTemp
        fields = "__all__"


class ChemotherapyTreatmentSheetTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ChemotherapyTreatmentSheetTemp
        fields = "__all__"

class ChemotherapyTreatmentSheetLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ChemotherapyTreatmentSheetLive
        fields = "__all__"


from registration.serializers import *

class ChemotherapyTreatmentSheetSubLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChemotherapyTreatmentSheetSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class ChemotherapyTreatmentSheetSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChemotherapyTreatmentSheetSubLive  # Replace with your model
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


class ChemotherapyTreatmentSheetSubTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ChemotherapyTreatmentSheetSubTemp
        fields = "__all__"
        
class ChemotherapyTreatmentSheetSubLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ChemotherapyTreatmentSheetSubLive
        exclude = ["branch"]

class ChemotherapyTreatmentSheetSubTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ChemotherapyTreatmentSheetSubTemp
        fields = "__all__"


class ChemotherapyTreatmentSheetSubTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ChemotherapyTreatmentSheetSubTemp
        fields = "__all__"

class ChemotherapyTreatmentSheetSubLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ChemotherapyTreatmentSheetSubLive
        fields = "__all__"


from registration.serializers import *

class ConsentChemotherapyLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsentChemotherapyLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class ConsentChemotherapyExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsentChemotherapyLive  # Replace with your model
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


class ConsentChemotherapyTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsentChemotherapyTemp
        fields = "__all__"
        
class ConsentChemotherapyLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ConsentChemotherapyLive
        exclude = ["branch"]

class ConsentChemotherapyTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ConsentChemotherapyTemp
        fields = "__all__"


class ConsentChemotherapyTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ConsentChemotherapyTemp
        fields = "__all__"

class ConsentChemotherapyLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ConsentChemotherapyLive
        fields = "__all__"


from registration.serializers import *

class ConsentKidneyDialysisLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsentKidneyDialysisLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class ConsentKidneyDialysisExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsentKidneyDialysisLive  # Replace with your model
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


class ConsentKidneyDialysisTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ConsentKidneyDialysisTemp
        fields = "__all__"
        
class ConsentKidneyDialysisLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ConsentKidneyDialysisLive
        exclude = ["branch"]

class ConsentKidneyDialysisTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ConsentKidneyDialysisTemp
        fields = "__all__"


class ConsentKidneyDialysisTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ConsentKidneyDialysisTemp
        fields = "__all__"

class ConsentKidneyDialysisLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ConsentKidneyDialysisLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class DentalTreatmentDetailsMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DentalTreatmentDetailsMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["patient_uhid"] = str(instance.patient_uhid) if  instance.patient_uhid else None
        rep["patient_uhid_code"] = str(instance.patient_uhid.code) if  instance.patient_uhid else None

        
        rep["patient_visit_id"] = str(instance.patient_visit_id) if  instance.patient_visit_id else None
        rep["patient_visit_id_code"] = str(instance.patient_visit_id.code) if  instance.patient_visit_id else None

        rep["dentist"] = str(instance.dentist) if  instance.dentist else None
        rep["dentist_code"] = str(instance.dentist.code) if  instance.dentist else None

        return rep


class DentalTreatmentDetailsMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DentalTreatmentDetailsMainLive  # Replace with your model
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


class DentalTreatmentDetailsMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DentalTreatmentDetailsMainTemp
        fields = "__all__"
        
class DentalTreatmentDetailsMainLiveSerializerView(serializers.ModelSerializer):

    patient_uhid = serializers.StringRelatedField()
    patient_visit_id = serializers.StringRelatedField()
    dentist = serializers.StringRelatedField()

    class Meta:
        model = DentalTreatmentDetailsMainLive
        exclude = ["branch"]

class DentalTreatmentDetailsMainTempSerializerView(serializers.ModelSerializer):

    patient_uhid = serializers.StringRelatedField()
    patient_visit_id = serializers.StringRelatedField()
    dentist = serializers.StringRelatedField()

    class Meta:
        model = DentalTreatmentDetailsMainTemp
        fields = "__all__"


class DentalTreatmentDetailsMainTempPASerializer(serializers.ModelSerializer):
    patient_uhid = PatientsRegistrationsAllInOneLiveSerializer()
    patient_visit_id = PatientVisitMainsLiveSerializer()
    dentist = DoctorTableLiveSerializer()

    class Meta:
        model = DentalTreatmentDetailsMainTemp
        fields = "__all__"

class DentalTreatmentDetailsMainLiveViewSerializer(serializers.ModelSerializer):
    patient_uhid = PatientsRegistrationsAllInOneLiveSerializer()
    patient_visit_id = PatientVisitMainsLiveSerializer()
    dentist = DoctorTableLiveSerializer()

    class Meta:
        model = DentalTreatmentDetailsMainLive
        fields = "__all__"


from registration.serializers import *

class DiagnosisLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None



        return rep


class DiagnosisExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DiagnosisLive  # Replace with your model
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


class DiagnosisTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisTemp
        fields = "__all__"
        
class DiagnosisLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = DiagnosisLive
        exclude = ["branch"]

class DiagnosisTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = DiagnosisTemp
        fields = "__all__"


class DiagnosisTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = DiagnosisTemp
        fields = "__all__"

class DiagnosisLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = DiagnosisLive
        fields = "__all__"


from registration.serializers import *

class DoctorNotesLiveSerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorNotesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class DoctorNotesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorNotesLive  # Replace with your model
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


class DoctorNotesTempSerializer(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorNotesTemp
        fields = "__all__"
        
class DoctorNotesLiveSerializerView(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = DoctorNotesLive
        exclude = ["branch"]

class DoctorNotesTempSerializerView(serializers.ModelSerializer):
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = DoctorNotesTemp
        fields = "__all__"


class DoctorNotesTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorNotesTemp
        fields = "__all__"

class DoctorNotesLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DoctorNotesLive
        fields = "__all__"


from registration.serializers import *

class EmrInfoLiveSerializer(serializers.ModelSerializer):
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = EmrInfoLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None
     

        return rep


class EmrInfoExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmrInfoLive  # Replace with your model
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


class EmrInfoTempSerializer(serializers.ModelSerializer):
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = EmrInfoTemp
        fields = "__all__"
        
class EmrInfoLiveSerializerView(serializers.ModelSerializer):
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = EmrInfoLive
        exclude = ["branch"]

class EmrInfoTempSerializerView(serializers.ModelSerializer):
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = EmrInfoTemp
        fields = "__all__"


class EmrInfoTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = EmrInfoTemp
        fields = "__all__"

class EmrInfoLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = EmrInfoLive
        fields = "__all__"


from registration.serializers import *

class ExaminationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ExaminationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class ExaminationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExaminationLive  # Replace with your model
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


class ExaminationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ExaminationTemp
        fields = "__all__"
        
class ExaminationLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ExaminationLive
        exclude = ["branch"]

class ExaminationTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = ExaminationTemp
        fields = "__all__"


class ExaminationTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ExaminationTemp
        fields = "__all__"

class ExaminationLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = ExaminationLive
        fields = "__all__"


from registration.serializers import *

class HistoryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = HistoryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None

        return rep


class HistoryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistoryLive  # Replace with your model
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


class HistoryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = HistoryTemp
        fields = "__all__"
        
class HistoryLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = HistoryLive
        exclude = ["branch"]

class HistoryTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = HistoryTemp
        fields = "__all__"


class HistoryTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = HistoryTemp
        fields = "__all__"

class HistoryLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = HistoryLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class InformedConsentLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InformedConsentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None

        rep["doctor_name"] = str(instance.doctor_name) if  instance.doctor_name else None

        return rep


class InformedConsentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InformedConsentLive  # Replace with your model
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


class InformedConsentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InformedConsentTemp
        fields = "__all__"
        
class InformedConsentLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = InformedConsentLive
        exclude = ["branch"]

class InformedConsentTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    doctor_name = serializers.StringRelatedField()

    class Meta:
        model = InformedConsentTemp
        fields = "__all__"


class InformedConsentTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = InformedConsentTemp
        fields = "__all__"

class InformedConsentLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()

    class Meta:
        model = InformedConsentLive
        fields = "__all__"


from registration.serializers import *

class InvestigationProcedureLiveSerializer(serializers.ModelSerializer):
    # investigation_created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None

        return rep


class InvestigationProcedureExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationProcedureLive  # Replace with your model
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


class InvestigationProcedureTempSerializer(serializers.ModelSerializer):
    # investigation_created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureTemp
        fields = "__all__"
        
class InvestigationProcedureLiveSerializerView(serializers.ModelSerializer):
    investigation_created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = InvestigationProcedureLive
        exclude = ["branch"]

class InvestigationProcedureTempSerializerView(serializers.ModelSerializer):
    investigation_created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = InvestigationProcedureTemp
        fields = "__all__"


class InvestigationProcedureTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    investigation_created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureTemp
        fields = "__all__"

class InvestigationProcedureLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    investigation_created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class InvestigationProcedureTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationProcedureTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["investigation_and_procedure"] = str(instance.investigation_and_procedure) if  instance.investigation_and_procedure else None

        return rep


class InvestigationProcedureTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationProcedureTempLive  # Replace with your model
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


class InvestigationProcedureTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InvestigationProcedureTempTemp
        fields = "__all__"
        
class InvestigationProcedureTempLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    investigation_and_procedure = serializers.StringRelatedField()

    class Meta:
        model = InvestigationProcedureTempLive
        exclude = ["branch"]

class InvestigationProcedureTempTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    investigation_and_procedure = serializers.StringRelatedField()

    class Meta:
        model = InvestigationProcedureTempTemp
        fields = "__all__"


class InvestigationProcedureTempTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    investigation_and_procedure = ServiceMasterLiveSerializer()

    class Meta:
        model = InvestigationProcedureTempTemp
        fields = "__all__"

class InvestigationProcedureTempLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    investigation_and_procedure = ServiceMasterLiveSerializer()

    class Meta:
        model = InvestigationProcedureTempLive
        fields = "__all__"


from registration.serializers import *

class MedicalCertificatesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = MedicalCertificatesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None

        return rep


class MedicalCertificatesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalCertificatesLive  # Replace with your model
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


class MedicalCertificatesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = MedicalCertificatesTemp
        fields = "__all__"
        
class MedicalCertificatesLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = MedicalCertificatesLive
        exclude = ["branch"]

class MedicalCertificatesTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = MedicalCertificatesTemp
        fields = "__all__"


class MedicalCertificatesTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = MedicalCertificatesTemp
        fields = "__all__"

class MedicalCertificatesLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = MedicalCertificatesLive
        fields = "__all__"


from registration.serializers import *

class NursingNotesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingNotesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None

        return rep


class NursingNotesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = NursingNotesLive  # Replace with your model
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


class NursingNotesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingNotesTemp
        fields = "__all__"
        
class NursingNotesLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = NursingNotesLive
        exclude = ["branch"]

class NursingNotesTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = NursingNotesTemp
        fields = "__all__"


class NursingNotesTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = NursingNotesTemp
        fields = "__all__"

class NursingNotesLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = NursingNotesLive
        fields = "__all__"


from registration.serializers import *

class PatientAllergyLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientAllergyLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None
        

        return rep


class PatientAllergyExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientAllergyLive  # Replace with your model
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


class PatientAllergyTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientAllergyTemp
        fields = "__all__"
        
class PatientAllergyLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PatientAllergyLive
        exclude = ["branch"]

class PatientAllergyTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PatientAllergyTemp
        fields = "__all__"


class PatientAllergyTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PatientAllergyTemp
        fields = "__all__"

class PatientAllergyLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PatientAllergyLive
        fields = "__all__"


from registration.serializers import *

class PatientImmunizationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientImmunizationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None

        return rep


class PatientImmunizationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientImmunizationLive  # Replace with your model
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


class PatientImmunizationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientImmunizationTemp
        fields = "__all__"
        
class PatientImmunizationLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PatientImmunizationLive
        exclude = ["branch"]

class PatientImmunizationTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PatientImmunizationTemp
        fields = "__all__"


class PatientImmunizationTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PatientImmunizationTemp
        fields = "__all__"

class PatientImmunizationLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PatientImmunizationLive
        fields = "__all__"


from registration.serializers import *

class PreMedicineMainLiveSerializer(serializers.ModelSerializer):
    # created_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreMedicineMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None

        return rep


class PreMedicineMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreMedicineMainLive  # Replace with your model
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


class PreMedicineMainTempSerializer(serializers.ModelSerializer):
    # created_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreMedicineMainTemp
        fields = "__all__"
        
class PreMedicineMainLiveSerializerView(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PreMedicineMainLive
        exclude = ["branch"]

class PreMedicineMainTempSerializerView(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PreMedicineMainTemp
        fields = "__all__"


class PreMedicineMainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    created_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreMedicineMainTemp
        fields = "__all__"

class PreMedicineMainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    created_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = PreMedicineMainLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class PreProceduralChecklistLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreProceduralChecklistLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["referring_doctor"] = str(instance.referring_doctor) if  instance.referring_doctor else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None
        rep["referring_doctor_code"] = str(instance.referring_doctor.code) if  instance.visit_id else None



        return rep


class PreProceduralChecklistExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreProceduralChecklistLive  # Replace with your model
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


class PreProceduralChecklistTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreProceduralChecklistTemp
        fields = "__all__"
        
class PreProceduralChecklistLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    referring_doctor = serializers.StringRelatedField()

    class Meta:
        model = PreProceduralChecklistLive
        exclude = ["branch"]

class PreProceduralChecklistTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    referring_doctor = serializers.StringRelatedField()

    class Meta:
        model = PreProceduralChecklistTemp
        fields = "__all__"


class PreProceduralChecklistTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    referring_doctor = DoctorTableLiveSerializer()

    class Meta:
        model = PreProceduralChecklistTemp
        fields = "__all__"

class PreProceduralChecklistLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    referring_doctor = DoctorTableLiveSerializer()

    class Meta:
        model = PreProceduralChecklistLive
        fields = "__all__"


from registration.serializers import *

class PresentingComplaintLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PresentingComplaintLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None

        return rep


class PresentingComplaintExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PresentingComplaintLive  # Replace with your model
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


class PresentingComplaintTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PresentingComplaintTemp
        fields = "__all__"
        
class PresentingComplaintLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PresentingComplaintLive
        exclude = ["branch"]

class PresentingComplaintTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = PresentingComplaintTemp
        fields = "__all__"


class PresentingComplaintTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PresentingComplaintTemp
        fields = "__all__"

class PresentingComplaintLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()

    class Meta:
        model = PresentingComplaintLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class ReferralFormLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferralFormLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["referring_doctor"] = str(instance.referring_doctor) if  instance.referring_doctor else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None
        rep["referring_doctor_code"] = str(instance.referring_doctor.code) if  instance.visit_id else None


        return rep


class ReferralFormExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReferralFormLive  # Replace with your model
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


class ReferralFormTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferralFormTemp
        fields = "__all__"
        
class ReferralFormLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    referring_doctor = serializers.StringRelatedField()

    class Meta:
        model = ReferralFormLive
        exclude = ["branch"]

class ReferralFormTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    referring_doctor = serializers.StringRelatedField()

    class Meta:
        model = ReferralFormTemp
        fields = "__all__"


class ReferralFormTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    referring_doctor = DoctorTableLiveSerializer()

    class Meta:
        model = ReferralFormTemp
        fields = "__all__"

class ReferralFormLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    referring_doctor = DoctorTableLiveSerializer()

    class Meta:
        model = ReferralFormLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *

class ReferralNotesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferralNotesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["doctor"] = str(instance.doctor) if  instance.doctor else None

        return rep


class ReferralNotesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReferralNotesLive  # Replace with your model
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


class ReferralNotesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferralNotesTemp
        fields = "__all__"
        
class ReferralNotesLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()

    class Meta:
        model = ReferralNotesLive
        exclude = ["branch"]

class ReferralNotesTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()

    class Meta:
        model = ReferralNotesTemp
        fields = "__all__"


class ReferralNotesTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    doctor = DoctorTableLiveSerializer()

    class Meta:
        model = ReferralNotesTemp
        fields = "__all__"

class ReferralNotesLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    doctor = DoctorTableLiveSerializer()

    class Meta:
        model = ReferralNotesLive
        fields = "__all__"


from registration.serializers import *

class TriageInfoLiveSerializer(serializers.ModelSerializer):
    # visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = TriageInfoLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None


        return rep


class TriageInfoExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TriageInfoLive  # Replace with your model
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


class TriageInfoTempSerializer(serializers.ModelSerializer):
    # visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = TriageInfoTemp
        fields = "__all__"
        
class TriageInfoLiveSerializerView(serializers.ModelSerializer):
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = TriageInfoLive
        exclude = ["branch"]

class TriageInfoTempSerializerView(serializers.ModelSerializer):
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()

    class Meta:
        model = TriageInfoTemp
        fields = "__all__"


class TriageInfoTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = TriageInfoTemp
        fields = "__all__"

class TriageInfoLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    visit_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = TriageInfoLive
        fields = "__all__"


from clinical_management.serializers import *
from master.serializers import *

class DentalTreatmentDetailsSubLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DentalTreatmentDetailsSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["dental_treatment"] = str(instance.dental_treatment) if  instance.dental_treatment else None
        rep["treatment_service"] = str(instance.treatment_service) if  instance.treatment_service else None

        return rep


class DentalTreatmentDetailsSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DentalTreatmentDetailsSubLive  # Replace with your model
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


class DentalTreatmentDetailsSubTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DentalTreatmentDetailsSubTemp
        fields = "__all__"
        
class DentalTreatmentDetailsSubLiveSerializerView(serializers.ModelSerializer):

    dental_treatment = serializers.StringRelatedField()
    treatment_service = serializers.StringRelatedField()

    class Meta:
        model = DentalTreatmentDetailsSubLive
        exclude = ["branch"]

class DentalTreatmentDetailsSubTempSerializerView(serializers.ModelSerializer):

    dental_treatment = serializers.StringRelatedField()
    treatment_service = serializers.StringRelatedField()

    class Meta:
        model = DentalTreatmentDetailsSubTemp
        fields = "__all__"


class DentalTreatmentDetailsSubTempPASerializer(serializers.ModelSerializer):
    dental_treatment = DentalTreatmentDetailsMainLiveSerializer()
    treatment_service = ServiceMasterLiveSerializer()

    class Meta:
        model = DentalTreatmentDetailsSubTemp
        fields = "__all__"

class DentalTreatmentDetailsSubLiveViewSerializer(serializers.ModelSerializer):
    dental_treatment = DentalTreatmentDetailsMainLiveSerializer()
    treatment_service = ServiceMasterLiveSerializer()

    class Meta:
        model = DentalTreatmentDetailsSubLive
        fields = "__all__"


from clinical_management.serializers import *

class EmrInfoRecordLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmrInfoRecordLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["emrinfo"] = str(instance.emrinfo) if  instance.emrinfo else None

        return rep


class EmrInfoRecordExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmrInfoRecordLive  # Replace with your model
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


class EmrInfoRecordTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmrInfoRecordTemp
        fields = "__all__"
        
class EmrInfoRecordLiveSerializerView(serializers.ModelSerializer):

    emrinfo = serializers.StringRelatedField()

    class Meta:
        model = EmrInfoRecordLive
        exclude = ["branch"]

class EmrInfoRecordTempSerializerView(serializers.ModelSerializer):

    emrinfo = serializers.StringRelatedField()

    class Meta:
        model = EmrInfoRecordTemp
        fields = "__all__"


class EmrInfoRecordTempPASerializer(serializers.ModelSerializer):
    emrinfo = EmrInfoLiveSerializer()

    class Meta:
        model = EmrInfoRecordTemp
        fields = "__all__"

class EmrInfoRecordLiveViewSerializer(serializers.ModelSerializer):
    emrinfo = EmrInfoLiveSerializer()

    class Meta:
        model = EmrInfoRecordLive
        fields = "__all__"


from clinical_management.serializers import *
from master.serializers import *

class InvestigationProcedureSubLiveSerializer(serializers.ModelSerializer):
    investigation_created = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["main_id"] = str(instance.main_id) if  instance.main_id else None
        rep["investigation_and_procedure"] = str(instance.investigation_and_procedure) if  instance.investigation_and_procedure else None

        return rep


class InvestigationProcedureSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationProcedureSubLive  # Replace with your model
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


class InvestigationProcedureSubTempSerializer(serializers.ModelSerializer):
    investigation_created = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureSubTemp
        fields = "__all__"
        
class InvestigationProcedureSubLiveSerializerView(serializers.ModelSerializer):
    investigation_created = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    main_id = serializers.StringRelatedField()
    investigation_and_procedure = serializers.StringRelatedField()

    class Meta:
        model = InvestigationProcedureSubLive
        exclude = ["branch"]

class InvestigationProcedureSubTempSerializerView(serializers.ModelSerializer):
    investigation_created = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    main_id = serializers.StringRelatedField()
    investigation_and_procedure = serializers.StringRelatedField()

    class Meta:
        model = InvestigationProcedureSubTemp
        fields = "__all__"


class InvestigationProcedureSubTempPASerializer(serializers.ModelSerializer):
    main_id = InvestigationProcedureLiveSerializer()
    investigation_and_procedure = ServiceMasterLiveSerializer()
    investigation_created = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureSubTemp
        fields = "__all__"

class InvestigationProcedureSubLiveViewSerializer(serializers.ModelSerializer):
    main_id = InvestigationProcedureLiveSerializer()
    investigation_and_procedure = ServiceMasterLiveSerializer()
    investigation_created = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InvestigationProcedureSubLive
        fields = "__all__"


from registration.serializers import *

class VitalSignLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = VitalSignLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if  instance.visit_id else None
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None
        rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None
        rep["visit_id_code"] = str(instance.visit_id.code) if  instance.visit_id else None
        rep["bill_no_code"] = str(instance.bill_no.code) if  instance.uhid else None

        return rep


class VitalSignExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = VitalSignLive  # Replace with your model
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


class VitalSignTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = VitalSignTemp
        fields = "__all__"
        
class VitalSignLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()

    class Meta:
        model = VitalSignLive
        exclude = ["branch"]

class VitalSignTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()

    class Meta:
        model = VitalSignTemp
        fields = "__all__"


class VitalSignTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()

    class Meta:
        model = VitalSignTemp
        fields = "__all__"

class VitalSignLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()

    class Meta:
        model = VitalSignLive
        fields = "__all__"


from clinical_management.serializers import *
from master.serializers import *

class PreMedicineSubLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreMedicineSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["main_id"] = str(instance.main_id) if  instance.main_id else None
        rep["frequency"] = str(instance.frequency) if  instance.frequency else None

        return rep


class PreMedicineSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreMedicineSubLive  # Replace with your model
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


class PreMedicineSubTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreMedicineSubTemp
        fields = "__all__"
        
class PreMedicineSubLiveSerializerView(serializers.ModelSerializer):

    main_id = serializers.StringRelatedField()
    frequency = serializers.StringRelatedField()

    class Meta:
        model = PreMedicineSubLive
        exclude = ["branch"]

class PreMedicineSubTempSerializerView(serializers.ModelSerializer):

    main_id = serializers.StringRelatedField()
    frequency = serializers.StringRelatedField()

    class Meta:
        model = PreMedicineSubTemp
        fields = "__all__"


class PreMedicineSubTempPASerializer(serializers.ModelSerializer):
    main_id = PreMedicineMainLiveSerializer()
    frequency = FrequencyMasterLiveSerializer()

    class Meta:
        model = PreMedicineSubTemp
        fields = "__all__"

class PreMedicineSubLiveViewSerializer(serializers.ModelSerializer):
    main_id = PreMedicineMainLiveSerializer()
    frequency = FrequencyMasterLiveSerializer()

    class Meta:
        model = PreMedicineSubLive
        fields = "__all__"

