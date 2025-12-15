from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(SurgicalSafetyChecklistIdentityChoicesLive)
class SurgicalSafetyChecklistIdentityChoicesLiveAdmin(admin.ModelAdmin):
    list_display = ['identity', 'description']

@admin.register(SurgicalSafetyChecklistIdentityChoicesTemp)
class SurgicalSafetyChecklistIdentityChoicesTempAdmin(admin.ModelAdmin):
    list_display=['identity', 'description']
        

@admin.register(AvailableDayScheduleMasterTempLive)
class AvailableDayScheduleMasterTempLiveAdmin(admin.ModelAdmin):
    list_display = ['doctor_id', 'dates_available', 'schedule_id_of_each_slot', 'time_slots']

@admin.register(AvailableDayScheduleMasterTempTemp)
class AvailableDayScheduleMasterTempTempAdmin(admin.ModelAdmin):
    list_display=['doctor_id', 'dates_available', 'schedule_id_of_each_slot', 'time_slots']
        

@admin.register(OPDoctorsLive)
class OPDoctorsLiveAdmin(admin.ModelAdmin):
    list_display = ['op_id', 'doctor_id', 'department', 'surgery_name']

@admin.register(OPDoctorsTemp)
class OPDoctorsTempAdmin(admin.ModelAdmin):
    list_display=['op_id', 'doctor_id', 'department', 'surgery_name']
        

@admin.register(AdmittedOTBookingLive)
class AdmittedOTBookingLiveAdmin(admin.ModelAdmin):
    list_display = ['op_id', 'uhid', 'admission_id', 'date_operation', 'date_booking', 'op_starttime', 'op_endtime', 'duration', 'surgery_name', 'op_theater', 'surgery_procedure', 'group', 'subgroup', 'operation_instruction', 'cancellation_reason', 'patient_status', 'voucher_status', 'booking_status']

@admin.register(AdmittedOTBookingTemp)
class AdmittedOTBookingTempAdmin(admin.ModelAdmin):
    list_display=['op_id', 'uhid', 'admission_id', 'date_operation', 'date_booking', 'op_starttime', 'op_endtime', 'duration', 'surgery_name', 'op_theater', 'surgery_procedure', 'group', 'subgroup', 'operation_instruction', 'cancellation_reason', 'patient_status', 'voucher_status', 'booking_status']
        

@admin.register(SurgicalSafetyChecklistLive)
class SurgicalSafetyChecklistLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'diagnosis', 'date_of_time_surgery', 'identity', 'remark_identity', 'site_marketing', 'remark_site_marketing', 'procedure', 'remark_procedure', 'consent', 'remark_consent', 'anaesthesia_safety', 'remark_anaesthesia_safety', 'pulse_oxidate', 'remark_pulse_oxidate', 'patient_have_allergy', 'remark_patient_have_allergy', 'difficult_airways', 'remark_difficult_airways', 'risk_of', 'remark_risk_of', 'conform_all_team', 'remark_conform_all_team', 'patient', 'remark_patient', 'site', 'remark_site', 'procedure_surgeon', 'remark_procedure_surgeon', 'unexpected_steps', 'remark_unexpected_steps', 'operation_duration', 'remark_operation_duration', 'anticipated', 'remark_anticipated', 'specific_patient_concerns', 'remark_specific_patient_concerns', 'sterility', 'remark_sterility', 'equipments_received', 'remark_equipments_received', 'antibiotics_prophylaxis', 'remark_antibiotics_prophylaxis', 'essential_imaging', 'remark_essential_imaging', 'procedure_done', 'remark_procedure_done', 'instrument_sponge', 'remark_instrument_sponge', 'specimen_is_labeled', 'remark_specimen_is_labeled', 'equipment_problems', 'remark_equipment_problems', 'surgeon_anaesthesia_professiona', 'remark_surgeon_anaesthesia_professiona']

