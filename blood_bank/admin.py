from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(BloodComponentsDaysChoicesLive)
class BloodComponentsDaysChoicesLiveAdmin(admin.ModelAdmin):
    list_display = ['days_choices', 'blood_group_description']

@admin.register(BloodComponentsDaysChoicesTemp)
class BloodComponentsDaysChoicesTempAdmin(admin.ModelAdmin):
    list_display=['days_choices', 'blood_group_description']
        

@admin.register(DonorTypeMasterLive)
class DonorTypeMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['donor_type', 'donor_type_description']

@admin.register(DonorTypeMasterTemp)
class DonorTypeMasterTempAdmin(admin.ModelAdmin):
    list_display=['donor_type', 'donor_type_description']
        

@admin.register(BloodComponentLive)
class BloodComponentLiveAdmin(admin.ModelAdmin):
    list_display = ['component_id', 'datetime', 'blood_group', 'expiry_date', 'component_unit']

@admin.register(BloodComponentTemp)
class BloodComponentTempAdmin(admin.ModelAdmin):
    list_display=['component_id', 'datetime', 'blood_group', 'expiry_date', 'component_unit']
        

@admin.register(BloodComponentsMasterLive)
class BloodComponentsMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['blood_component_name', 'expiry_days', 'year', 'blood_components_description']

@admin.register(BloodComponentsMasterTemp)
class BloodComponentsMasterTempAdmin(admin.ModelAdmin):
    list_display=['blood_component_name', 'expiry_days', 'year', 'blood_components_description']
        

@admin.register(ComponentSeparationParentLive)
class ComponentSeparationParentLiveAdmin(admin.ModelAdmin):
    list_display = ['separation_id', 'datetime', 'component_id', 'blood_group', 'expiry_date', 'request_component_unit']

@admin.register(ComponentSeparationParentTemp)
class ComponentSeparationParentTempAdmin(admin.ModelAdmin):
    list_display=['separation_id', 'datetime', 'component_id', 'blood_group', 'expiry_date', 'request_component_unit']
        

@admin.register(ComponentSeparationChildLive)
class ComponentSeparationChildLiveAdmin(admin.ModelAdmin):
    list_display = ['separation_id', 'datetime', 'blood_components', 'component_unit', 'expiry_date', 'available_stock']

@admin.register(ComponentSeparationChildTemp)
class ComponentSeparationChildTempAdmin(admin.ModelAdmin):
    list_display=['separation_id', 'datetime', 'blood_components', 'component_unit', 'expiry_date', 'available_stock']
        

@admin.register(ComponentTempLive)
class ComponentTempLiveAdmin(admin.ModelAdmin):
    list_display = ['blood_group', 'expiry_date', 'request_component_unit', 'blood_components', 'component_unit']

@admin.register(ComponentTempTemp)
class ComponentTempTempAdmin(admin.ModelAdmin):
    list_display=['blood_group', 'expiry_date', 'request_component_unit', 'blood_components', 'component_unit']
        

@admin.register(DonorRegistrationsLive)
class DonorRegistrationsLiveAdmin(admin.ModelAdmin):
    list_display = ['title', 'first_name', 'middle_name', 'last_name', 'age', 'dob', 'gender', 'patient_profile', 'registration_date_and_time', 'blood_group', 'marital_status', 'father_or_husband_name', 'mother_name', 'mobile_number', 'address', 'referred_by', 'city', 'state', 'country', 'pin_code', 'aadhar_card', 'pan_card', 'next_of_kin', 'next_of_kin_mob_no', 'alternate_contact_number', 'nationality', 'email']

@admin.register(DonorRegistrationsTemp)
class DonorRegistrationsTempAdmin(admin.ModelAdmin):
    list_display=['title', 'first_name', 'middle_name', 'last_name', 'age', 'dob', 'gender', 'patient_profile', 'registration_date_and_time', 'blood_group', 'marital_status', 'father_or_husband_name', 'mother_name', 'mobile_number', 'address', 'referred_by', 'city', 'state', 'country', 'pin_code', 'aadhar_card', 'pan_card', 'next_of_kin', 'next_of_kin_mob_no', 'alternate_contact_number', 'nationality', 'email']
        

@admin.register(DonorVisitLive)
class DonorVisitLiveAdmin(admin.ModelAdmin):
    list_display = ['donor_visit_id', 'date', 'donor_id', 'donor_type']

@admin.register(DonorVisitTemp)
class DonorVisitTempAdmin(admin.ModelAdmin):
    list_display=['donor_visit_id', 'date', 'donor_id', 'donor_type']
        

@admin.register(ExternalBloodRequestLive)
class ExternalBloodRequestLiveAdmin(admin.ModelAdmin):
    list_display = ['request_id', 'request_date', 'uhid', 'blood_group', 'request', 'blood_components', 'unit_of_blood', 'previous_trans', 'hospital_name', 'doctor_in_charge', 'hospital_mob_no', 'purpose', 'received_blood_unit']

@admin.register(ExternalBloodRequestTemp)
class ExternalBloodRequestTempAdmin(admin.ModelAdmin):
    list_display=['request_id', 'request_date', 'uhid', 'blood_group', 'request', 'blood_components', 'unit_of_blood', 'previous_trans', 'hospital_name', 'doctor_in_charge', 'hospital_mob_no', 'purpose', 'received_blood_unit']
        

