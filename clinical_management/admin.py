from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(NursingNotesSubLive)
class NursingNotesSubLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'date_time', 'nursing_notes', 'name_sign']

@admin.register(NursingNotesSubTemp)
class NursingNotesSubTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'date_time', 'nursing_notes', 'name_sign']
        

@admin.register(AdviceLive)
class AdviceLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'advice', 'follow_up_date', 'advice_status']

@admin.register(AdviceTemp)
class AdviceTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'advice', 'follow_up_date', 'advice_status']
        

@admin.register(CaseSummeryLive)
class CaseSummeryLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'hospital_number', 'dead_on_arrival', 'date_of_death', 'consultant', 'department', 'medical_history', 'physical_findings', 'investigation', 'management', 'treatment_after_discharge', 'recommendation', 'follow_up', 'day', 'date', 'time', 'name_sign', 'doctor_notes']

@admin.register(CaseSummeryTemp)
class CaseSummeryTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'hospital_number', 'dead_on_arrival', 'date_of_death', 'consultant', 'department', 'medical_history', 'physical_findings', 'investigation', 'management', 'treatment_after_discharge', 'recommendation', 'follow_up', 'day', 'date', 'time', 'name_sign', 'doctor_notes']
        

@admin.register(ChemotherapyTreatmentSheetLive)
class ChemotherapyTreatmentSheetLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'stage', 'weight', 'height', 'bsa', 'histology', 'drugs', 'dose_m2', ]

@admin.register(ChemotherapyTreatmentSheetTemp)
class ChemotherapyTreatmentSheetTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'stage', 'weight', 'height', 'bsa', 'histology', 'drugs', 'dose_m2',]
        

@admin.register(ChemotherapyTreatmentSheetSubLive)
class ChemotherapyTreatmentSheetSubLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'date', 'blood_pressure', 'patient_temperature', 'white_blood_cells', 'hemoglobin', 'platelet_count', 'urea_electrolytes_creatinine', 'remark1', 'remark2', 'remark3', 'remark4']

@admin.register(ChemotherapyTreatmentSheetSubTemp)
class ChemotherapyTreatmentSheetSubTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'date', 'blood_pressure', 'patient_temperature', 'white_blood_cells', 'hemoglobin', 'platelet_count', 'urea_electrolytes_creatinine', 'remark1', 'remark2', 'remark3', 'remark4']
        

@admin.register(ConsentChemotherapyLive)
class ConsentChemotherapyLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'date', 'time', 'patient_email', 'diagnosis', 'chemotherapy_protocol', 'informed_by_doctor', 'have', 'language', 'patient_signature', 'patient_relative_signature', 'witness']

@admin.register(ConsentChemotherapyTemp)
class ConsentChemotherapyTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'date', 'time', 'patient_email', 'diagnosis', 'chemotherapy_protocol', 'informed_by_doctor', 'have', 'language', 'patient_signature', 'patient_relative_signature', 'witness']
        

@admin.register(ConsentKidneyDialysisLive)
class ConsentKidneyDialysisLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'admission_number', 'name1', 'blood_sample', 'po_box_number', 'name2', 'signature', 'id_number', 'witnessed_admitted_nurse', 'date', 'time']

@admin.register(ConsentKidneyDialysisTemp)
class ConsentKidneyDialysisTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'admission_number', 'name1', 'blood_sample', 'po_box_number', 'name2', 'signature', 'id_number', 'witnessed_admitted_nurse', 'date', 'time']
        

@admin.register(DentalTreatmentDetailsMainLive)
class DentalTreatmentDetailsMainLiveAdmin(admin.ModelAdmin):
    list_display = ['dental_treatment_id', 'patient_uhid', 'patient_visit_id', 'treatment_notes', 'treatment_date', 'treatment_status', 'dentist']

@admin.register(DentalTreatmentDetailsMainTemp)
class DentalTreatmentDetailsMainTempAdmin(admin.ModelAdmin):
    list_display=['dental_treatment_id', 'patient_uhid', 'patient_visit_id', 'treatment_notes', 'treatment_date', 'treatment_status', 'dentist']
        

@admin.register(DiagnosisLive)
class DiagnosisLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'attendance', 'diagnosis_type', 'category', 'diagnosis', 'd_grg_code', 'state_of_diagnosis', 'adverse_effect', 'visit_date']

@admin.register(DiagnosisTemp)
class DiagnosisTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'attendance', 'diagnosis_type', 'category', 'diagnosis', 'd_grg_code', 'state_of_diagnosis', 'adverse_effect', 'visit_date']
        

@admin.register(DoctorNotesLive)
class DoctorNotesLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'date', 'diagnosis', 'duration_on_dialysis', 'current_medications', 'general_status', 'access_site', 'blood_pressure', 'qb_rate', 'ultrafiltration', 'investication', 'plan']

@admin.register(DoctorNotesTemp)
class DoctorNotesTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'date', 'diagnosis', 'duration_on_dialysis', 'current_medications', 'general_status', 'access_site', 'blood_pressure', 'qb_rate', 'ultrafiltration', 'investication', 'plan']
        

