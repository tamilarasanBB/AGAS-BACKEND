from django.urls import path
from .master_api import *
from .master_api1 import *
from registration.api_views import *	
from .ashwin_api import *
from .tariff import *
from .tariff1 import *
from .exportfile import *

from .services_difination import * 


urlpatterns =[
    path("basicinfo/", BasicInfoListCreateView.as_view(), name="basicinfo-create"),
	path("basicinfo/<pk>/", BasicInfoRetrieveUpdateDestroyView.as_view(), name="basicinfo-update"),
	path("bloodmasterlive/", BloodMasterLiveListCreateView.as_view(), name="bloodmasterlive-create"),
	path("bloodmasterlive/<str:code>/", BloodMasterLiveRetrieveUpdateDestroyView.as_view(), name="bloodmasterlive-update"),
	
	path("countrymasterlive/", CountryMasterLiveListCreateView.as_view(), name="countrymasterlive-create"),
	path("countrymasterlive/<pk>/", CountryMasterLiveRetrieveUpdateDestroyView.as_view(), name="countrymasterlive-update"),
	path("diettypemasterlive/", DietTypeMasterLiveListCreateView.as_view(), name="diettypemasterlive-create"),
	path("diettypemasterlive/<pk>/", DietTypeMasterLiveRetrieveUpdateDestroyView.as_view(), name="diettypemasterlive-update"),
	
	
	path("gendermasterlive/", GenderMasterLiveListCreateView.as_view(), name="gendermasterlive-create"),
	path("gendermasterlive/<pk>/", GenderMasterLiveRetrieveUpdateDestroyView.as_view(), name="gendermasterlive-update"),

	path("groupmasterlive/", GroupMasterLiveListCreateView.as_view(), name="groupmasterlive-create"),
	path("groupmasterlive/<str:code>/", GroupMasterLiveRetrieveUpdateDestroyView.as_view(), name="groupmasterlive-update"),
 
	path("inventoryitemmasterlive/", InventoryItemMasterLiveListCreateView.as_view(), name="inventoryitemmasterlive-create"),
	path("inventoryitemmasterlive/<pk>/", InventoryItemMasterLiveRetrieveUpdateDestroyView.as_view(), name="inventoryitemmasterlive-update"),
 
	path("lifestyle/", LifestyleListCreateView.as_view(), name="lifestyle-create"),
	path("lifestyle/<pk>/", LifestyleRetrieveUpdateDestroyView.as_view(), name="lifestyle-update"),
	
 	path("locationmasterlive/", LocationMasterLiveListCreateView.as_view(), name="locationmasterlive-create"),
	path("locationmasterlive/<str:code>/", LocationMasterLiveRetrieveUpdateDestroyView.as_view(), name="locationmasterlive-update"),
	path("locationmasterlive1/", LocationMasterLiveListCreateView_appoinment.as_view(), name="locationmasterlive-create"),

 
 
 
 
	path("medicalhistory/", MedicalHistoryListCreateView.as_view(), name="medicalhistory-create"),
	path("medicalhistory/<pk>/", MedicalHistoryRetrieveUpdateDestroyView.as_view(), name="medicalhistory-update"),
	path("otmasterlive/", OTMasterLiveListCreateView.as_view(), name="otmasterlive-create"),
	path("otmasterlive/<pk>/", OTMasterLiveRetrieveUpdateDestroyView.as_view(), name="otmasterlive-update"),
	path("womenhealthscreening/", WomenHealthScreeningListCreateView.as_view(), name="womenhealthscreening-create"),
	path("womenhealthscreening/<pk>/", WomenHealthScreeningRetrieveUpdateDestroyView.as_view(), name="womenhealthscreening-update"),
	
	path("reproductivehistory/", ReproductiveHistoryListCreateView.as_view(), name="reproductivehistory-create"),
	path("reproductivehistory/<pk>/", ReproductiveHistoryRetrieveUpdateDestroyView.as_view(), name="reproductivehistory-update"),
	path("screeningsymptom/", ScreeningSymptomListCreateView.as_view(), name="screeningsymptom-create"),
	path("screeningsymptom/<pk>/", ScreeningSymptomRetrieveUpdateDestroyView.as_view(), name="screeningsymptom-update"),
	
	path("socialfactors/<pk>/", SocialFactorsRetrieveUpdateDestroyView.as_view(), name="socialfactors-update"),
	path("symptom/", SymptomListCreateView.as_view(), name="symptom-create"),
	path("symptom/<pk>/", SymptomRetrieveUpdateDestroyView.as_view(), name="symptom-update"),
	
	path("titlemasterlive/", TitleMasterLiveListCreateView.as_view(), name="titlemasterlive-create"),
	path("titlemasterlive/<pk>/", TitleMasterLiveRetrieveUpdateDestroyView.as_view(), name="titlemasterlive-update"),
        
        
    path("ancvisit/", ANCVisitListCreateView.as_view(), name="ancvisit-create"),
	path("ancvisit/<pk>/", ANCVisitRetrieveUpdateDestroyView.as_view(), name="ancvisit-update"),
    path("dangersign/", DangerSignListCreateView.as_view(), name="dangersign-create"),
	path("dangersign/<pk>/", DangerSignRetrieveUpdateDestroyView.as_view(), name="dangersign-update"),
       
    path("educationtopic/", EducationTopicListCreateView.as_view(), name="educationtopic-create"),
	path("educationtopic/<pk>/", EducationTopicRetrieveUpdateDestroyView.as_view(), name="educationtopic-update"),
	
 
 	path('labtestorders/', LabTestOrderLiveListCreateView.as_view(), name='lab_test_order_list_create'),
	path('labtestorders/<str:code>/', LabTestOrderLiveDetailView.as_view(), name='lab_test_order_detail'),
 
	path('lab-test-result/', LabTestResultView.as_view(), name='lab-test-result-post'),  # POST
    path('lab-test-result/<str:lab_order_code>/', LabTestResultView.as_view(), name='lab-test-result-put'),  # PUT
    
        
	# path('api/doctor_schedule/',DoctorScheduleViewSet.as_view(),name='doctor_schedule'),
    #     path("api/doctor-slots/<date>/", DoctorSlotSet.as_view(), name="doctor_slots"),
    #     path("api/doctor-unbooked-slots/<doctor_id>/<date>/<consultation_type>/", DoctorUnbookedSlotSet.as_view(), name="doctor_unbooked_slots"),
        
    path('lab-test-result_get/', LabTestResultView.as_view(), name='lab-test-result-list'),
      

	   # State
    path("statemasterlive/", StateMasterLiveListCreateView.as_view(), name="statemasterlive-listcreate"),
    path("statemasterlive1/<str:code>/", StateMasterLiveListView.as_view(), name="statemasterlive-listcreate1"),
    path("statemasterlive/<str:code>/", StateMasterLiveRetrieveUpdateDestroyView.as_view(), name="statemasterlive-rud"),

    # City
    path("citymasterlive/", CityMasterLiveListCreateView.as_view(), name="citymasterlive-listcreate"),
    path("citymasterlive1/<str:code>/", CityMasterLiveListView.as_view(), name="citymasterlive-listcreate"),
    
    
    path("wardcategory/<str:code>/", wardcategoryLiveListView.as_view(), name="wardmasterlive-listcreate"),
    path("bedmasterlive/<str:code>/", BedMasterLiveListView.as_view(), name="bedmasterlive-listcreate"),
    path("citymasterlive/<str:code>/", CityMasterLiveRetrieveUpdateDestroyView.as_view(), name="citymasterlive-rud"),
    
    path('generic-medicine/', GenericMedicineListCreateView.as_view(), name='generic-medicine-list-create'),
    path('generic-medicine/<code>/', GenericMedicineRetrieveUpdateDestroyView.as_view(), name='generic-medicine-detail'),

    # PrescriptionMedication
    path('prescription-medication/', PrescriptionMedicationListCreateView.as_view(), name='prescription-medication-list-create'),
    path('prescription-medication/<str:pk>/', PrescriptionMedicationRetrieveUpdateDestroyView.as_view(), name='prescription-medication-detail'),
    
    path('prescription-medicationlists/<str:pk>/', PrescriptionMedicationlistsListCreateView.as_view(), name='prescription-medicationlists-list-create'),
    path('prescription-patient/', PrescriptionMedicationPatientlistsListCreateView.as_view(), name='prescription-patient'),
    # path('prescription-medicationlists/<str:pk>/', PrescriptionMedicationlistsRetrieveUpdateDestroyView.as_view(), name='prescription-medicationlists-detail'),
    
    path('marital-status/', MaritalStatusMasterListCreateView.as_view(), name='maritalstatus-list-create'),
    path('marital-status/<str:code>/', MaritalStatusMasterRetrieveUpdateDestroyView.as_view(), name='maritalstatus-detail'),
    
    path("holidaymaster/", HolidayMasterListCreateView.as_view(), name="holidaymaster-create"),
	path("holidaymaster/<str:code>/", HolidayMasterRetrieveUpdateDestroyView.as_view(), name="holidaymaster-update"),
 
	path("districtmaster/", DistrictMasterListCreateView.as_view(), name="districtmaster-create"),
	path("districtmaster/<str:code>/", DistrictMasterRetrieveUpdateDestroyView.as_view(), name="districtmaster-update"),
 
	path('relations/', RelationMasterLiveListCreateView.as_view(), name='relation-list-create'),
    path('relations/<str:code>/', RelationMasterLiveRetrieveUpdateDestroyView.as_view(), name='relation-detail'),
    
    
    

# chandru
 	path('room_number_masters/', RoomNumberMasterListCreateView.as_view(), name='room_number_masters'),
    path('room_number_masters/<int:pk>/', RoomNumberMasterRetrieveUpdateDestroyView.as_view(), name='room_number_masters_ubdate'),
	path("appointments/", BookedAppointmentsListCreateAPIView.as_view(), name="booked_appointments_list_create"),
	path('time_taken/', TimeTakenListCreateAPIView.as_view(), name='timetaken_list_create'),
    path('time_taken_update/',TimeTakenRetrieveUpdateDeleteAPIView.as_view(), name='time_taken_detail'),
    path('prescription_list/',PrescriptionListCreateView.as_view(), name='prescription_list'),
    path('prescription_list_update/<str:code>/',PrescriptionRetrieveUpdateDestroyView.as_view(), name='prescription_list'),

     #MANII
    # path('api/doctor-schedules/', DoctorScheduleViewSet.as_view(), name='doctor-schedules'),
    # path('api/doctor-schedules/<str:schedule_id>/', DoctorScheduleDetailView.as_view(), name='doctor-schedule-detail'),
    # path('api/doctor-slots/<str:date>/', DoctorSlotsView.as_view(), name='doctor-slots'),
    # path('api/doctor-unbooked-slots/<str:doctor_id>/<str:date>/<str:consultation_type>/', DoctorUnbookedSlotsView.as_view(), name='doctor-unbooked-slots'),
    # path('api/doctor-schedule-range/', DoctorScheduleRangeView.as_view(), name='doctor-schedule-range'),
    
#MANII
    path("api/doctor-schedule/get-dates/", get_available_dates, name="get_available_dates"),
    path("api/doctor-schedule/select-date/", select_schedule_date, name="select_schedule_date"),
    path("api/doctor-schedule/generate-slots/", generate_slots, name="generate_slots"),
    path("api/doctor-schedule/save-slots/", save_selected_slots, name="save_selected_slots"),
 	path('api/doctor/<str:doctor_code>/schedule/', get_doctor_schedule, name='get_doctor_schedule'),
	 # /////////////////////////////////ashwin////////////////////////////
    path("labtest/", LabTestListCreateView.as_view(), name="labtest-create"),
	path("labtest/<pk>/", LabTestRetrieveUpdateDestroyView.as_view(), name="labtest-update"),
    path('samplemasterlive/', SampleMasterListCreateView.as_view(), name='samplemasterlive-list-create'),
    path('samplemasterlive/<str:code>/', SampleMasterRetrieveUpdateDestroyView.as_view(), name='samplemasterlive-detail'),
    path("volumemasterlive/", VolumeMasterLiveListCreateView.as_view(), name="volumemaster-create"),
	path("volumemasterlive/<str:code>/", VolumeMasterLiveRetrieveUpdateDestroyView.as_view(), name="volumemaster-update"),
	path("billinggrouptarifflink/", BillingGroupTariffLinkLiveListCreateView.as_view(), name="billinggrouptarifflink-create"),
	path("billinggrouptarifflink1/", BillingGroupTariffLinkLiveList.as_view(), name="billinggrouptarifflink-create"),
	path("billinggrouptarifflink/<str:code>/", BillingGroupTariffLinkLiveRetrieveUpdateDestroyView.as_view(), name="billinggrouptarifflink-update"),
	path("tariffmasterlive/", TariffMasterLiveListCreateView.as_view(), name="tariffmasterlive-create"),
	path("tariffmasterlive/<str:code>/", TariffMasterLiveRetrieveUpdateDestroyView.as_view(), name="tariffmasterlive-update"),
    path("billinggrouplive/", BillingGroupLiveListCreateView.as_view(), name="billinggrouplive-create"),
	path("billinggrouplive/<str:code>/", BillingGroupLiveRetrieveUpdateDestroyView.as_view(), name="billinggrouplive-update"),
	path("shiftmasterlive/", ShiftMasterLiveListCreateView.as_view(), name="shiftmaster-create"),
	path("shiftmasterlive/<str:code>/", ShiftMasterLiveRetrieveUpdateDestroyView.as_view(), name="shiftmaster-update"),
    path("schedulemasterlive/", ScheduleMasterLiveListCreateView.as_view(), name="schedulemasterlive-create"),
	path("schedulemasterlive/<str:code>/", ScheduleMasterLiveRetrieveUpdateDestroyView.as_view(), name="schedulemasterlive-update"),
	path("closingattendentlive/", ClosingAttendentLiveListCreateView.as_view(), name="closingattendent-create"),
	path("closingattendentlive/<str:code>/", ClosingAttendentLiveRetrieveUpdateDestroyView.as_view(), name="closingattendent-update"),
    path("dialysisstatusmasterlive/", DialysisStatusMasterLiveListCreateView.as_view(), name="dialysisstatusmaster-create"),
	path("dialysisstatusmasterlive/<str:code>/", DialysisStatusMasterLiveRetrieveUpdateDestroyView.as_view(), name="dialysisstatus	master-update"),
    path("assettypelive/", AssetTypeLiveListCreateView.as_view(), name="assettype-create"),
	path("assettypelive/<str:code>/", AssetTypeLiveRetrieveUpdateDestroyView.as_view(), name="assettype-update"),
    path("machinenamelive/", MachineNameLiveListCreateView.as_view(), name="machinenamelive-create"),
	path("machinenamelive/<str:code>/", MachineNameLiveRetrieveUpdateDestroyView.as_view(), name="machinenamelive-update"),
    path("anticoagulationlive/", AnticoagulationLiveListCreateView.as_view(), name="anticoagulation-create"),
	path("anticoagulationlive/<str:code>/", AnticoagulationLiveRetrieveUpdateDestroyView.as_view(), name="anticoagulation-update"),
	path("heparintypelive/", HeparinTypeLiveListCreateView.as_view(), name="heparintype-create"),
	path("heparintypelive/<str:code>/", HeparinTypeLiveRetrieveUpdateDestroyView.as_view(), name="heparintype-update"),
    path("permanentaccessmasterlive/", PermanentAccessMasterLiveListCreateView.as_view(), name="permanentaccessmaster-create"),
	path("permanentaccessmasterlive/<str:code>/", PermanentAccessMasterLiveRetrieveUpdateDestroyView.as_view(), name="permanentaccessmaster-update"),
    path("nursingstationcounterlive/", NursingStationCounterLiveListCreateView.as_view(), name="nursingstationcounter-create"),
	path("nursingstationcounterlive/<str:code>/", NursingStationCounterLiveRetrieveUpdateDestroyView.as_view(), name="nursingstationcounter-update"),
    path("preequippreparationmasterlive/", PreEquipPreparationMasterLiveListCreateView.as_view(), name="preequippreparationmaster-create"),
	path("preequippreparationmasterlive/<str:code>/", PreEquipPreparationMasterLiveRetrieveUpdateDestroyView.as_view(), name="preequippreparationmaster-update"),
    path("secondrydialysistheropistlive/", SecondryDialysisTheropistLiveListCreateView.as_view(), name="secondrydialysistheropist-create"),
	path("secondrydialysistheropistlive/<str:code>/", SecondryDialysisTheropistLiveRetrieveUpdateDestroyView.as_view(), name="secondrydialysistheropist-update"),
    path("primarydialysistheropistlive/", PrimaryDialysisTheropistLiveListCreateView.as_view(), name="primarydialysistheropist-create"),
	path("primarydialysistheropistlive/<str:code>/", PrimaryDialysisTheropistLiveRetrieveUpdateDestroyView.as_view(), name="primarydialysistheropist-update"),
    path("bedchargelive/",BedChargeLiveListCreateView.as_view(), name="bedchargelive-create"),
	path("bedchargelive/<str:code>/", BedChargeLiveRetrieveUpdateDestroyView.as_view(), name="bedchargelive-update"),
    path("designationlive/", DesignationLiveListCreateView.as_view(), name="designationlive-create"),
	path("designationlive/<str:code>/", DesignationLiveRetrieveUpdateDestroyView.as_view(), name="designationlive-update"),
    path("corporatemasterlive/", CorporateMasterLiveListCreateView.as_view(), name="corporatemaster-create"),
	path("corporatemasterlive/<str:code>/", CorporateMasterLiveRetrieveUpdateDestroyView.as_view(), name="corporatemaster-update"),
	path("billinggroupcorporatemasterlive/", BillingGroupCorporateMasterLiveListCreateView.as_view(), name="billinggroupcorporatemaster-create"),
	path("billinggroupcorporatemasterlive/<str:code>/", BillingGroupCorporateMasterLiveRetrieveUpdateDestroyView.as_view(), name="billinggroupcorporatemaster-update"),

	# chandru
    path("referred_by/", ReferredByMasterCreateLive.as_view(), name="referred_by-create"),
    path("nationality/", NationalityMasterCreateLive.as_view(), name="nationality-create"),
    
    # 18.09 tamilsai
	path("servicecategory/", ServiceCategoryListCreateView.as_view(), name="servicecategory-create"),
	path("servicecategory/<str:code>/", ServiceCategoryRetrieveUpdateDestroyView.as_view(), name="servicecategory-update"),
		
	path("servicesubcategory/", ServiceSubCategoryListCreateView.as_view(), name="servicesubcategory-create"),
	path("servicesubcategory/<str:code>/", ServiceSubCategoryRetrieveUpdateDestroyView.as_view(), name="servicesubcategory-update"),

	path("copaymasterlive/", CoPayMasterLiveListCreateView.as_view(), name="copaymasterlive-create"),
	path("copaymasterlive/<pk>/", CoPayMasterLiveRetrieveUpdateDestroyView.as_view(), name="copaymasterlive-update"),
	
	path("socialfactors/", SocialFactorsListCreateView.as_view(), name="socialfactors-create"),

	path("paymentmodelive/", PaymentModeLiveListCreateView.as_view(), name="paymentmodelive-create"),
	path("paymentmodelive/<str:code>/", PaymentModeLiveRetrieveUpdateDestroyView.as_view(), name="paymentmodelive-update"),

#masters
	

 	path("designationlive/", DesignationLiveListCreateView.as_view(), name="designationlive-create"),
	path("designationlive/<pk>/", DesignationLiveRetrieveUpdateDestroyView.as_view(), name="designationlive-update"),


	path("servicesubdepartmentlive/", ServiceSubDepartmentLiveListCreateView.as_view(), name="servicesubdepartmentlive-create"),
	path("servicesubdepartmentlive/<pk>/", ServiceSubDepartmentLiveRetrieveUpdateDestroyView.as_view(), name="servicesubdepartmentlive-update"),
	path("socialfactors/", SocialFactorsListCreateView.as_view(), name="socialfactors-create"),

	path("paymentmodelive/", PaymentModeLiveListCreateView.as_view(), name="paymentmodelive-create"),
	path("paymentmodelive/<str:code>/", PaymentModeLiveRetrieveUpdateDestroyView.as_view(), name="paymentmodelive-update"),
    
    path("servicetestlive/", ServiceTestListCreateView.as_view(), name="servicetest-create"),
	path("servicetestlive/<code>/", ServiceTestRetrieveUpdateDestroyView.as_view(), name="servicetest-update"),
    path("servicerange/", ServiceRangeCreateView.as_view(), name="servicerange-create"),
	path("servicerange/<code>/", ServiceRangeLiveRetrieveUpdateDestroyView.as_view(), name="servicerange-update"),
 
    
 
	path("dialyzerlive/", DialyzerLiveListCreateView.as_view(), name="dialyzer-create"),
	path("dialyzerlive/<str:code>/", DialyzerLiveRetrieveUpdateDestroyView.as_view(), name="dialyzer-update"),
	


	path("dialysisshiftmaster/", DialysisShiftMasterListCreateView.as_view(), name="dialysisshiftmaster-create"),
	path("dialysisshiftmaster/<code>/", DialysisShiftMasterRetrieveUpdateDestroyView.as_view(), name="dialysisshiftmaster-update"),
    
	path("companysetting/", CompanySettingListCreateView.as_view(), name="companysetting-create"),
	path("companysetting/<pk>/", CompanySettingRetrieveUpdateDestroyView.as_view(), name="companysetting-update"),
 
 
	path("bruitthrilllive/", BruitThrillLiveListCreateView.as_view(), name="bruitthrill-create"),
	path("bruitthrilllive/<str:code>/", BruitThrillLiveRetrieveUpdateDestroyView.as_view(), name="bruitthrill-update"),
 
	path("completionstatusmasterlive/", CompletionStatusMasterLiveListCreateView.as_view(), name="completionstatusmaster-create"),
	path("completionstatusmasterlive/<str:code>/", CompletionStatusMasterLiveRetrieveUpdateDestroyView.as_view(), name="completionstatusmaster-update"),

	path("needletypelive/", NeedleTypeLiveListCreateView.as_view(), name="needletype-create"),
	path("needletypelive/<str:code>/", NeedleTypeLiveRetrieveUpdateDestroyView.as_view(), name="needletype-update"),
 
	path("ratinglive/", RatingLiveListCreateView.as_view(), name="rating-create"),
	path("ratinglive/<str:code>/", RatingLiveRetrieveUpdateDestroyView.as_view(), name="rating-update"),
 
	path("dialyzerratingmaster/", DialyzerRatingMasterListCreateView.as_view(), name="dialyzerratingmaster-create"),
	path("dialyzerratingmaster/<code>/", DialyzerRatingMasterRetrieveUpdateDestroyView.as_view(), name="dialyzerratingmaster-update"),


#tariff urls 
	path("servicesubdepartmentdepending/<str:code>/", ServiceDepartmentDependingView.as_view(), name="servicesubdepartmentlive-depending"),
	path("servicesubcategorydepending/<str:code>/", ServiceSubCategoryDependingView.as_view(), name="servicesubcategory-depending"),



	path('service-by-subdept/', service_by_subdept, name='service-by-subdept'),

	# path('service-by-subdept/<str:sub_dept_code>/', ServiceMasterBySubDepartmentView.as_view(), name='service-by-subdept'),

	path('service-by-subdept1/', ServiceMasterByCodeView.as_view(), name='service-by-subdept1'),
	# path('service-by-subdept/<str:sub_dept_code>/', ServiceMasterBySubDepartmentView.as_view(), name='service-by-subdept'),
	path("servicerangeadd/", ServiceRangeLiveListCreateView.as_view(), name="servicerangeadd-create"),
	# path("servicerangeupdate/<str:code>/", ServiceRangeRetrieveUpdateDestroyView.as_view(), name="servicerangeadd-update"),
    path('tariff-list/', tariff_list, name='tariff_list'),
    path('service-charge-create/', service_charge_create, name='service_charge_create'),
    path('service-charge-bulk-create/', service_charge_bulk_create, name='service_charge_bulk_create'),

	path('patient_visit/list/', PatientVisitListAPIView.as_view(), name='patient_visit_list'),
	path('api/visit/<str:visit_id>/', VisitPatientDetailView.as_view(), name='visit-patient-detail'),
 	path("api/open-visits/<str:uhid_param>/", OpenVisitsWithPatientAPIView.as_view(), name="open_visits_with_patient"),
  
  
  
  
	path("profileadd/", ProfileLiveListCreateView.as_view(), name="profileadd-create"),
	path("profilemainadd/", ProfilemainListCreateView.as_view(), name="profileadd-create"),
	path("profileupdate/<str:code>/", ProfileRetrieveUpdateDestroyView.as_view(), name="profileadd-update"),
	path("packagemasteradd/", OpdPackageMasterLiveView.as_view(), name="packagemaster-create"),


	# path('service-by-subdept/', service_by_subdept, name='service-by-subdept'),

	# path('service-by-subdept/<str:sub_dept_code>/', ServiceMasterBySubDepartmentView.as_view(), name='service-by-subdept'),

	path("servicerangeadd/", ServiceRangeLiveListCreateView.as_view(), name="servicerangeadd-create"),
	# path("servicerangeupdate/<str:code>/", ServiceRangeRetrieveUpdateDestroyView.as_view(), name="servicerangeadd-update"),
    
    
    path(
        "servicerangeupdate/<str:code>/",
        ServiceRangeRetrieveUpdateDestroyView.as_view(),
        name="servicerangeupdate"
    ),    
    path('tariff-list/', tariff_list, name='tariff_list'),
    path('service-charge-create/', service_charge_create, name='service_charge_create'),
    path('service-charge-bulk-create/', service_charge_bulk_create, name='service_charge_bulk_create'),
	path("profile_by_dept/", ProfileMasterByCodeView.as_view(), name="profile_by_dept"),
	path("profile_charge/", ProfileChargeMasterLiveView.as_view(), name="profile_charge"),
	path("profile_charge_code/<str:code>/", ProfileChargeUpdateDestroyView.as_view(), name="profile_charge_add"),
	path('api/visit-services/', VisitBillingGroupServicesView.as_view(), name='visit-services'),

	path("ipd_service_add/", Ipd_Services_Add.as_view(), name="ipd_service_add"),
	path("ipd_billing_add/<str:code>/", IpdBilling.as_view(), name="ipd_billing_add"),

    path('service-category/upload/', ServiceCategoryUploadView.as_view(), name='service-category-upload'),
    path('service-department/upload/', ServiceDepartmentUploadView.as_view(), name='service-department-upload'),
 	path('upload-service-subcategory/', ServiceSubCategoryUploadView.as_view(), name='upload_service_subcategory'),
 	path('upload-service-subdepartment/', ServiceSubdepartmentUploadView.as_view(), name='upload_service_subdepartment'),
    # path('service-master/upload/', ServiceMasterUploadView.as_view(), name='service-category-upload'),

	path("package_service_add/", PackageServiceLive.as_view(), name="package_service_add"),
	path("packageservicemaster/<str:code>/", ServiceMasterLiveRetrieveViewforcode.as_view(), name="packageservicemaster"),

    path('service_category_template/', ServiceCategoryTemplate.as_view(), name='service_category_template'),
    path("service_sub_category_template/", ServiceSubCategoryTemplate.as_view(), name='service_sub_category_template'),

	
    path("service_department_template/", ServiceDepartmentExportTemplate.as_view(), name='service_department_template'),
	path("service_sub_department_template/", ServiceSubDepartmentExportTemplate.as_view(), name='service_sub_department_template'),
	path("service_master_template/", ServiceMasterExportTemplate.as_view(), name='service_master_template'),

]

