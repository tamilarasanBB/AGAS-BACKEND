from django.urls import path,include
from .api_views import *

urlpatterns = [
     path('insurance-checklist/',InsuranceCheckListMasterListCreateView.as_view(),name='insurance_checklist_list_create',),
     path('insurance-checklist/<str:code>/',InsuranceCheckListMasterRetrieveUpdateDestroyView.as_view(),name='insurance_checklist_rud',),

    path('opd-billing/checklist/pending/',OpdPendingChecklistListView.as_view(),name='opd-billing-checklist-pending'),
        path(
        "opd-billing/checklist/details/<str:code>/",
        OpdChecklistDetailAPIView.as_view(),
        name="opd_billing_checklist_details"
    ),

    path("opd-billing/checklist/save/",OpdChecklistSaveAPIView.as_view(),name="opd_billing_checklist_save"),
# path(
#     "mail-templates/",
#     InsuranceMailTemplateListAPIView.as_view(),
#     name="insurance_mail_template_list_api"
# ),

    path("insurance/mail-template/list/", InsuranceMailTemplateListAPIView.as_view()),
    path("insurance/mail-template/create/", InsuranceMailTemplateCreateAPIView.as_view()),
    path("insurance/mail-template/view/<str:code>/", InsuranceMailTemplateDetailAPIView.as_view()),
    path("insurance/mail-template/send/<str:code>/", InsuranceMailTemplateSendAPIView.as_view()),



    path("opd-billing/checklisted/", OpdChecklistedBillsAPIView.as_view(), name="opd_billing_checklisted"),
    path("opd-billing/acknowledge/<str:bill_code>/", OpdAcknowledgeDetailAPIView.as_view(), name="opd_billing_ack_details"),
    path("opd-billing/query/<str:bill_code>/", OpdQueryDetailAPIView.as_view(), name="opd_billing_query_details"),
    path("opd-billing/query/save/get/", OpdQueryGETSaveAPIView.as_view(), name="opd_billing_query_save_get"),
    path("opd-billing/documents/<str:bill_code>/", OpdChecklistDocumentsAPIView.as_view(), name="opd_billing_documents"),

    path('save-opd-acknowledge/', OpdAcknowledgeSaveGGetAPIView.as_view(), name='save_opd_acknowledge'),
    # path("opd-billing/query/save/", OpdQuerySaveAPIView.as_view(), name="opd_billing_query_save"),
    # path("opd-billing/acknowledge/save/", OpdAcknowledgeSaveAPIView.as_view(), name="opd_billing_ack_save"),
    
    # path("opd-billing/query/resolve/", OpdQueryResolveAPIView.as_view(), name="opd_query_resolve_api"),
    # path("opd-billing/inprocess/", OpdClaimInProcessAPIView.as_view(), name="opd_claim_inprocess_api"),
    # path("opd-billing/settlement/", OpdClaimSettlementAPIView.as_view(), name="opd_claim_settlement_api"),

    path("opd-billing/query/resolve/", OpdQueryResolveAPIView.as_view(), name="opd_query_resolve"),
path("opd-billing/inprocess/", OpdClaimInProcessAPIView.as_view(), name="opd_inprocess"),
path("opd-billing/settlement/", OpdClaimSettlementAPIView.as_view(), name="opd_settlement"),
path("opd-billing/checklist/save/", OpdChecklistChildSaveAPIView.as_view(), name="opd_checklist_save"),



# ashwin
    
#     # OPD lists + submit
#     path('opd-billing/checklist/pending/', OpdPendingChecklistListView.as_view(), name='opd-billing-checklist-pending'),
#     path('opd-billing/checklist/submit/', OpdChecklistSubmitView.as_view(), name='opd-billing-checklist-submit'),

#     # IPD lists + submit
#     path('ipd-billing/checklist/pending/', IpdPendingChecklistListView.as_view(), name='ipd-billing-checklist-pending'),
#     path('ipd-billing/checklist/submit/',  IpdChecklistSubmitView.as_view(), name='ipd-billing-checklist-submit'),
 ]
