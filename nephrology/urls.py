from django.urls import path,include
from .views import *
from .ashwinviews import *



urlpatterns = [
    
    path('api/DialysisPatientListView/', DialysisPatientListView.as_view(), name='DialysisPatientListView'),


    path('api/DialysisPatientDetailsListView/<str:visit_id>/', DialysisPatientDetailsListView.as_view(), name='DialysisPatientDetailsListView'),

    path("temporaryaccessmaster/", TemporaryAccessMasterListCreateView.as_view(), name="temporaryaccessmaster-create"),
    path("temporaryaccessmaster/<str:code>/", TemporaryAccessMasterRetrieveUpdateDestroyView.as_view(), name="temporaryaccessmaster-update"),
    path("temporaryaccessmasters/<str:code>/", TemporaryAccessMasterRetrieveUpdateDestroyViews.as_view(), name="temporaryaccessmasters-update"),
    
    # view
    path("temporaryaccessmasterss/<str:visit_id>/", TemporaryAccessMastersListCreateView.as_view(), name="temporaryaccessmasters-create"),

    

    
    
    
    path("api/DialysisdetailView/<str:code>/", DialysisdetailView.as_view(), name="DialysisdetailView"),
    path("permanentaccess/", PermanentAccessListCreateView.as_view(), name="permanentaccess-create"),
    path("permanentaccess/<str:code>/", PermanentAccessRetrieveUpdateDestroyView.as_view(), name="permanentaccess-update"),
    path("permanentaccess1/<str:visit_id>/", PermanentAccessList1CreateView.as_view(), name="permanentaccess1-create"),
    path("permanentaccesss/<str:code>/", PermanentAccessRetrieveUpdateDestroyViews.as_view(), name="permanentaccesss-create"),
    
    # view 
    path("permanentaccess1final/<str:visit_id>/", PermanentAccessList1FinalCreateView.as_view(), name="permanentaccess1Final-create"),


    
    
    path("temporaryaccess1/<str:visit_id>/", TemporaryAccessList1CreateView.as_view(), name="temporaryaccess1-create"),
    # uhid and visit id
    path('api/PrescriptionDialysisdetailView/<str:code>/', PrescriptionDialysisdetailView.as_view(), name='PrescriptionDialysisdetailView'),
    path('PrescriptionDialysisView/', PrescriptionDialysisView.as_view(), name='PrescriptionDialysisdetailView'),
    path('PrescriptionDialysisupdate/<str:code>/', PrescriptionDialysisUpdate.as_view(), name='PrescriptionDialysisdetailView'),
    path('PrescriptionPermanantDialysisView/<str:code>/', PrescriptionPermanantDialysisView.as_view(), name='PrescriptionPermanantDialysisView'),

    path("predialysisassessment/", PreDialysisAssessmentListCreateView.as_view(), name="predialysisassessment-create"),
    path("predialysisassessmentshow/<str:code>/", PreDialysisAssessmentListCreateShow.as_view(), name="predialysisassessment-createshow"),
    path("predialysisassessmentupdate/<str:code>/", PreDialysisAssessmentListCreateUpdate.as_view(), name="predialysisassessment-createUpdate"),
    path("predialysisassessment/<str:code>/", PreDialysisAssessmentRetrieveUpdateDestroyView.as_view(), name="predialysisassessment-update"),
    
    path("preequippredialysis/", PreEquipPreparationPreDialysisListCreateView.as_view(), name="preequippredialysis-create"),
	path("preequippredialysis/<str:code>/", PreEquipPreparationPreDialysisRetrieveUpdateDestroyView.as_view(), name="preequippredialysis-update"),

 
 
    path('pre-dialysis-details/', PreDialysisDetailsListCreateView.as_view(), name='pre_dialysis_list_create'),
    path('pre-dialysis-details/<str:code>/', PreDialysisDetailsRetrieveUpdateDestroyView.as_view(), name='pre_dialysis_detail'),
    
    path('accesssiteinfection/', AccessSiteInfectionListCreateAPIView.as_view(), name='accesssiteinfection-list-create'),
    path('accesssiteinfection/<str:code>/', AccessSiteInfectionRetrieveUpdateDeleteAPIView.as_view(), name='accesssiteinfection-rud'),


    path('api/DialysisdetailsaveView/', DialysisdetailsaveView.as_view(), name='DialysisdetailsaveView'),

    path("api/postdialysisdetails/", PostDialysisDetailsListCreateView.as_view(), name="postdialysisdetails-create"),
    path("api/postdialysisdetailsview/<code>/", PostDialysisDetailsListCreate.as_view(), name="postdialysisdetail-create"),
    path("api/postdialysisdetails/<code>/", PostDialysisDetailsRetrieveUpdateDestroyView.as_view(), name="postdialysisdetails-update"),
    
    path("postdialysisdischargesheet/", PostDialysisDischargeSheetListCreateView.as_view(), name="postdialysisdischargesheet-create"),
	path("postdialysisdischargesheet/<str:visit_id>/", PostDialysisDischargeSheetRetrieveUpdateDestroyView.as_view(), name="postdialysisdischargesheet-update"),

    path('PrescriptionDialysisFinalView/<str:visit_id>/', PrescriptionDialysisFinalView.as_view(), name='PrescriptionDialysisFinalView'),
    path('IntraDialysisFinalView/<str:visit_id>/', IntraDialysisFinalView.as_view(), name='IntraDialysisFinalView'),
    path('SessionNotesFinalView/<str:visit_id>/', SessionNotesFinalView.as_view(), name='SessionNotesFinalView'),
    path('IncidentFinalView/<str:visit_id>/', IncidentFinalView.as_view(), name='IncidentFinalView'),
    path('dialysismoniterFinalView/<str:visit_id>/', dialysismoniterFinalView.as_view(), name='dialysismoniterFinalView'),
    path('PresDialysisFinalView/<str:visit_id>/', PresDialysisFinalView.as_view(), name='PresDialysisFinalView'),
    path('PostDialysisFinalView/<str:visit_id>/', PostDialysisFinalView.as_view(), name='PostDialysisFinalView'),
    path('drugFinalView/<str:visit_id>/', drugFinalView.as_view(), name='drugFinalView'),
    path('postequipment_view/<str:visit_id>/', postequipment_view.as_view(), name='postequipment_view'),
    path('postequipmentmaster_view/<str:visit_id>/', postequipmentmaster_view.as_view(), name='postequipmentmaster_view'),
    
    # path('dialysisentire_report/<str:visit_id>/', DialysisEntireReport.as_view(), name='DialysisEntireReport'),
    
    
    
    path('api/predialysisgetdata/<str:visit_id>/', predialysisgetdata.as_view(), name='predialysisgetdata'),
    
    
    

    path("api/predialysisdetails/<code>/", PreDialysisDetailsRetrieveUpdateView.as_view(), name="predialysisdetails-update"),

    path("adddrugdialysis/", AddDrugsDialysisListCreateView.as_view(), name="adddrugdialysis-create"),
    path("adddrugdialysis/<str:code>/", AddDrugsDialysisRetrieveUpdateDestroyView.as_view(), name="adddrugdialysis-update"),
    path("adddrugsdialysis/<str:code>/", AddDrugsDialysisRetrieveUpdatesDestroyView.as_view(), name="adddrugsdialysis"),
    path("adddrugsdialysis_view/<str:visit_id>/", adddrugsdialysis_view.as_view(), name="adddrugsdialysis_view"),
    
    
    path('ajax-pre-dialysis-assessment/<str:visit_id>/', get_pre_dialysis_assessment, name='get_pre_dialysis_assessment'),
    
    path("postequippreparationmaster/", PostEquipPreparationMasterListCreateView.as_view(), name="postequippreparationmaster-create"),
	path("postequippreparationmaster/<pk>/", PostEquipPreparationMasterRetrieveUpdateDestroyView.as_view(), name="postequippreparationmaster-update"),
 
    path("sessionnote/", SessionNoteListCreateView.as_view(), name="sessionnote-create"),
	path("sessionnote/<str:visit_id>/", SessionNoteRetrieveUpdateDestroyView.as_view(), name="sessionnote-update"),
 
    path("incident/", IncidentListCreateView.as_view(), name="incident-create"),
	path("incident_list/<str:code>/", IncidentRetrieveUpdateDestroyView.as_view(), name="incident-update"),
 
    path('dialysismoniter/', IntraDialysisPerHourInputListCreateView.as_view(), name='dialysismoniter'),
    
    path('dialysismoniter_list/<str:visit_id>/', IntraDialysisPerHourInputRetrieveUpdateDestroyView.as_view(), name='dialysismoniter_list'),
    path('dialysismoniter_view/<str:visit_id>/', dialysismoniter_view.as_view(), name='dialysismoniter_view'),
    
    
    path("postequippreparation/", PostEquipPreparationListCreateView.as_view(), name="postequippreparationmaster-create"),
	path("postequippreparation_update/<str:code>/", PostEquipPreparationRetrieveUpdateDestroyView.as_view(), name="postequippreparationmaster-update"),
	path("postequippreparation_view/<str:code>/", PostEquipPreparationRetrieveDestroyView.as_view(), name="PostEquipPreparationRetrieveDestroyView-update"),
 

    path("intradialysiscreate/", IntraDialysisLiveCreateView.as_view(), name="intradialysiscreate"),
	path("postequippreparation_update/<str:code>/", IntraDialysisLiveRetrieveUpdateDestroyView.as_view(), name="postequippreparation_update"),
	# path("postequippreparation_view/<str:code>/", IntraDialysisLiveRetrieveDestroyView.as_view(), name="postequippreparation_view"),
 
    path("dischargesheet/", PostDialysisDischargeSheetCreateLive.as_view(), name="PostDialysisDischargeSheetLive"),
    path("dischargesheetview/<str:visit_id>/", PostDialysisDischargeSheetSingleView.as_view(), name="PostDialysisDischargeSheetSingleView"),
	path("dischargesheet_list/<str:code>/", PostDialysisDischargeSheetLiveUpdateDestroyView.as_view(), name="PostDialysisDischargeSheetLive_update"),

]
