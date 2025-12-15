from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(RISReportLive)
class RISReportLiveAdmin(admin.ModelAdmin):
    list_display = ['description', 'conclusion', 'location']

@admin.register(RISReportTemp)
class RISReportTempAdmin(admin.ModelAdmin):
    list_display=['description', 'conclusion', 'location']
        

@admin.register(LabPendingInvestigationLive)
class LabPendingInvestigationLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'uhid', 'visit_id', 'admission_id', 'bill_no', 'investigation_status_2', 'investigation_status', 'source_status', 'service_name', 'order_date_time', 'validated_at', 'result_entry_at', 'report_generated_at']

@admin.register(LabPendingInvestigationTemp)
class LabPendingInvestigationTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'uhid', 'visit_id', 'admission_id', 'bill_no', 'investigation_status_2', 'investigation_status', 'source_status', 'service_name', 'order_date_time', 'validated_at', 'result_entry_at', 'report_generated_at']
        

@admin.register(PendingInvestigationIPDLive)
class PendingInvestigationIPDLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_id', 'profile_name', 'service_name', 'admission_id', 'service_category', 'service_sub_category', 'service_department', 'service_sub_department', 'date_time', 'status', 'source_status', 'validated_at', 'result_entry_at_ipd', 'status_2']

@admin.register(PendingInvestigationIPDTemp)
class PendingInvestigationIPDTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_id', 'profile_name', 'service_name', 'admission_id', 'service_category', 'service_sub_category', 'service_department', 'service_sub_department', 'date_time', 'status', 'source_status', 'validated_at', 'result_entry_at_ipd', 'status_2']
        

@admin.register(PendingInvestigationmainLive)
class PendingInvestigationmainLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_id', 'profile_name', 'department', 'sub_department', 'date_time', 'location', 'requisition_id']

@admin.register(PendingInvestigationmainTemp)
class PendingInvestigationmainTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_id', 'profile_name', 'department', 'sub_department', 'date_time', 'location', 'requisition_id']
        

@admin.register(RISPendingInvestigationmainLive)
class RISPendingInvestigationmainLiveAdmin(admin.ModelAdmin):
    list_display = ['bill_no', 'test_id', 'uhid', 'visit_id', 'service', 'location']

@admin.register(RISPendingInvestigationmainTemp)
class RISPendingInvestigationmainTempAdmin(admin.ModelAdmin):
    list_display=['bill_no', 'test_id', 'uhid', 'visit_id', 'service', 'location']
        

@admin.register(SampleCollectedLive)
class SampleCollectedLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_name', 'date_time', 'department', 'sub_department', 'status', 'source_status', 'validated_at', 'result_entry_at', 'doctor_id', 'location', 'requisition_id']

@admin.register(SampleCollectedTemp)
class SampleCollectedTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_name', 'date_time', 'department', 'sub_department', 'status', 'source_status', 'validated_at', 'result_entry_at', 'doctor_id', 'location', 'requisition_id']
        

@admin.register(SampleCollectedIPDLive)
class SampleCollectedIPDLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_id', 'profile_name', 'date_time', 'department', 'sub_department', 'status', 'source_status', 'validated_at', 'result_entry_at', 'doctor_id', 'location']

@admin.register(SampleCollectedIPDTemp)
class SampleCollectedIPDTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'test_id', 'uhid', 'visit_id', 'bill_no', 'profile_id', 'profile_name', 'date_time', 'department', 'sub_department', 'status', 'source_status', 'validated_at', 'result_entry_at', 'doctor_id', 'location']
        

@admin.register(LabResultEntryLive)
class LabResultEntryLiveAdmin(admin.ModelAdmin):
    list_display = ['test_id', 'service_name', 'range', 'value', 'units', 'status', 'requisition_id']

@admin.register(LabResultEntryTemp)
class LabResultEntryTempAdmin(admin.ModelAdmin):
    list_display=['test_id', 'service_name', 'range', 'value', 'units', 'status', 'requisition_id']
        

@admin.register(LabSampleCollectedLive)
class LabSampleCollectedLiveAdmin(admin.ModelAdmin):
    list_display = ['pat_id', 'test_id', 'date_time', 'profile_name', 'service_name', 'requisition_id', 'source_status']

@admin.register(LabSampleCollectedTemp)
class LabSampleCollectedTempAdmin(admin.ModelAdmin):
    list_display=['pat_id', 'test_id', 'date_time', 'profile_name', 'service_name', 'requisition_id', 'source_status']
        

@admin.register(SampleCollectionLive)
class SampleCollectionLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'test_id', 'lab_service_name', 'type_of_sample', 'volume', 'technician_name', 'date_time', 'requisition_id']

@admin.register(SampleCollectionTemp)
class SampleCollectionTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'test_id', 'lab_service_name', 'type_of_sample', 'volume', 'technician_name', 'date_time', 'requisition_id']
        

@admin.register(LabResultEntryRecordsLive)
class LabResultEntryRecordsLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'test_id', 'profile_id', 'profile_name', 'service_name', 'range', 'value', 'units']

@admin.register(LabResultEntryRecordsTemp)
class LabResultEntryRecordsTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'test_id', 'profile_id', 'profile_name', 'service_name', 'range', 'value', 'units']
        

@admin.register(PAPSMEARLive)
class PAPSMEARLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid_id', 'test_id', 'template']

@admin.register(PAPSMEARTemp)
class PAPSMEARTempAdmin(admin.ModelAdmin):
    list_display=['uhid_id', 'test_id', 'template']
        

@admin.register(ValidationRecordLive)
class ValidationRecordLiveAdmin(admin.ModelAdmin):
    list_display = ['ptid', 'uhid', 'validated_by', 'date_time']

@admin.register(ValidationRecordTemp)
class ValidationRecordTempAdmin(admin.ModelAdmin):
    list_display=['ptid', 'uhid', 'validated_by', 'date_time']
        
@admin.register(LabTestResultTemp)
class LabTestResultTempAdmin(admin.ModelAdmin):
    list_display = ['name', 'uhid', 'visit_id', 'doctor_name', 'service_name', 'status', 'test_range', 'value']


@admin.register(LabTestResultMain)
class LabTestResultMainAdmin(admin.ModelAdmin):
    list_display = ['name', 'uhid', 'visit_id', 'doctor_name', 'service_name', 'status', 'test_range', 'value']
