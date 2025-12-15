from django.urls import path, include
from .views import *

from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r"icd11", ICD11ViewSet, basename="icd11")




urlpatterns = [
    path("", include(router.urls)),
    path("icd11/<int:icd11_id>/hospital-config/",ICD11HospitalConfigAPI.as_view(),name="icd11_hospital_config_api",),
    path("hospital-config/list/",ICD11HospitalConfigListAPI.as_view(),name="icd11_hospital_config_list_api",),
    path("icd11/<int:icd11_id>/lab-map/",ICD11LabMapAPI.as_view(),name="icd11_lab_map_api",),
    path("service-tests/",ServiceTestLiveListAPI.as_view(),name="service_test_live_list_api",),
    path("icd11/<int:icd11_id>/lab-map/<int:map_id>/",ICD11LabMapDetailAPI.as_view(),name="icd11_lab_map_detail_api",),
    path("service-test-maps/",ServiceTestMapListAPI.as_view(),name="service_test_map_list_api",),
    path("service-test-maps/<str:lab_code>/",ServiceTestICD11MapAPI.as_view(),name="service_test_icd11_map_api",),
    path("icd11/<int:icd11_id>/service-map/",ICD11ServiceMapAPI.as_view(),name="icd11_service_map_api",),
    path("icd11/<int:icd11_id>/service-map/<int:map_id>/",ICD11ServiceMapDetailAPI.as_view(),name="icd11_service_map_detail_api",),
    path("services/",ServiceMasterLiveListAPI.as_view(),name="service_master_live_list_api",),
    path("service-icd-maps/",ServiceICDMapListAPI.as_view(),name="service_icd_map_list_api",),
    path("service-icd-maps/<str:service_code>/",ServiceICDMapDetailAPI.as_view(),name="service_icd_map_detail_api",),
    path("api/icd11/diagnoses/",ICD11DiagnosisListView.as_view(),name="icd11-diagnosis-list",),
    path("visit-billset/", VisitICD11BillSetView.as_view(), name="visit_icd11_billset_api"),
     path("opd-billing-temp/bills/", OpdTempBillListAPIView.as_view(), name="opd_billing_temp_bills_api"),
    
    ]
