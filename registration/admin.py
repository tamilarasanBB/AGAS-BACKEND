from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin


class PatientsRegistrationsAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.defer(
            "billing_group",
        )  # Avoid unnecessary joins


admin.site.register(PatientsRegistrationsAllInOneLive, PatientsRegistrationsAdmin)


# @admin.register(PatientsRegistrationsAllInOneLive)
# class PatientsRegistrationsAllInOneLiveAdmin(admin.ModelAdmin):
#     list_display = ['uhid', 'title', 'first_name', 'middle_name', 'last_name', 'age', 'dob', 'gender',]
class PatientsRegistrationsAllInOneAuditAdmin(admin.ModelAdmin):
    # def get_queryset(self, request):
    #     queryset = super().get_queryset(request)
    #     return queryset.defer('billing_group',)  # Avoid unnecessary joins
    list_display = [
        "uhid",
        "title",
        "first_name",
        "middle_name",
        "last_name",
        "age",
        "dob",
        "gender",
    ]


admin.site.register(
    PatientsRegistrationsAllInOneAudit, PatientsRegistrationsAllInOneAuditAdmin
)

# @admin.register(PatientsRegistrationsAllInOneAudit)
# class PatientsRegistrationsAllInOneAuditAdmin(admin.ModelAdmin):
#     list_display=['audit_custom_record_id', 'created_by']


@admin.register(EstimateBillMainsLive)
class EstimateBillMainsLiveAdmin(admin.ModelAdmin):
    list_display = ["uhid", "services", "services_rate"]


@admin.register(EstimateBillMainsTemp)
class EstimateBillMainsTempAdmin(admin.ModelAdmin):
    list_display = ["uhid", "services", "services_rate"]


@admin.register(EstimateBillSubLive)
class EstimateBillSubLiveAdmin(admin.ModelAdmin):
    list_display = ["uhid", "billing_group", "services", "services_rate"]


@admin.register(EstimateBillSubTemp)
class EstimateBillSubTempAdmin(admin.ModelAdmin):
    list_display = ["uhid", "billing_group", "services", "services_rate"]


@admin.register(EstimateBillTempLive)
class EstimateBillTempLiveAdmin(admin.ModelAdmin):
    list_display = ["uhid", "services", "services_rate"]


@admin.register(EstimateBillTempTemp)
class EstimateBillTempTempAdmin(admin.ModelAdmin):
    list_display = ["uhid", "services", "services_rate"]


@admin.register(PatientBarCodeLive)
class PatientBarCodeLiveAdmin(admin.ModelAdmin):
    list_display = ["uhid", "barcode"]


@admin.register(PatientBarCodeTemp)
class PatientBarCodeTempAdmin(admin.ModelAdmin):
    list_display = ["uhid", "barcode"]


@admin.register(PatientVisitMainsLive)
class PatientVisitMainsLiveAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "visit_date_time",
        "visit_id",
        "visit_type",
        "description",
        "billing_group",
        "insurance_name",
        "doctor",
        "clinical_department",
        "visit_status",
    ]


@admin.register(PatientVisitMainsTemp)
class PatientVisitMainsTempAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "visit_date_time",
        "visit_id",
        "visit_type",
        "description",
        "billing_group",
        "insurance_name",
        "doctor",
        "clinical_department",
        "visit_status",
    ]


@admin.register(OpdBillingMainLive)
class OpdBillingMainLiveAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "bill_no",
        "bill_date_time",
        "temp_bill_no",
        "service_charge",
        "quantity",
        "discount",
        "payable_amount",
        "net_amount",
        "paid_amount",
        "outstanding_amount",
        "payment_mode",
        "bill_status",
        "payment_status",
        "checklist_status",
        "claim_status",
        "claim_amt",
        "lou_no",
        "claim_no",
        "batch_no",
        "paid_claim_amt",
        "insurance_amt",
    ]


@admin.register(OpdBillingMainTemp)
class OpdBillingMainTempAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "bill_no",
        "bill_date_time",
        "temp_bill_no",
        "service_charge",
        "quantity",
        "discount",
        "payable_amount",
        "net_amount",
        "paid_amount",
        "outstanding_amount",
        "payment_mode",
        "bill_status",
        "payment_status",
        "checklist_status",
        "claim_status",
        "claim_amt",
        "lou_no",
        "claim_no",
        "batch_no",
        "paid_claim_amt",
        "insurance_amt",
    ]