@admin.register(EmrInfoLive)
class EmrInfoLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'visit_date', 'record_type']

@admin.register(EmrInfoTemp)
class EmrInfoTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'visit_date', 'record_type']
        

@admin.register(ExaminationLive)
class ExaminationLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'general_examination', 'cardiovascular', 'respiration', 'gastrointestinal_system', 'genitourinary_system', 'musculoskeletal', 'integumentary', 'central_nervous_system', 'ent']

@admin.register(ExaminationTemp)
class ExaminationTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'general_examination', 'cardiovascular', 'respiration', 'gastrointestinal_system', 'genitourinary_system', 'musculoskeletal', 'integumentary', 'central_nervous_system', 'ent']
        

@admin.register(HistoryLive)
class HistoryLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'past_medical_surgical', 'family_history', 'paediatric_history', 'gynaec_obstetric_history', 'socioeconomic_history']

@admin.register(HistoryTemp)
class HistoryTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'past_medical_surgical', 'family_history', 'paediatric_history', 'gynaec_obstetric_history', 'socioeconomic_history']
        

@admin.register(InformedConsentLive)
class InformedConsentLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'date', 'time', 'mental_state', 'doctor_performing', 'description', 'explain_parent_patient', 'intend_benefits', 'serious_risk', 'extra_procedure', 'alternative_treatment', 'date2', 'time2', 'mental_state2', 'administering_sedation', 'mode_of_anesthesia', 'doctor_name', 'dr_explain_procedure', 'benefits_mode_anesthesia', 'alternative', 'patient_qst', 'patient_explain', 'doctor_signature', 'date3', 'time3', 'patient_accept_procedure', 'patient_signature', 'date4', 'time4', 'patient_understand_procedure', 'signature_self', 'date5', 'time5', 'signature_guardian', 'date6', 'time6']

@admin.register(InformedConsentTemp)
class InformedConsentTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'date', 'time', 'mental_state', 'doctor_performing', 'description', 'explain_parent_patient', 'intend_benefits', 'serious_risk', 'extra_procedure', 'alternative_treatment', 'date2', 'time2', 'mental_state2', 'administering_sedation', 'mode_of_anesthesia', 'doctor_name', 'dr_explain_procedure', 'benefits_mode_anesthesia', 'alternative', 'patient_qst', 'patient_explain', 'doctor_signature', 'date3', 'time3', 'patient_accept_procedure', 'patient_signature', 'date4', 'time4', 'patient_understand_procedure', 'signature_self', 'date5', 'time5', 'signature_guardian', 'date6', 'time6']
        

@admin.register(InvestigationProcedureLive)
class InvestigationProcedureLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'result_status', 'ot_required', 'investigation_created_at']

# @admin.register(InvestigationProcedureTemp)
# class InvestigationProcedureTempAdmin(admin.ModelAdmin):
#     list_display=['uhid', 'visit_id', 'bill_id', 'result_status', 'ot_required', 'investigation_created_at']
        

@admin.register(InvestigationProcedureTempLive)
class InvestigationProcedureTempLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'investigation_and_procedure']

@admin.register(InvestigationProcedureTempTemp)
class InvestigationProcedureTempTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'investigation_and_procedure']
        

@admin.register(MedicalCertificatesLive)
class MedicalCertificatesLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'mc_templates', 'authorize_dr']

@admin.register(MedicalCertificatesTemp)
class MedicalCertificatesTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'mc_templates', 'authorize_dr']
        

@admin.register(NursingNotesLive)
class NursingNotesLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'diagnosis', 'hospital_number', 'chemotherapy_protocol']

@admin.register(NursingNotesTemp)
class NursingNotesTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'diagnosis', 'hospital_number', 'chemotherapy_protocol']
        

@admin.register(PatientAllergyLive)
class PatientAllergyLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'allergy_type', 'allergen', 'reaction', 'pat_allergy_date']

@admin.register(PatientAllergyTemp)
class PatientAllergyTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'allergy_type', 'allergen', 'reaction', 'pat_allergy_date']
        

@admin.register(PatientImmunizationLive)
class PatientImmunizationLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_no', 'immunization', 'immunization_date', 'immunization_created_at']

@admin.register(PatientImmunizationTemp)
class PatientImmunizationTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_no', 'immunization', 'immunization_date', 'immunization_created_at']
        

@admin.register(PreMedicineMainLive)
class PreMedicineMainLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'medichine_status', 'created_date']

@admin.register(PreMedicineMainTemp)
class PreMedicineMainTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'medichine_status', 'created_date']
        

@admin.register(PreProceduralChecklistLive)
class PreProceduralChecklistLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'referring_doctor', 'other_name', 'duration', 'cause_kidney_disease', 'comorbidity', 'type1', 'site', 'duration_use', 'others', 'reason_last_access_failure', 'current_intend_access', 'reason_for_current_intended', 'procedure_notes', 'final_access_site', 'surgeon_name', 'signature']

