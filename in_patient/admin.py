from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(BedMasterMainLive)
class BedMasterMainLiveAdmin(admin.ModelAdmin):
    list_display = ['wing_name', 'floor_name', 'room_number', 'bed_no', 'ward_type', 'ward_category', 'bed_location', 'status', 'description']

@admin.register(BedMasterMainTemp)
class BedMasterMainTempAdmin(admin.ModelAdmin):
    list_display=['wing_name', 'floor_name', 'room_number', 'bed_no', 'ward_type', 'ward_category', 'bed_location', 'status', 'description']
        

@admin.register(BedAllotmentsLive)
class BedAllotmentsLiveAdmin(admin.ModelAdmin):
    list_display = ['bed_id', 'room_nos', 'bed_nos']

@admin.register(BedAllotmentsTemp)
class BedAllotmentsTempAdmin(admin.ModelAdmin):
    list_display=['bed_id', 'room_nos', 'bed_nos']
        

@admin.register(AdmissionWardCategoryLive)
class AdmissionWardCategoryLiveAdmin(admin.ModelAdmin):
    list_display = ['ward_type', 'ward_category', 'description']

@admin.register(AdmissionWardCategoryTemp)
class AdmissionWardCategoryTempAdmin(admin.ModelAdmin):
    list_display=['ward_type', 'ward_category', 'description']
        

@admin.register(AdmissionInfosLive)
class AdmissionInfosLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'admission_datetime', 'admission_type', 'req_ward_type', 'req_ward_cate', 'mlc_no', 'primary_doctor', 'department', 'secondary_doctor', 'ref_hospital', 'admission_charge', 'schedule_id', 'bed_no', 'status', 'discharge_date', 'co_pay', 'co_pay_patient', 'tariff_name', 'insurance_name', 'package']

@admin.register(AdmissionInfosTemp)
class AdmissionInfosTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'admission_datetime', 'admission_type', 'req_ward_type', 'req_ward_cate', 'mlc_no', 'primary_doctor', 'department', 'secondary_doctor', 'ref_hospital', 'admission_charge', 'schedule_id', 'bed_no', 'status', 'discharge_date', 'co_pay', 'co_pay_patient', 'tariff_name', 'insurance_name', 'package']
        

@admin.register(AdmissionStatusLive)
class AdmissionStatusLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'status', 'schedule_id', 'desc']

@admin.register(AdmissionStatusTemp)
class AdmissionStatusTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'status', 'schedule_id', 'desc']
        

@admin.register(BedTransferLive)
class BedTransferLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'bed_transfer_id', 'from_ward_type', 'from_ward_cat', 'from_bed_no', 'to_ward_type', 'to_ward_cat', 'to_bed_no', 'transfer_datatime']

@admin.register(BedTransferTemp)
class BedTransferTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'bed_transfer_id', 'from_ward_type', 'from_ward_cat', 'from_bed_no', 'to_ward_type', 'to_ward_cat', 'to_bed_no', 'transfer_datatime']
        

@admin.register(ConsultationMainLive)
class ConsultationMainLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'consultation_id', 'service_name', 'service_charge', 'qty', 'cons_date', 'requisition_id']

@admin.register(ConsultationMainTemp)
class ConsultationMainTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'consultation_id', 'service_name', 'service_charge', 'qty', 'cons_date', 'requisition_id']
        

@admin.register(ConsultationTempLive)
class ConsultationTempLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'service_name', 'qty', 'service_charge']

@admin.register(ConsultationTempTemp)
class ConsultationTempTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'service_name', 'qty', 'service_charge']
        

@admin.register(DoctorTransferLive)
class DoctorTransferLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'doctor_transfer_id', 'from_doctor', 'from_department', 'to_doctor', 'to_department', 'transfer_datatime']

@admin.register(DoctorTransferTemp)
class DoctorTransferTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'doctor_transfer_id', 'from_doctor', 'from_department', 'to_doctor', 'to_department', 'transfer_datatime']
        

@admin.register(InvestigationMainLive)
class InvestigationMainLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'investigation_id', 'service_name', 'qty', 'service_type', 'service_charge', 'requisition_id', 'date_time']

@admin.register(InvestigationMainTemp)
class InvestigationMainTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'investigation_id', 'service_name', 'qty', 'service_type', 'service_charge', 'requisition_id', 'date_time']
        

@admin.register(InvestigationTempLive)
class InvestigationTempLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'service_name', 'qty', 'service_charge']

@admin.register(InvestigationTempTemp)
class InvestigationTempTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'service_name', 'qty', 'service_charge']
        

@admin.register(IpdAdvancdPayLive)
class IpdAdvancdPayLiveAdmin(admin.ModelAdmin):
    list_display = ['receipt_no', 'uhid', 'admission_id', 'adv_amt', 'mode_type', 'bank_no', 'card_no', 'paid_by', 'ref_number', 'card_holder_name', 'remark', 'status']

@admin.register(IpdAdvancdPayTemp)
class IpdAdvancdPayTempAdmin(admin.ModelAdmin):
    list_display=['receipt_no', 'uhid', 'admission_id', 'adv_amt', 'mode_type', 'bank_no', 'card_no', 'paid_by', 'ref_number', 'card_holder_name', 'remark', 'status']
        

@admin.register(IpdAdvancedPayLive)
class IpdAdvancedPayLiveAdmin(admin.ModelAdmin):
    list_display = ['receipt_no', 'uhid', 'admission_id', 'advance_amount', 'mode_type', 'bank_no', 'card_no', 'paid_by', 'reference_number', 'mobile_number', 'card_holder_name', 'remark']

