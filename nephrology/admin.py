from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(AccessSiteInfectionLive)
class AccessSiteInfectionLiveAdmin(admin.ModelAdmin):
    list_display = ['access_site_infection', 'description']

@admin.register(AccessSiteInfectionTemp)
class AccessSiteInfectionTempAdmin(admin.ModelAdmin):
    list_display=['access_site_infection', 'description']
        

@admin.register(AddDrugsDialysisLive)
class AddDrugsDialysisLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'medicine_name', 'rout', 'dosage_pr_adm', 'remark', 'batch_no', 'expiry_date', 'quantity', 'administered_by', 'doctor', 'date_time']

@admin.register(AddDrugsDialysisTemp)
class AddDrugsDialysisTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'medicine_name', 'rout', 'dosage_pr_adm', 'remark', 'batch_no', 'expiry_date', 'quantity', 'administered_by', 'doctor', 'date_time']
        

@admin.register(IntraDialysisPerHourInputLive)
class IntraDialysisPerHourInputLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'time', 'bp_mmhg1', 'bp_mmhg2', 'bp_time', 'pulse', 'total_uf_removal', 'uf_rate', 'blood_pump_flow_rate', 'heparine_pump_infusion_rate', 'dialysate_temp', 'conductivity', 'venus_pressure', 'dialysate_pressure', 'tmp', 'dialysis_time', 'dialysis_flow_rate', 'remark', 'sign']

@admin.register(IntraDialysisPerHourInputTemp)
class IntraDialysisPerHourInputTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'time', 'bp_mmhg1', 'bp_mmhg2', 'bp_time', 'pulse', 'total_uf_removal', 'uf_rate', 'blood_pump_flow_rate', 'heparine_pump_infusion_rate', 'dialysate_temp', 'conductivity', 'venus_pressure', 'dialysate_pressure', 'tmp', 'dialysis_time', 'dialysis_flow_rate', 'remark', 'sign']
        

@admin.register(PermanentAccessLive)
class PermanentAccessLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'prim_aces', 'date_initiation', 'doctor_name', 'access_site', 'date_failure', 'remark', 'hospital_name']

@admin.register(PermanentAccessTemp)
class PermanentAccessTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'prim_aces', 'date_initiation', 'doctor_name', 'access_site', 'date_failure', 'remark', 'hospital_name']
        

@admin.register(PostDialysisDetailsLive)
class PostDialysisDetailsLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'status', 'closing_attendent', 'completion_status', 'end_time', 'duration', 'next_day_dialysis', 'shift', 'bp_sitting_max', 'bp_sitting_min', 'bp_standing_max', 'bp_standing_min', 'respiration', 'pulse_sitting', 'pulse_standing', 'temperature', 'measured_wt', 'wheelchair_wt', 'prosthetic_wt', 'condition_assessment', 'prolonged_bleeding_at_punctured_sites', 'weight_lost', 'fluid_removed', 'uf_rate', 'heparin_left', 'total_heparin_infused', 'dialyzer_rating', 'bruit_thrill', 'minimum_bp_max', 'minimum_bp_min', 'minimum_bp_time', 'dialysis_odometer_end_eating', 'completion_notes', 'next_pre_dialysis_notes']

@admin.register(PostDialysisDetailsTemp)
class PostDialysisDetailsTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'status', 'closing_attendent', 'completion_status', 'end_time', 'duration', 'next_day_dialysis', 'shift', 'bp_sitting_max', 'bp_sitting_min', 'bp_standing_max', 'bp_standing_min', 'respiration', 'pulse_sitting', 'pulse_standing', 'temperature', 'measured_wt', 'wheelchair_wt', 'prosthetic_wt', 'condition_assessment', 'prolonged_bleeding_at_punctured_sites', 'weight_lost', 'fluid_removed', 'uf_rate', 'heparin_left', 'total_heparin_infused', 'dialyzer_rating', 'bruit_thrill', 'minimum_bp_max', 'minimum_bp_min', 'minimum_bp_time', 'dialysis_odometer_end_eating', 'completion_notes', 'next_pre_dialysis_notes']
        

@admin.register(PostDialysisDischargeSheetLive)
class PostDialysisDischargeSheetLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'cause_esrd', 'duration_of_dialysis', 'coexisting_comorbidities', 'access', 'status', 'duration', 'bp', 'kt_v', 'acc_qb', 'outcome', 'recommendations', 'tca', 'nephrologist']

@admin.register(PostDialysisDischargeSheetTemp)
class PostDialysisDischargeSheetTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'cause_esrd', 'duration_of_dialysis', 'coexisting_comorbidities', 'access', 'status', 'duration', 'bp', 'kt_v', 'acc_qb', 'outcome', 'recommendations', 'tca', 'nephrologist']
        

@admin.register(PreDialysisAssessmentLive)
class PreDialysisAssessmentLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id']

@admin.register(PreDialysisAssessmentTemp)
class PreDialysisAssessmentTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id']
        

