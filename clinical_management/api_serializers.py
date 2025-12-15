from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer
from django.core.exceptions import ValidationError



def validate_unique_active_field(model, field_name, field_value, branch):
    """
    Validate if a field's value already exists in the given model
    and if the associated record is not deactivated.
    Additionally, ensures the record belongs to the correct branch.
    """
    if field_value:
        # Build the filter condition dynamically using the field_name and include the branch
        filter_kwargs = {
            field_name: field_value,
            'is_deactivate': False,
            'branch_id': branch  # Assuming `branch` is a foreign key field in the model
        }

        existing_record = model.objects.filter(**filter_kwargs).first()

        if existing_record:
            raise ValidationError(f"An active record with {field_name} '{field_value}' already exists in the specified branch.")


class NursingNotesSubSerializer(serializers.ModelSerializer):
    class Meta:
        model = NursingNotesSub
        fields = "__all__"

class AdviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Advice
        fields = "__all__"

class ChemotherapyTreatmentSheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChemotherapyTreatmentSheet
        fields = "__all__"

class ChemotherapyTreatmentSheetSubSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChemotherapyTreatmentSheetSub
        fields = "__all__"

class ConsentChemotherapySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsentChemotherapy
        fields = "__all__"

class ConsentKidneyDialysisSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsentKidneyDialysis
        fields = "__all__"

class DiagnosisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diagnosis
        fields = "__all__"

class DoctorNotesLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorNotesLive
        fields = "__all__"

class EmrInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmrInfo
        fields = "__all__"

class ExaminationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Examination
        fields = "__all__"

class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = "__all__"

class InvestigationProcedureSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationProcedure
        fields = "__all__"

class MedicalCertificatesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalCertificates
        fields = "__all__"

class NursingNotesSerializer(serializers.ModelSerializer):
    class Meta:
        model = NursingNotes
        fields = "__all__"

class PatientAllergySerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientAllergy
        fields = "__all__"

class PatientImmunizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientImmunization
        fields = "__all__"

class PreMedicineMainSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreMedicineMain
        fields = "__all__"

class PresentingComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = PresentingComplaint
        fields = "__all__"

class TriageInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = TriageInfo
        fields = "__all__"

class DentalTreatmentDetailsMainSerializer(serializers.ModelSerializer):
    class Meta:
        model = DentalTreatmentDetailsMain
        fields = "__all__"

class InformedConsentSerializer(serializers.ModelSerializer):
    class Meta:
        model = InformedConsent
        fields = "__all__"

class PreProceduralChecklistSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreProceduralChecklist
        fields = "__all__"

class ReferralFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReferralForm
        fields = "__all__"

class ReferralNotesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReferralNotes
        fields = "__all__"

class CaseSummerySerializer(serializers.ModelSerializer):
    class Meta:
        model = CaseSummery
        fields = "__all__"

class DentalTreatmentDetailsSubSerializer(serializers.ModelSerializer):
    class Meta:
        model = DentalTreatmentDetailsSub
        fields = "__all__"

class InvestigationProcedureTempSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationProcedureTemp
        fields = "__all__"

class EmrInfoRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmrInfoRecord
        fields = "__all__"

class InvestigationProcedureSubSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvestigationProcedureSub
        fields = "__all__"

class PreMedicineSubSerializer(serializers.ModelSerializer):
    main_id=PreMedicineMainSerializer()
    
    class Meta:
        model = PreMedicineSubLive
        fields = "__all__"
        
class PreMedicineSubPOSTSerializer(serializers.ModelSerializer):
    # main_id=PreMedicineMainSerializer()
    
    class Meta:
        model = PreMedicineSubLive
        fields = "__all__"

class VitalSignSerializer(serializers.ModelSerializer):
    class Meta:
        model = VitalSign
        fields = "__all__"