@admin.register(PreProceduralChecklistTemp)
class PreProceduralChecklistTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'referring_doctor', 'other_name', 'duration', 'cause_kidney_disease', 'comorbidity', 'type1', 'site', 'duration_use', 'others', 'reason_last_access_failure', 'current_intend_access', 'reason_for_current_intended', 'procedure_notes', 'final_access_site', 'surgeon_name', 'signature']
        

@admin.register(PresentingComplaintLive)
class PresentingComplaintLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'visit_date', 'presenting_comp', 'initial_comp']

@admin.register(PresentingComplaintTemp)
class PresentingComplaintTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'visit_date', 'presenting_comp', 'initial_comp']
        

@admin.register(ReferralFormLive)
class ReferralFormLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'referring_doctor', 'referral_hospital', 'other_names', 'duration_dialysis', 'cause_kidney', 'comorbidity', 'reason', 'current_medication', 'dosage', 'duration', 'others', 'procedural_notes']

@admin.register(ReferralFormTemp)
class ReferralFormTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'referring_doctor', 'referral_hospital', 'other_names', 'duration_dialysis', 'cause_kidney', 'comorbidity', 'reason', 'current_medication', 'dosage', 'duration', 'others', 'procedural_notes']
        

@admin.register(ReferralNotesLive)
class ReferralNotesLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'date', 'doctor', 'register_id', 'diagnosis']

@admin.register(ReferralNotesTemp)
class ReferralNotesTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'date', 'doctor', 'register_id', 'diagnosis']
        

@admin.register(TriageInfoLive)
class TriageInfoLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_id', 'social_status', 'tobacco_frequency', 'alcohol_frequency', 'other_family_disease', 'past_other_disease', 'past_surgery_other', 'skin_other', 'visit_date', 'vital_bp', 'vital_pulse', 'vital_temp', 'patient_name']

@admin.register(TriageInfoTemp)
class TriageInfoTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_id', 'social_status', 'tobacco_frequency', 'alcohol_frequency', 'other_family_disease', 'past_other_disease', 'past_surgery_other', 'skin_other', 'visit_date', 'vital_bp', 'vital_pulse', 'vital_temp', 'patient_name']
        

@admin.register(DentalTreatmentDetailsSubLive)
class DentalTreatmentDetailsSubLiveAdmin(admin.ModelAdmin):
    list_display = ['dental_treatment', 'treatment_service', 'treatment_medicines', 'treatment_status']

@admin.register(DentalTreatmentDetailsSubTemp)
class DentalTreatmentDetailsSubTempAdmin(admin.ModelAdmin):
    list_display=['dental_treatment', 'treatment_service', 'treatment_medicines', 'treatment_status']
        

@admin.register(EmrInfoRecordLive)
class EmrInfoRecordLiveAdmin(admin.ModelAdmin):
    list_display = ['emrinfo', 'medical_record_type', 'medical_record_file', 'emr_created_at']

@admin.register(EmrInfoRecordTemp)
class EmrInfoRecordTempAdmin(admin.ModelAdmin):
    list_display=['emrinfo', 'medical_record_type', 'medical_record_file', 'emr_created_at']
        

@admin.register(InvestigationProcedureSubLive)
class InvestigationProcedureSubLiveAdmin(admin.ModelAdmin):
    list_display = ['main_id', 'investigation_and_procedure', 'result_status', 'investigation_created']

@admin.register(InvestigationProcedureSubTemp)
class InvestigationProcedureSubTempAdmin(admin.ModelAdmin):
    list_display=['main_id', 'investigation_and_procedure', 'result_status', 'investigation_created']
        

@admin.register(VitalSignLive)
class VitalSignLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'bill_no', 'sys_bp', 'dia_bp', 'temp', 'weight', 'height', 'bmi', 'resp_rate', 'heart_rate', 'urine_output', 'blood_sugar_f', 'blood_sugar_r', 'spo2', 'avpu', 'trauma', 'mobility', 'oxygen_supplementation', 'comments', 'gcs']

@admin.register(VitalSignTemp)
class VitalSignTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'bill_no', 'sys_bp', 'dia_bp', 'temp', 'weight', 'height', 'bmi', 'resp_rate', 'heart_rate', 'urine_output', 'blood_sugar_f', 'blood_sugar_r', 'spo2', 'avpu', 'trauma', 'mobility', 'oxygen_supplementation', 'comments', 'gcs']
        

@admin.register(PreMedicineSubLive)
class PreMedicineSubLiveAdmin(admin.ModelAdmin):
    list_display = ['main_id', 'medicine', 'dosage', 'frequency', 'food_relations', 'route', 'instruction', 'prescribe_start_date', 'prescribe_end_date', 'prescribed_date', 'pre_medidcine_sub_status', 'medichine_status']

@admin.register(PreMedicineSubTemp)
class PreMedicineSubTempAdmin(admin.ModelAdmin):
    list_display=['main_id', 'medicine', 'dosage', 'frequency', 'food_relations', 'route', 'instruction', 'prescribe_start_date', 'prescribe_end_date', 'prescribed_date', 'pre_medidcine_sub_status', 'medichine_status']
        