@admin.register(PreDialysisDetailsLive)
class PreDialysisDetailsLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'pre_post_dialysis', 'status', 'physian', 'primary_dialysis_theraphy', 'secondry_dialysis_theraphy', 'password', 'cannulation_nurse', 'location', 'machine_name', 'asset_type', 'bruit_thrill', 'access_site', 'access_site_infection', 'iso_uf', 'dialysis_type', 'other_staff', 'completion_status', 'needle_type', 'dialyser', 'bundle_volume', 'reprocess_number', 'reprocessed_date', 'rating', 'single_used_dialyzer', 'bp_sitting_max', 'bp_sitting_min', 'bp_standing_max', 'bp_standing_min', 'respiration', 'pulse_sitting', 'pulse_standing', 'tempreture', 'measured_wt', 'wheelchair_wt', 'prosthetic_wt', 'condition_assessment', 'assessment', 'current_wt', 'previous_wt', 'weight_change', 'dry_wt_date', 'target_wt', 'excess', 'duration', 'target_uf_vol_kg', 'target_ufr_vol_kg_hr', 'anticoagulation', 'heparin_type', 'initial_dose', 'interim_dose', 'total_heparin_bolus', 'hourly', 'unit_in_syringe', 'dialysis_odometer_str_reading', 'pre_dialysis_assessment',  'fluids_volume_ml']

@admin.register(PreDialysisDetailsTemp)
class PreDialysisDetailsTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'pre_post_dialysis', 'status', 'physian', 'primary_dialysis_theraphy', 'secondry_dialysis_theraphy', 'password', 'cannulation_nurse', 'location', 'machine_name', 'asset_type', 'bruit_thrill', 'access_site', 'access_site_infection', 'iso_uf', 'dialysis_type', 'other_staff', 'completion_status', 'needle_type', 'dialyser', 'bundle_volume', 'reprocess_number', 'reprocessed_date', 'rating', 'single_used_dialyzer', 'bp_sitting_max', 'bp_sitting_min', 'bp_standing_max', 'bp_standing_min', 'respiration', 'pulse_sitting', 'pulse_standing', 'tempreture', 'measured_wt', 'wheelchair_wt', 'prosthetic_wt', 'condition_assessment', 'assessment', 'current_wt', 'previous_wt', 'weight_change', 'dry_wt_date', 'target_wt', 'excess', 'duration', 'target_uf_vol_kg', 'target_ufr_vol_kg_hr', 'anticoagulation', 'heparin_type', 'initial_dose', 'interim_dose', 'total_heparin_bolus', 'hourly', 'unit_in_syringe', 'dialysis_odometer_str_reading', 'pre_dialysis_assessment',  'fluids_volume_ml']
        

@admin.register(PreEquipPreparationPreDialysisLive)
class PreEquipPreparationPreDialysisLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id']

@admin.register(PreEquipPreparationPreDialysisTemp)
class PreEquipPreparationPreDialysisTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id']
        

@admin.register(PrescriptionDialysisLive)
class PrescriptionDialysisLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'dr_name', 'prescription_date', 's_date', 'e_date', 'dry_weight', 'dry_weight_date', 'diagnosis', 'day1', 'shift1', 'duration', 'day2', 'weekly_frequency', 'shift2', 'day3', 'shift3', 'dialysis_membrane', 'day4', 'shift4', 'day5', 'shift5', 'dialysis_type', 'dialyzer', 'dialysate_temperature', 'k_meql', 'ca_meal', 'mg_meal', 'glucose', 'target_bvp', 'dialysate_flow', 'profile1', 'blood_flow', 'profile2', 'bicarb', 'profile3', 'na_meql', 'profile4', 'uf_rate', 'ufr_profile', 'heparin_type', 'initial_dose', 'interim_dose', 'total_heparin_bolus', 'hourly', 'cut_off_time', 'heparin_profile', 'comments',]

@admin.register(PrescriptionDialysisTemp)
class PrescriptionDialysisTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'dr_name', 'prescription_date', 's_date', 'e_date', 'dry_weight', 'dry_weight_date', 'diagnosis', 'day1', 'shift1', 'duration', 'day2', 'weekly_frequency', 'shift2', 'day3', 'shift3', 'dialysis_membrane', 'day4', 'shift4', 'day5', 'shift5', 'dialysis_type', 'dialyzer', 'dialysate_temperature', 'k_meql', 'ca_meal', 'mg_meal', 'glucose', 'target_bvp', 'dialysate_flow', 'profile1', 'blood_flow', 'profile2', 'bicarb', 'profile3', 'na_meql', 'profile4', 'uf_rate', 'ufr_profile', 'heparin_type', 'initial_dose', 'interim_dose', 'total_heparin_bolus', 'hourly', 'cut_off_time', 'heparin_profile', 'comments', ]
        

@admin.register(IntraDialysisLive)
class IntraDialysisLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'visit_id', 'status', 'completion_status']

@admin.register(IntraDialysisTemp)
class IntraDialysisTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'visit_id', 'status', 'completion_status']

@admin.register(NationalityLive)
class NationalityLiveAdmin(admin.ModelAdmin):
    list_display=['code', 'branch', 'name', 'description']
        
        
        
@admin.register(TemporaryAccessLive)
class TemporaryAccessLiveAdmin(admin.ModelAdmin):
    list_display = ['code', 'branch', 'uhid', 'visit_id', 'temp_aces', 'date_initiation', 'doctor_name', 'access_site', 'date_failure', 'remark', 'hospital_name', 'is_deactivate']