@admin.register(BloodDiscardLive)
class BloodDiscardLiveAdmin(admin.ModelAdmin):
    list_display = ['discard_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_components', 'discard_unit', 'discard_type', 'expiry_date', 'reason']

@admin.register(BloodDiscardTemp)
class BloodDiscardTempAdmin(admin.ModelAdmin):
    list_display=['discard_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_components', 'discard_unit', 'discard_type', 'expiry_date', 'reason']
        

@admin.register(BloodStockLive)
class BloodStockLiveAdmin(admin.ModelAdmin):
    list_display = ['collect_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_unit', 'available_stock', 'expiry_date']

@admin.register(BloodStockTemp)
class BloodStockTempAdmin(admin.ModelAdmin):
    list_display=['collect_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_unit', 'available_stock', 'expiry_date']
        

@admin.register(CollectBloodEntryLive)
class CollectBloodEntryLiveAdmin(admin.ModelAdmin):
    list_display = ['collect_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_unit', 'expiry_date']

@admin.register(CollectBloodEntryTemp)
class CollectBloodEntryTempAdmin(admin.ModelAdmin):
    list_display=['collect_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_unit', 'expiry_date']
        

@admin.register(CollectPlateletEntryLive)
class CollectPlateletEntryLiveAdmin(admin.ModelAdmin):
    list_display = ['collect_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'platelet_unit', 'expiry_date']

@admin.register(CollectPlateletEntryTemp)
class CollectPlateletEntryTempAdmin(admin.ModelAdmin):
    list_display=['collect_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'platelet_unit', 'expiry_date']
        

@admin.register(ComponentsStockLive)
class ComponentsStockLiveAdmin(admin.ModelAdmin):
    list_display = ['collect_id', 'separation_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_components', 'component_unit', 'available_stock', 'expiry_date']

@admin.register(ComponentsStockTemp)
class ComponentsStockTempAdmin(admin.ModelAdmin):
    list_display=['collect_id', 'separation_id', 'datetime', 'donor_visit_id', 'donor_id', 'blood_group', 'blood_components', 'component_unit', 'available_stock', 'expiry_date']
        

@admin.register(DonorResultDetailLive)
class DonorResultDetailLiveAdmin(admin.ModelAdmin):
    list_display = ['result_id', 'donor_visit_id', 'date', 'donor_id', 'weight', 'pulse', 'hb', 'blood_pressure', 'temperature', 'donate_previous', 'last_time_donate_date', 'had_anything', 'blood_service', 'service_result', 'blood_sample']

@admin.register(DonorResultDetailTemp)
class DonorResultDetailTempAdmin(admin.ModelAdmin):
    list_display=['result_id', 'donor_visit_id', 'date', 'donor_id', 'weight', 'pulse', 'hb', 'blood_pressure', 'temperature', 'donate_previous', 'last_time_donate_date', 'had_anything', 'blood_service', 'service_result', 'blood_sample']
        

@admin.register(BloodRequestWardLive)
class BloodRequestWardLiveAdmin(admin.ModelAdmin):
    list_display = ['request_id', 'request_date', 'uhid', 'admission_id', 'blood_group', 'blood_unit', 'received_blood_unit', 'purpose', 'request', 'blood_components']

@admin.register(BloodRequestWardTemp)
class BloodRequestWardTempAdmin(admin.ModelAdmin):
    list_display=['request_id', 'request_date', 'uhid', 'admission_id', 'blood_group', 'blood_unit', 'received_blood_unit', 'purpose', 'request', 'blood_components']
        

@admin.register(ExternalBloodIssueLive)
class ExternalBloodIssueLiveAdmin(admin.ModelAdmin):
    list_display = ['issue_id', 'issue_date', 'request_id', 'blood_group', 'issued_blood_unit', 'request_blood_unit', 'blood_components']

@admin.register(ExternalBloodIssueTemp)
class ExternalBloodIssueTempAdmin(admin.ModelAdmin):
    list_display=['issue_id', 'issue_date', 'request_id', 'blood_group', 'issued_blood_unit', 'request_blood_unit', 'blood_components']
        

@admin.register(BloodIssueMainLive)
class BloodIssueMainLiveAdmin(admin.ModelAdmin):
    list_display = ['issue_id', 'issue_date', 'enter_request_id', 'inter_request_id', 'blood_group', 'issued_blood_unit', 'request_blood_unit', 'blood_components', 'issue_type']

@admin.register(BloodIssueMainTemp)
class BloodIssueMainTempAdmin(admin.ModelAdmin):
    list_display=['issue_id', 'issue_date', 'enter_request_id', 'inter_request_id', 'blood_group', 'issued_blood_unit', 'request_blood_unit', 'blood_components', 'issue_type']
        

@admin.register(InternalBloodIssueLive)
class InternalBloodIssueLiveAdmin(admin.ModelAdmin):
    list_display = ['issue_id', 'issue_date', 'request_id', 'blood_group', 'issued_blood_unit', 'request_blood_unit', 'blood_components']

@admin.register(InternalBloodIssueTemp)
class InternalBloodIssueTempAdmin(admin.ModelAdmin):
    list_display=['issue_id', 'issue_date', 'request_id', 'blood_group', 'issued_blood_unit', 'request_blood_unit', 'blood_components']
        

@admin.register(BloodServiceMasterLive)
class BloodServiceMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['service_name', 'blood_service_description']

@admin.register(BloodServiceMasterTemp)
class BloodServiceMasterTempAdmin(admin.ModelAdmin):
    list_display=['service_name', 'blood_service_description']
        