@admin.register(IpdAdvancedPayTemp)
class IpdAdvancedPayTempAdmin(admin.ModelAdmin):
    list_display=['receipt_no', 'uhid', 'admission_id', 'advance_amount', 'mode_type', 'bank_no', 'card_no', 'paid_by', 'reference_number', 'mobile_number', 'card_holder_name', 'remark']
        

@admin.register(IPDBillingMainLive)
class IPDBillingMainLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'ipd_bill_no', 'service_charge', 'discount', 'net_amt', 'paid_amt', 'payable_amt', 'outstanding_amt', 'tot_qty', 'remark', 'advance_paid_amt', 'refund_amt_to_patient', 'patient_due_amt', 'bill_status', 'bill_types', 'checklist_status', 'claim_status', 'claim_amt_status', 'lou_no', 'claim_no', 'batch_no', 'paid_claim_amt', 'insurance_amt', 'inside_package_amt', 'out_side_amt', 'bp_payable_amt', 'package_dis_amt', 'bp_net_amt']

@admin.register(IPDBillingMainTemp)
class IPDBillingMainTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'ipd_bill_no', 'service_charge', 'discount', 'net_amt', 'paid_amt', 'payable_amt', 'outstanding_amt', 'tot_qty', 'remark', 'advance_paid_amt', 'refund_amt_to_patient', 'patient_due_amt', 'bill_status', 'bill_types', 'checklist_status', 'claim_status', 'claim_amt_status', 'lou_no', 'claim_no', 'batch_no', 'paid_claim_amt', 'insurance_amt', 'inside_package_amt', 'out_side_amt', 'bp_payable_amt', 'package_dis_amt', 'bp_net_amt']
        

@admin.register(IPDBillingTempLive)
class IPDBillingTempLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'temp_bill_no', 'service_name', 'service_charge', 'qty', 'discount', 'net_amt', 'payable_amt', 'paid_amt', 'outstanding_amt', 'requisition_id', 'remark', 'status', 'package_status']

@admin.register(IPDBillingTempTemp)
class IPDBillingTempTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'temp_bill_no', 'service_name', 'service_charge', 'qty', 'discount', 'net_amt', 'payable_amt', 'paid_amt', 'outstanding_amt', 'requisition_id', 'remark', 'status', 'package_status']
        

@admin.register(MedicationMainLive)
class MedicationMainLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'medication_id', 'mediaction_name', 'qty', 'medidicine_charge', 'status', 'date_time']

@admin.register(MedicationMainTemp)
class MedicationMainTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'medication_id', 'mediaction_name', 'qty', 'medidicine_charge', 'status', 'date_time']
        

@admin.register(MedicationTempLive)
class MedicationTempLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'mediaction_name', 'qty', 'medidicine_charge']

@admin.register(MedicationTempTemp)
class MedicationTempTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'mediaction_name', 'qty', 'medidicine_charge']
        

@admin.register(ProcedureMainLive)
class ProcedureMainLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'procedure_id', 'service_name', 'qty', 'service_charge', 'requisition_id', 'pro_date', 'package_status']

@admin.register(ProcedureMainTemp)
class ProcedureMainTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'procedure_id', 'service_name', 'qty', 'service_charge', 'requisition_id', 'pro_date', 'package_status']
        

@admin.register(ProcedureTempLive)
class ProcedureTempLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'service_name', 'qty', 'service_charge']

@admin.register(ProcedureTempTemp)
class ProcedureTempTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'service_name', 'qty', 'service_charge']
        

@admin.register(IpdBillingPayDetailLive)
class IpdBillingPayDetailLiveAdmin(admin.ModelAdmin):
    list_display = ['receipt_no', 'uhid', 'admission_id', 'ipd_bill_no', 'payable_amt', 'paid_amt', 'due_amt', 'advance_amt', 'refund_amt', 'mode_type', 'bank_no', 'card_no', 'paid_by', 'ref_number', 'card_holder_name', 'remark', 'bill_status', 'bill_types']

@admin.register(IpdBillingPayDetailTemp)
class IpdBillingPayDetailTempAdmin(admin.ModelAdmin):
    list_display=['receipt_no', 'uhid', 'admission_id', 'ipd_bill_no', 'payable_amt', 'paid_amt', 'due_amt', 'advance_amt', 'refund_amt', 'mode_type', 'bank_no', 'card_no', 'paid_by', 'ref_number', 'card_holder_name', 'remark', 'bill_status', 'bill_types']
        

@admin.register(IPDBillingSubLive)
class IPDBillingSubLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'ipd_bill_no', 'service_name', 'service_request_date', 'service_charge', 'discount', 'net_amt', 'payabl_amt', 'outstanding_amt', 'qty', 'requition', 'remark', 'bill_status', 'package_status']

@admin.register(IPDBillingSubTemp)
class IPDBillingSubTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'ipd_bill_no', 'service_name', 'service_request_date', 'service_charge', 'discount', 'net_amt', 'payabl_amt', 'outstanding_amt', 'qty', 'requition', 'remark', 'bill_status', 'package_status']
        

@admin.register(AdmissionTracking)
class AdmissionTrackingAdmin(admin.ModelAdmin):
   list_display = [
        'id',
        'branch',
        'uhid',
        'admission_id',
        'admission_datetime',
        'admission_type',
        'req_ward_type',
        'req_ward_cate',
        'infected',
        'mlc',
        'mlc_no',
        'primary_doctor',
        'department',
        'secondary_doctor',
        'ref_hospital',
        'admission_charge',
        'schedule_id',
        'bed_no',
        'status',
        'discharge_date',
        'co_pay',
        'co_pay_patient',
        'tariff_name',
        'insurance_name',
        'package',
        'is_discharged',
    ]