@admin.register(OpdBillingTemperLive)
class OpdBillingTemperLiveAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "visit_no",
        "service_name",
        "service_charge",
        "quantity",
        "discount",
        "net_ammount",
        "total_amount",
        "receive_amount",
        "bill_status",
        "order_id",
        "requisition_id",
    ]


@admin.register(OpdBillingTemperTemp)
class OpdBillingTemperTempAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "visit_no",
        "service_name",
        "service_charge",
        "quantity",
        "discount",
        "net_ammount",
        "total_amount",
        "receive_amount",
        "bill_status",
        "order_id",
        "requisition_id",
    ]


@admin.register(PatientFeedbackLive)
class PatientFeedbackLiveAdmin(admin.ModelAdmin):
    list_display = [
        "feedback_id",
        "datetime",
        "uhid",
        "visit_id",
        "facility",
        "state_on_condition",
        "doctor_knowledge",
        "doctor_kindness",
        "nurse_patience",
        "nurse_knowledge",
        "waiting_time",
        "hygiene",
        "improve_service",
    ]


@admin.register(PatientFeedbackTemp)
class PatientFeedbackTempAdmin(admin.ModelAdmin):
    list_display = [
        "feedback_id",
        "datetime",
        "uhid",
        "visit_id",
        "facility",
        "state_on_condition",
        "doctor_knowledge",
        "doctor_kindness",
        "nurse_patience",
        "nurse_knowledge",
        "waiting_time",
        "hygiene",
        "improve_service",
    ]


@admin.register(CancelBillRemarkLive)
class CancelBillRemarkLiveAdmin(admin.ModelAdmin):
    list_display = ["bill_no", "reason", "comment", "status"]


@admin.register(CancelBillRemarkTemp)
class CancelBillRemarkTempAdmin(admin.ModelAdmin):
    list_display = ["bill_no", "reason", "comment", "status"]


@admin.register(OPDBillDiscountRemarkLive)
class OPDBillDiscountRemarkLiveAdmin(admin.ModelAdmin):
    list_display = ["bill_no", "reason", "comment", "status"]


@admin.register(OPDBillDiscountRemarkTemp)
class OPDBillDiscountRemarkTempAdmin(admin.ModelAdmin):
    list_display = ["bill_no", "reason", "comment", "status"]


@admin.register(OpdBillingSubLive)
class OpdBillingSubLiveAdmin(admin.ModelAdmin):
    list_display = [
        "bill_no",
        "bill_date_time",
        "service_name",
        "service_charge",
        "quantity",
        "discount",
        "payable_amount",
        "net_amount",
        "paid_amount",
        "outstanding_amount",
        "order_id",
        "requisition_id",
    ]


@admin.register(OpdBillingSubTemp)
class OpdBillingSubTempAdmin(admin.ModelAdmin):
    list_display = [
        "bill_no",
        "bill_date_time",
        "service_name",
        "service_charge",
        "quantity",
        "discount",
        "payable_amount",
        "net_amount",
        "paid_amount",
        "outstanding_amount",
        "order_id",
        "requisition_id",
    ]


@admin.register(OpdPaymentLive)
class OpdPaymentLiveAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "visit_no",
        "bill_no",
        "date_time",
        "mode_type",
        "net_amount",
        "paid_amount",
        "outstanding_amount",
        "bank_no",
        "card_no",
        "paid_by",
        "ref_number",
        "card_holder_name",
        "receipt_no",
        "payment_type",
        "receiving_bank_name",
    ]


@admin.register(OpdPaymentTemp)
class OpdPaymentTempAdmin(admin.ModelAdmin):
    list_display = [
        "uhid",
        "visit_no",
        "bill_no",
        "date_time",
        "mode_type",
        "net_amount",
        "paid_amount",
        "outstanding_amount",
        "bank_no",
        "card_no",
        "paid_by",
        "ref_number",
        "card_holder_name",
        "receipt_no",
        "payment_type",
        "receiving_bank_name",
    ]


admin.site.register(Triage)

admin.site.register(VisitDiagnosis)
admin.site.register(ICD10Master)