@admin.register(SurgicalSafetyChecklistTemp)
class SurgicalSafetyChecklistTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'diagnosis', 'date_of_time_surgery', 'identity', 'remark_identity', 'site_marketing', 'remark_site_marketing', 'procedure', 'remark_procedure', 'consent', 'remark_consent', 'anaesthesia_safety', 'remark_anaesthesia_safety', 'pulse_oxidate', 'remark_pulse_oxidate', 'patient_have_allergy', 'remark_patient_have_allergy', 'difficult_airways', 'remark_difficult_airways', 'risk_of', 'remark_risk_of', 'conform_all_team', 'remark_conform_all_team', 'patient', 'remark_patient', 'site', 'remark_site', 'procedure_surgeon', 'remark_procedure_surgeon', 'unexpected_steps', 'remark_unexpected_steps', 'operation_duration', 'remark_operation_duration', 'anticipated', 'remark_anticipated', 'specific_patient_concerns', 'remark_specific_patient_concerns', 'sterility', 'remark_sterility', 'equipments_received', 'remark_equipments_received', 'antibiotics_prophylaxis', 'remark_antibiotics_prophylaxis', 'essential_imaging', 'remark_essential_imaging', 'procedure_done', 'remark_procedure_done', 'instrument_sponge', 'remark_instrument_sponge', 'specimen_is_labeled', 'remark_specimen_is_labeled', 'equipment_problems', 'remark_equipment_problems', 'surgeon_anaesthesia_professiona', 'remark_surgeon_anaesthesia_professiona']
        

@admin.register(ClinicalNotesLive)
class ClinicalNotesLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'op_id', 'consultant', 'template1', 'template2', 'medication_adm', 'chest', 'cvs', 'temperature', 'blood_pressure', 'select1', 'select2']

@admin.register(ClinicalNotesTemp)
class ClinicalNotesTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'op_id', 'consultant', 'template1', 'template2', 'medication_adm', 'chest', 'cvs', 'temperature', 'blood_pressure', 'select1', 'select2']
        

@admin.register(ConsultantNotesLive)
class ConsultantNotesLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'op_id', 'date', 'consultant', 'user']

@admin.register(ConsultantNotesTemp)
class ConsultantNotesTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'op_id', 'date', 'consultant',  'user']
        

@admin.register(NurseNotesLive)
class NurseNotesLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'op_id', 'consultant', 'subjective', 'objective', 'assessment', 'plan']

@admin.register(NurseNotesTemp)
class NurseNotesTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'op_id', 'consultant', 'subjective', 'objective', 'assessment', 'plan']
        

@admin.register(PostAnaesthesiaMonitoringRecordsheetLive)
class PostAnaesthesiaMonitoringRecordsheetLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'op_id', 'date', 'time', 'diagnosis', 'name_of_procedure', 'name_of_anaesthetist', 'awake_alert_asleep', 'heart_rate', 'blood_pressure', 'respiration_rate', 'pulse_rate', 'sp02', 'iv_fluids', 'responsiveness', 'nausea_emesis', 'shifting', 'transfer_note', 'other_notes']

@admin.register(PostAnaesthesiaMonitoringRecordsheetTemp)
class PostAnaesthesiaMonitoringRecordsheetTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'op_id', 'date', 'time', 'diagnosis', 'name_of_procedure', 'name_of_anaesthetist', 'awake_alert_asleep', 'heart_rate', 'blood_pressure', 'respiration_rate', 'pulse_rate', 'sp02', 'iv_fluids', 'responsiveness', 'nausea_emesis', 'shifting', 'transfer_note', 'other_notes']
        

@admin.register(PreOperatingLive)
class PreOperatingLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'op_id', 'diagnosis',  'name_of_surgery', 'anaesthesia_planned', 'pre_op_medications_given', 'patient_npo_since_date_time', 'consents', 'pac_done', 'isolation_required', 'vital_signs', 'bp', 'hr', 'consciousness', 'temp', 'resp', 'spo2']

@admin.register(PreOperatingTemp)
class PreOperatingTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'op_id', 'diagnosis',  'name_of_surgery', 'anaesthesia_planned', 'pre_op_medications_given', 'patient_npo_since_date_time', 'consents', 'pac_done', 'isolation_required', 'vital_signs', 'bp', 'hr', 'consciousness', 'temp', 'resp', 'spo2']
        

@admin.register(OPNurseLive)
class OPNurseLiveAdmin(admin.ModelAdmin):
    list_display = ['op_id', 'nurse_name']

@admin.register(OPNurseTemp)
class OPNurseTempAdmin(admin.ModelAdmin):
    list_display=['op_id', 'nurse_name']
        