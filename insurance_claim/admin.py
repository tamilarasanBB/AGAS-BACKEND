from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(InsurancePaymentDetailMainLive)
class InsurancePaymentDetailMainLiveAdmin(admin.ModelAdmin):
    list_display = ['receipt_no', 'pay_type', 'location_id', 'uhid', 'admission_id', 'patient_type', 'date_time', 'total_payable_amt', 'total_paid_amt']

@admin.register(InsurancePaymentDetailMainTemp)
class InsurancePaymentDetailMainTempAdmin(admin.ModelAdmin):
    list_display=['receipt_no', 'pay_type', 'location_id', 'uhid', 'admission_id', 'patient_type', 'date_time', 'total_payable_amt', 'total_paid_amt']
        

@admin.register(IPDInsuranceChecklistParentLive)
class IPDInsuranceChecklistParentLiveAdmin(admin.ModelAdmin):
    list_display = ['checklist_no', 'checklist_date', 'bill_no']

@admin.register(IPDInsuranceChecklistParentTemp)
class IPDInsuranceChecklistParentTempAdmin(admin.ModelAdmin):
    list_display=['checklist_no', 'checklist_date', 'bill_no']
        

@admin.register(InsuranceChecklistParentLive)
class InsuranceChecklistParentLiveAdmin(admin.ModelAdmin):
    list_display = ['checklist_no', 'checklist_date', 'bill_no', 'lou_no', 'claim_no', 'batch_no', 'bill_datetime', 'uhid', 'bill_amt', 'net_amt']

@admin.register(InsuranceChecklistParentTemp)
class InsuranceChecklistParentTempAdmin(admin.ModelAdmin):
    list_display=['checklist_no', 'checklist_date', 'bill_no', 'lou_no', 'claim_no', 'batch_no', 'bill_datetime', 'uhid', 'bill_amt', 'net_amt']
        

@admin.register(InsuranceRaisingQueriesLive)
class InsuranceRaisingQueriesLiveAdmin(admin.ModelAdmin):
    list_display = ['bill_no', 'bill_datetime', 'uhid', 'bill_amt', 'net_amt', 'question', 'answer']

@admin.register(InsuranceRaisingQueriesTemp)
class InsuranceRaisingQueriesTempAdmin(admin.ModelAdmin):
    list_display=['bill_no', 'bill_datetime', 'uhid', 'bill_amt', 'net_amt', 'question', 'answer']
        

@admin.register(InsurancePaymentBillDetailLive)
class InsurancePaymentBillDetailLiveAdmin(admin.ModelAdmin):
    list_display = ['receipt_no', 'bill_id', 'claim_amount', 'paid_amount', 'date_time']

@admin.register(InsurancePaymentBillDetailTemp)
class InsurancePaymentBillDetailTempAdmin(admin.ModelAdmin):
    list_display=['receipt_no', 'bill_id', 'claim_amount', 'paid_amount', 'date_time']
        

@admin.register(InsuranceCheckListMasterLive)
class InsuranceCheckListMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['checklist_name', 'description']

@admin.register(InsuranceCheckListMasterTemp)
class InsuranceCheckListMasterTempAdmin(admin.ModelAdmin):
    list_display=['checklist_name', 'description']
        

@admin.register(IPDInsuranceChecklistChildLive)
class IPDInsuranceChecklistChildLiveAdmin(admin.ModelAdmin):
    list_display = ['checklist_no', 'checklist_date', 'document_name', 'prepare_status']

@admin.register(IPDInsuranceChecklistChildTemp)
class IPDInsuranceChecklistChildTempAdmin(admin.ModelAdmin):
    list_display=['checklist_no', 'checklist_date', 'document_name', 'prepare_status']
        

@admin.register(InsuranceChecklistChildLive)
class InsuranceChecklistChildLiveAdmin(admin.ModelAdmin):
    list_display = ['checklist_no', 'checklist_date', 'document_name', 'prepare_status']

@admin.register(InsuranceChecklistChildTemp)
class InsuranceChecklistChildTempAdmin(admin.ModelAdmin):
    list_display=['checklist_no', 'checklist_date', 'document_name', 'prepare_status']
        