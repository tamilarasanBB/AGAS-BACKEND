from django.urls import path,include
from django.urls import path
from .master_api import *       
from .services_difination import *       
from .ipd_master import *    
from .tariff1 import *   

urlpatterns = [   
  	path("basicinfo/", BasicInfoListCreateView.as_view(), name="basicinfo-create"),
	path("basicinfo/<pk>/", BasicInfoRetrieveUpdateDestroyView.as_view(), name="basicinfo-update"),
	# path("bedchargelive/", BedChargeLiveListCreateView.as_view(), name="bedchargelive-create"),
	# path("bedchargelive/<pk>/", BedChargeLiveRetrieveUpdateDestroyView.as_view(), name="bedchargelive-update"),
	path("billinggrouplive/", BillingGroupLiveListCreateView.as_view(), name="billinggrouplive-create"),
	path("billinggrouplive/<pk>/", BillingGroupLiveRetrieveUpdateDestroyView.as_view(), name="billinggrouplive-update"),
	path("bloodmasterlive/", BloodMasterLiveListCreateView.as_view(), name="bloodmasterlive-create"),
	path("bloodmasterlive/<pk>/", BloodMasterLiveRetrieveUpdateDestroyView.as_view(), name="bloodmasterlive-update"),

	
	
	path("diettypemasterlive/", DietTypeMasterLiveListCreateView.as_view(), name="diettypemasterlive-create"),

	# path("copaymasterlive/", CoPayMasterLiveListCreateView.as_view(), name="copaymasterlive-create"),
	# path("copaymasterlive/<pk>/", CoPayMasterLiveRetrieveUpdateDestroyView.as_view(), name="copaymasterlive-update"),
	path("countrymasterlive/", CountryMasterLiveListCreateView.as_view(), name="countrymasterlive-create"),
	path("countrymasterlive/<pk>/", CountryMasterLiveRetrieveUpdateDestroyView.as_view(), name="countrymasterlive-update"),
	# path("designationlive/", DesignationLiveListCreateView.as_view(), name="designationlive-create"),
	# path("designationlive/<pk>/", DesignationLiveRetrieveUpdateDestroyView.as_view(), name="designationlive-update"),
	# path("diettypemasterlive/", DietTypeMasterLiveListCreateView.as_view(), name="diettypemasterlive-create"),

	path("diettypemasterlive/<pk>/", DietTypeMasterLiveRetrieveUpdateDestroyView.as_view(), name="diettypemasterlive-update"),
	
	path("groupmasterlive/", GroupMasterLiveListCreateView.as_view(), name="groupmasterlive-create"),
	path("groupmasterlive/<pk>/", GroupMasterLiveRetrieveUpdateDestroyView.as_view(), name="groupmasterlive-update"),
	path("inventoryitemmasterlive/", InventoryItemMasterLiveListCreateView.as_view(), name="inventoryitemmasterlive-create"),
	path("inventoryitemmasterlive/<pk>/", InventoryItemMasterLiveRetrieveUpdateDestroyView.as_view(), name="inventoryitemmasterlive-update"),
	path("lifestyle/", LifestyleListCreateView.as_view(), name="lifestyle-create"),
	path("lifestyle/<pk>/", LifestyleRetrieveUpdateDestroyView.as_view(), name="lifestyle-update"),

	path("machinenamelive/", MachineNameLiveListCreateView.as_view(), name="machinenamelive-create"),
	path("machinenamelive/<pk>/", MachineNameLiveRetrieveUpdateDestroyView.as_view(), name="machinenamelive-update"),
	path("medicalhistory/", MedicalHistoryListCreateView.as_view(), name="medicalhistory-create"),
	path("medicalhistory/<pk>/", MedicalHistoryRetrieveUpdateDestroyView.as_view(), name="medicalhistory-update"),
	path("otmasterlive/", OTMasterLiveListCreateView.as_view(), name="otmasterlive-create"),
	path("otmasterlive/<pk>/", OTMasterLiveRetrieveUpdateDestroyView.as_view(), name="otmasterlive-update"),
	path("womenhealthscreening/", WomenHealthScreeningListCreateView.as_view(), name="womenhealthscreening-create"),
	path("womenhealthscreening/<pk>/", WomenHealthScreeningRetrieveUpdateDestroyView.as_view(), name="womenhealthscreening-update"),
	
	path("reproductivehistory/", ReproductiveHistoryListCreateView.as_view(), name="reproductivehistory-create"),
	path("reproductivehistory/<pk>/", ReproductiveHistoryRetrieveUpdateDestroyView.as_view(), name="reproductivehistory-update"),
	path("schedulemasterlive/", ScheduleMasterLiveListCreateView.as_view(), name="schedulemasterlive-create"),
	path("schedulemasterlive/<pk>/", ScheduleMasterLiveRetrieveUpdateDestroyView.as_view(), name="schedulemasterlive-update"),
	path("screeningsymptom/", ScreeningSymptomListCreateView.as_view(), name="screeningsymptom-create"),
	path("screeningsymptom/<pk>/", ScreeningSymptomRetrieveUpdateDestroyView.as_view(), name="screeningsymptom-update"),
	
	
	path("socialfactors/", SocialFactorsListCreateView.as_view(), name="socialfactors-create"),
	path("socialfactors/<pk>/", SocialFactorsRetrieveUpdateDestroyView.as_view(), name="socialfactors-update"),
	path("symptom/", SymptomListCreateView.as_view(), name="symptom-create"),
	path("symptom/<pk>/", SymptomRetrieveUpdateDestroyView.as_view(), name="symptom-update"),
	path("tariffmasterlive/", TariffMasterLiveListCreateView.as_view(), name="tariffmasterlive-create"),
 
 
	path("tariffmasterlive1/", TariffMasterLiveListCreateView1.as_view(), name="tariffmasterlive-create1"),
 
 
	path("tariffmasterlive/<pk>/", TariffMasterLiveRetrieveUpdateDestroyView.as_view(), name="tariffmasterlive-update"),
	path("titlemasterlive/", TitleMasterLiveListCreateView.as_view(), name="titlemasterlive-create"),
	path("titlemasterlive/<pk>/", TitleMasterLiveRetrieveUpdateDestroyView.as_view(), name="titlemasterlive-update"),
    path("ancvisit/", ANCVisitListCreateView.as_view(), name="ancvisit-create"),
	path("ancvisit/<pk>/", ANCVisitRetrieveUpdateDestroyView.as_view(), name="ancvisit-update"),
  	path("dangersign/", DangerSignListCreateView.as_view(), name="dangersign-create"),
	path("dangersign/<pk>/", DangerSignRetrieveUpdateDestroyView.as_view(), name="dangersign-update"),
  	path("labtest/", LabTestListCreateView.as_view(), name="labtest-create"),
	path("labtest/<pk>/", LabTestRetrieveUpdateDestroyView.as_view(), name="labtest-update"),
  	path("educationtopic/", EducationTopicListCreateView.as_view(), name="educationtopic-create"),
	path("educationtopic/<pk>/", EducationTopicRetrieveUpdateDestroyView.as_view(), name="educationtopic-update"),
#================ IPD/OPD PACKAGE & SERVICE MASTER DEFINITION (MANTU) ===========================
	path("ipdpackagemaster/", IpdPackageMasterCreateView.as_view(), name="ipdpackagemaster-create"),
	path("ipdpackagemaster/<pk>/", IpdPackageMasterLiveRetrieveUpdateDestroyView.as_view(), name="ipdpackagemaster-update"),
 	path("ipdpackagetemp/", IpdPackageTempCreateView.as_view(), name="ipdpackagetemp-create"),
	path("ipdpackagetemp/<pk>/", IpdPackageTempLiveRetrieveUpdateDestroyView.as_view(), name="ipdpackagetemp-update"),
  	path("ipdpackagemain/", IpdPackageMainCreateView.as_view(), name="ipdpackagemain-create"),
	path("ipdpackagemain/<pk>/", IpdPackageMainLiveRetrieveUpdateDestroyView.as_view(), name="ipdpackagemain-update"),
   	path("ipdpackagesub/", IpdPackageSubCreateView.as_view(), name="ipdpackagesub-create"),
	path("ipdpackagesub/<pk>/", IpdPackageSubLiveRetrieveUpdateDestroyView.as_view(), name="ipdpackagesub-update"),
   	

   	# path("servicerange/", ServiceRangeCreateView.as_view(), name="servicerange-create"),
	# path("servicerange/<pk>/", ServiceRangeLiveRetrieveUpdateDestroyView.as_view(), name="servicerange-update"),
   	

   	# path("servicerange/", ServiceRangeCreateView.as_view(), name="servicerange-create"),
	# path("servicerange/<code>/", ServiceRangeLiveRetrieveUpdateDestroyView.as_view(), name="servicerange-update"),
   	path("profilemaster/", ProfileMasterCreateView.as_view(), name="profilemaster-create"),
	path("profilemaster/<pk>/", ProfileMasterRetrieveUpdateDestroyView.as_view(), name="profilemaster-update"),

    
	path("profileserviceview/<str:profile_id>/", ProfileServiceViewRetrieveUpdateDestroyView.as_view(), name="profileservice-view"),
    path("packagemaster/", PackageMasterCreateView.as_view(), name="packagemaster-create"),
	path("packagemaster/<pk>/", PackageMasterRetrieveUpdateDestroyView.as_view(), name="profileservice-view"),
    path("packageservicetemp/", OpdPackageServiceTempCreateView.as_view(), name="packageservicetemp-create"),
	path("packageservicetemp/<pk>/", OpdPackageServiceTempRetrieveUpdateDestroyView.as_view(), name="packageservicetemp-update"),
	path("packageservicetempview/<str:package_id>/", PackageServiceTempViewRetrieveUpdateDestroyView.as_view(), name="packageservicetempview-view"),
    
    path("servicechargemaster/", ServiceChargeMasterCreateView.as_view(), name="servicechargemaster-create"),
	path("servicechargemaster/<pk>/", ServiceChargeMasterRetrieveUpdateDestroyView.as_view(), name="servicechargemaster-update"),
	path("servicechargemasterview/<str:tariff_id>/", ServiceChargeMasterViewRetrieveUpdateDestroyView.as_view(), name="servicechargemaster-view"),
#================ IPD MASTER DEFINITION (MANTU) ===========================
    path("wingmaster/", WingMasterLiveCreateView.as_view(), name="wingmaster-create"),
	path("wingmaster/<str:code>/", WingMasterLiveRetrieveUpdateDestroyView.as_view(), name="wingmaster-update"),
    path("floormaster/", FloorMasterCreateView.as_view(), name="floormaster-create"),
	path("floormaster/<str:code>/", FloorMasterLiveRetrieveUpdateDestroyView.as_view(), name="floormaster-update"),
    path("roommaster/", RoomMasterCreateView.as_view(), name="roommaster-create"),
	path("roommaster/<str:code>/", RoomMasterLiveRetrieveUpdateDestroyView.as_view(), name="roommaster-update"),
    path("admission-ward-categories/", AdmissionWardCateCreateView.as_view(), name="admission-ward-categories-create"),
	path("admission-ward-categories/<pk>/", AdmissionWardCateLiveRetrieveUpdateDestroyView.as_view(), name="admission-ward-categories-update"),
    path("bed-master/", BedMasterCateCreateView.as_view(), name="bed-master-create"),
	path("bed-master/<pk>/", BedMasterLiveRetrieveUpdateDestroyView.as_view(), name="bed-master-update"),
    #  path("corporate-master/", CorporateMasterCreateView.as_view(), name="corporate-master-create"),
	# path("corporate-master/<pk>/", CorporateMasterRetrieveUpdateDesDestroyeView.as_view(), name="corporate-master-update"),
     path('medical-info/<int:pk>/', MedicalInformationRetrieveUpdateDestroyView.as_view(), name='medical-info-detail'),
    path('medical-info/', MedicalInformationListCreateView.as_view(), name='medical-info-list-create'),
    path('relations/', RelationMasterLiveListCreateView.as_view(), name='relation-list-create'),
    path('relations/<str:pk>/', RelationMasterLiveRetrieveUpdateDestroyView.as_view(), name='relation-detail'),

    # 18/09/tamilsai
	
	path("servicedepartmentlive/", ServiceDepartmentLiveListCreateView.as_view(), name="servicedepartmentlive-create"),
	path("servicedepartmentlive/<str:code>/", ServiceDepartmentLiveRetrieveUpdateDestroyView.as_view(), name="servicedepartmentlive-update"),
 
	path("servicesubdepartmentlive/", ServiceSubDepartmentLiveListCreateView.as_view(), name="servicesubdepartmentlive-create"),
	path("servicesubdepartmentlive/<str:code>/", ServiceSubDepartmentLiveRetrieveUpdateDestroyView.as_view(), name="servicesubdepartmentlive-update"),
 
	path("wardtype/", WardTypeListCreateView.as_view(), name="wardtype-create"),
	path("wardtype/<str:code>/", WardTypeRetrieveUpdateDestroyView.as_view(), name="wardtype-update"),
 
	path("wardcategory/", WardCategoryListCreateView.as_view(), name="wardcategory-create"),
	path("wardcategory/<str:code>/", WardCategoryRetrieveUpdateDestroyView.as_view(), name="wardcategory-update"),
 
	path("designationlive/", DesignationLiveListCreateView.as_view(), name="designationlive-create"),
	path("designationlive/<str:code>/", DesignationLiveRetrieveUpdateDestroyView.as_view(), name="designationlive-update"),
 
	# path("paymentmodelive/", PaymentModeLiveListCreateView.as_view(), name="paymentmodelive-create"),
	# path("paymentmodelive/<str:code>/", PaymentModeLiveRetrieveUpdateDestroyView.as_view(), name="paymentmodelive-update"),
 
	# path("bankmaster/", BankMasterListCreateView.as_view(), name="bankmaster-create"),
	# path("bankmaster/<str:code>/", BankMasterRetrieveUpdateDestroyView.as_view(), name="bankmaster-update"),
 
	# path("diagnosismaster/", DiagnosisMasterListCreateView.as_view(), name="diagnosismaster-create"),
	# path("diagnosismaster/<str:code>/", DiagnosisMasterRetrieveUpdateDestroyView.as_view(), name="diagnosismaster-update"),
 
	# path("insdocument/", InsDocumentListCreateView.as_view(), name="insdocument-create"),
	# path("insdocument/<str:code>/", InsDocumentRetrieveUpdateDestroyView.as_view(), name="insdocument-update"),

	# path("referredbymaster/", ReferredByMasterListCreateView.as_view(), name="referredbymaster-create"),
	# path("referredbymaster/<str:code>/", ReferredByMasterRetrieveUpdateDestroyView.as_view(), name="referredbymaster-update"),
 
	# path("patienttypemaster/", PatientTypeMasterListCreateView.as_view(), name="patienttypemaster-create"),
	# path("patienttypemaster/<str:code>/", PatientTypeMasterRetrieveUpdateDestroyView.as_view(), name="patienttypemaster-update"),
 
	# path("tpamaster/", TPAMasterListCreateView.as_view(), name="tpamaster-create"),
	# path("tpamaster/<str:code>/", TPAMasterRetrieveUpdateDestroyView.as_view(), name="tpamaster-update"),
 
	path("copaymasterlive/", CoPayMasterLiveListCreateView.as_view(), name="copaymasterlive-create"),
	path("copaymasterlive/<str:code>/", CoPayMasterLiveRetrieveUpdateDestroyView.as_view(), name="copaymasterlive-update"),
 
	path("servicemaster/", ServiceMasterCreateView.as_view(), name="servicemaster-create"),
	path("servicemaster/<str:code>/", ServiceMasterLiveRetrieveUpdateDestroyView.as_view(), name="servicemaster-update"),
	path("servicemastercode/<str:code>/", ServiceMasterLiveRetrieveUpdateDestroyViewforcode.as_view(), name="servicemaster-code"),
 
	path("nursingstationcounter/", NursingStationCounterListCreateView.as_view(), name="nursingstationcounter-create"),
	path("nursingstationcounter/<str:code>/", NursingStationCounterRetrieveUpdateDestroyView.as_view(), name="nursingstationcounter-update"),
 
	# path("departmentmaster/", DepartmentMasterListCreateView.as_view(), name="departmentmaster-create"),
	# path("departmentmaster/<pk>/", DepartmentMasterRetrieveUpdateDestroyView.as_view(), name="departmentmaster-update"),
 


path("servicesubdepartmentlive/", ServiceSubDepartmentLiveListCreateView.as_view(), name="servicesubdepartmentlive-create"),
path("servicesubdepartmentlive/<str:code>/", ServiceSubDepartmentLiveRetrieveUpdateDestroyView.as_view(), name="servicesubdepartmentlive-update"),

path("wardtype/", WardTypeListCreateView.as_view(), name="wardtype-create"),
path("wardtype/<str:code>/", WardTypeRetrieveUpdateDestroyView.as_view(), name="wardtype-update"),

path("wardcategory/", WardCategoryListCreateView.as_view(), name="wardcategory-create"),
path("wardcategory/<str:code>/", WardCategoryRetrieveUpdateDestroyView.as_view(), name="wardcategory-update"),

path("designationlive/", DesignationLiveListCreateView.as_view(), name="designationlive-create"),
path("designationlive/<str:code>/", DesignationLiveRetrieveUpdateDestroyView.as_view(), name="designationlive-update"),


path("bankmaster/", BankMasterListCreateView.as_view(), name="bankmaster-create"),
path("bankmaster/<str:code>/", BankMasterRetrieveUpdateDestroyView.as_view(), name="bankmaster-update"),

path("diagnosismaster/", DiagnosisMasterListCreateView.as_view(), name="diagnosismaster-create"),
path("diagnosismaster/<str:code>/", DiagnosisMasterRetrieveUpdateDestroyView.as_view(), name="diagnosismaster-update"),

path("insdocument/", InsDocumentListCreateView.as_view(), name="insdocument-create"),
path("insdocument/<str:code>/", InsDocumentRetrieveUpdateDestroyView.as_view(), name="insdocument-update"),

path("referredbymaster/", ReferredByMasterListCreateView.as_view(), name="referredbymaster-create"),
path("referredbymaster/<str:code>/", ReferredByMasterRetrieveUpdateDestroyView.as_view(), name="referredbymaster-update"),

path("patienttypemaster/", PatientTypeMasterListCreateView.as_view(), name="patienttypemaster-create"),
path("patienttypemaster/<str:code>/", PatientTypeMasterRetrieveUpdateDestroyView.as_view(), name="patienttypemaster-update"),

path("tpamaster/", TPAMasterListCreateView.as_view(), name="tpamaster-create"),
path("tpamaster/<str:code>/", TPAMasterRetrieveUpdateDestroyView.as_view(), name="tpamaster-update"),

path("copaymasterlive/", CoPayMasterLiveListCreateView.as_view(), name="copaymasterlive-create"),
path("copaymasterlive/<str:code>/", CoPayMasterLiveRetrieveUpdateDestroyView.as_view(), name="copaymasterlive-update"),


path("nursingstationcounter/", NursingStationCounterListCreateView.as_view(), name="nursingstationcounter-create"),
path("nursingstationcounter/<str:code>/", NursingStationCounterRetrieveUpdateDestroyView.as_view(), name="nursingstationcounter-update"),

# path("departmentmaster/", DepartmentMasterListCreateView.as_view(), name="departmentmaster-create"),
# path("departmentmaster/<pk>/", DepartmentMasterRetrieveUpdateDestroyView.as_view(), name="departmentmaster-update"),

path("clinicaldepartment/", ClinicalDepartmentListCreateView.as_view(), name="clinicaldepartment-create"),
path("clinicaldepartment/<str:code>/", ClinicalDepartmentRetrieveUpdateDestroyView.as_view(), name="clinicaldepartment-update"),

path("clinicaldepartment11/", ClinicalDepartmentListCreateView11.as_view(), name="clinicaldepartment11-create"),



# 22/09/tamilsai

path("ipdpackagemaster/", IpdPackageMasterListCreateView.as_view(), name="ipdpackagemaster-create"),
path("ipdpackagemaster/<str:code>/", IpdPackageMasterRetrieveUpdateDestroyView.as_view(), name="ipdpackagemaster-update"),


path("admissionwardtype/", AdmissionWardTypeListCreateView.as_view(), name="admissionwardtype-create"),
path("admissionwardtype/<str:code>/", AdmissionWardTypeRetrieveUpdateDestroyView.as_view(), name="admissionwardtype-update"),

path("admissionwardcate/", AdmissionWardCategoryListCreateView.as_view(), name="admissionwardcate-create"),
path("admissionwardcate/<str:code>/", AdmissionWardCategoryRetrieveUpdateDestroyView.as_view(), name="admissionwardcate-update"),

path("opdpackagemaster/", OpdPackageMasterListCreateView.as_view(), name="opdpackagemaster-create"),
path("opdpackagemaster/<str:code>/", OpdPackageMasterRetrieveUpdateDestroyView.as_view(), name="opdpackagemaster-update"),

path("radiologytemplatemaster/", RadiologyTemplateMasterListCreateView.as_view(), name="radiologytemplatemaster-create"),
path("radiologytemplatemaster/<str:code>/", RadiologyTemplateMasterRetrieveUpdateDestroyView.as_view(), name="radiologytemplatemaster-update"),

path("labtemplatemaster/", LabTemplateMasterListCreateView.as_view(), name="labtemplatemaster-create"),
path("labtemplatemaster/<str:code>/", LabTemplateMasterRetrieveUpdateDestroyView.as_view(), name="labtemplatemaster-update"),
	
path("profilemaster/", ProfileMasterCreateView.as_view(), name="profilemaster-create"),
path("profilemaster/<str:code>/", ProfileMasterRetrieveUpdateDestroyView.as_view(), name="profilemaster-update"),


path("packageservice/", OpdPackageServiceCreateView.as_view(), name="packageservice-create"),
path("packageservice/<str:code>/", OpdPackageServiceRetrieveUpdateDestroyView.as_view(), name="packageservice-update"),
path("packageserviceview/<str:package_id>/", PackageServiceViewRetrieveUpdateDestroyView.as_view(), name="packageserviceview-view"),

path("profileservice/", ProfileServiceCreateView.as_view(), name="profileservice-create"),
path("profileservice/<str:code>/", ProfileServiceRetrieveUpdateDestroyView.as_view(), name="profileservice-update"),

path("visittypemaster/", VisitTypeMasterListCreateView.as_view(), name="visittypemaster-create"),
path("visittypemaster/<str:code>/", VisitTypeMasterRetrieveUpdateDestroyView.as_view(), name="visittypemaster-update"),

path('cannulationnurse/', CannulationNurseListCreateView.as_view(), name='cannulationnurse-list-create'),
path('cannulationnurse/<str:code>/', CannulationNurseRetrieveUpdateDestroyView.as_view(), name='cannulationnurse-detail'),

path("dialysismembranemaster/", DialysisMembraneMasterListCreateView.as_view(), name="dialysismembranemaster-create"),
path("dialysismembranemaster/<str:code>/", DialysisMembraneMasterRetrieveUpdateDestroyView.as_view(), name="dialysismembranemaster-update"),

path("dialysisdaymaster/", DialysisDayMasterListCreateView.as_view(), name="dialysisdaymaster-create"),
path("dialysisdaymaster/<str:code>/", DialysisDayMasterRetrieveUpdateDestroyView.as_view(), name="dialysisdaymaster-update"),

path("accesssite/", AccessSiteListCreateView.as_view(), name="accesssite-create"),
path("accesssite/<pk>/", AccessSiteRetrieveUpdateDestroyView.as_view(), name="accesssite-update"),


path("temporaryaccessmaster/", TemporaryAccessMasterListCreateView.as_view(), name="temporaryaccessmaster-create"),
path("temporaryaccessmaster/<pk>/", TemporaryAccessMasterRetrieveUpdateDestroyView.as_view(), name="temporaryaccessmaster-update"),

path("isouf/", IsoUfListCreateView.as_view(), name="isouf-create"),
path("isouf/<pk>/", IsoUfRetrieveUpdateDestroyView.as_view(), name="isouf-update"),

path("dialysisduration/", DialysisDurationListCreateView.as_view(), name="dialysisduration-create"),
path("weeklyfrequency/", WeeklyFrequencyListCreateView.as_view(), name="weeklyfrequency-create"),
path("dialysatetype_list/", DialysateTypeList.as_view(), name="dialysatetype_list"),


#mani
path('icd10/', ICD10MasterListCreateView.as_view(), name='icd10-list-create'),
path('icd10/<str:pk>/', ICD10MasterRetrieveUpdateDestroyView.as_view(), name='icd10-detail'),
path('visit-diagnosis-report/', VisitDiagnosisReportView.as_view(), name='visit-diagnosis-report'),
path('visitdiagnosis/', VisitDiagnosisListCreateView.as_view(), name='visitdiagnosis-list-create'),
path('visitdiagnosis/<int:pk>/', VisitDiagnosisDetailView.as_view(), name='visitdiagnosis-detail'),
path('visit/patient-info/', VisitPatientInfoView.as_view(), name='visit-patient-info'),
path('create-billing/', CreateBillingView.as_view(), name='create-billing'),
path('calculate-insurance/', CalculateInsuranceView.as_view(), name='calculate-insurance'),


path("insurancescheme/", InsuranceSchemeMasterListCreateView.as_view(), name="insurancescheme-list-create"),

# path("insurancescheme/<str:code>/", InsuranceSchemeMasterRetrieveUpdateDestroyView.as_view(), name="insurancescheme-retrieve-update-destroy"),

path("insurancescheme/<str:code>/", InsuranceSchemeMasterRetrieveUpdateDestroyView.as_view(), name="insurancescheme-retrieve-update-destroy"),
  path('opd-billing-temper/', OpdBillingTemperLiveListCreateView.as_view(), name='opd_billing_temper_list_create'),
    path('opd-billing-temper/<str:code>/', OpdBillingTemperLiveDetailView.as_view(), name='opd_billing_temper_detail'),
path('opd-billing-main/', OpdBillingCreateAPIView.as_view(), name='opd-billing-main'),
path('api/reports/opd-billing/combined/', OpdBillingCombinedReportAPIView.as_view(), name='opd-billing-combined-report'),
 path('api/reports/corporate-statement/', CorporateStatementReportView.as_view(), name='corporate_statement_report'),
 
 
    path('api/discharge-medicine/<str:pk>/',DialysisDischargeMedicineRetrieveUpdateDestroyView.as_view(), name='discharge_medicine_rud_api'),
    path('api/discharge-medicinelist/<str:pk>/',DialysisDischargeMedicineDestroyView.as_view(), name='discharge_medicinelist'),
    path('api/discharge-medicines/',DialysisDischargeMedicineListCreateView.as_view(), name='list_discharge_medicines_api'),
    
    
    path('api/prescription/<str:pk>/', DialysisPrescriptionRetrieveUpdateDestroyView.as_view(), name='prescription_rud_api'),
    path('api/prescriptionlist/<str:pk>/', DialysisPrescriptionDestroyView.as_view(), name='prescription_list'),
    path('api/prescriptions/', DialysisPrescriptionListCreateView.as_view(), name='list_prescriptions_api'),
    
    path('api/post-discharge-med/<str:pk>/', PostDischargeMedicineRetrieveUpdateDestroyView.as_view(), name='post_discharge_med_rud_api'),
    path('api/post-discharge-medlist/<str:pk>/', PostDischargeMedicineRetrieveDestroyView.as_view(), name='post_discharge_med_rud_api'),
    path('api/post-discharge-meds/', PostDischargeMedicineListCreateView.as_view(), name='list_post_meds_api'),


 
 
 
]



