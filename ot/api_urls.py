from django.urls import path,include
from .api_views import *
urlpatterns = [
    
	path("opnurse/", OPNurseListCreateView.as_view(), name="opnurse-create"),
	path("opnurse/<pk>/", OPNurseRetrieveUpdateDestroyView.as_view(), name="opnurse-update"),
	path("surgicalsafetychecklistidentitychoices/", SurgicalSafetyChecklistIdentityChoicesListCreateView.as_view(), name="surgicalsafetychecklistidentitychoices-create"),
	path("surgicalsafetychecklistidentitychoices/<pk>/", SurgicalSafetyChecklistIdentityChoicesRetrieveUpdateDestroyView.as_view(), name="surgicalsafetychecklistidentitychoices-update"),
	path("admittedotbooking/", AdmittedOTBookingListCreateView.as_view(), name="admittedotbooking-create"),
	path("admittedotbooking/<pk>/", AdmittedOTBookingRetrieveUpdateDestroyView.as_view(), name="admittedotbooking-update"),
	path("availabledayschedulemastertemp/", AvailableDayScheduleMasterTempListCreateView.as_view(), name="availabledayschedulemastertemp-create"),
	path("availabledayschedulemastertemp/<pk>/", AvailableDayScheduleMasterTempRetrieveUpdateDestroyView.as_view(), name="availabledayschedulemastertemp-update"),
	path("opdoctors/", OPDoctorsListCreateView.as_view(), name="opdoctors-create"),
	path("opdoctors/<pk>/", OPDoctorsRetrieveUpdateDestroyView.as_view(), name="opdoctors-update"),
	path("clinicalnotes/", ClinicalNotesListCreateView.as_view(), name="clinicalnotes-create"),
	path("clinicalnotes/<pk>/", ClinicalNotesRetrieveUpdateDestroyView.as_view(), name="clinicalnotes-update"),
	path("consultantnotes/", ConsultantNotesListCreateView.as_view(), name="consultantnotes-create"),
	path("consultantnotes/<pk>/", ConsultantNotesRetrieveUpdateDestroyView.as_view(), name="consultantnotes-update"),
	path("nursenotes/", NurseNotesListCreateView.as_view(), name="nursenotes-create"),
	path("nursenotes/<pk>/", NurseNotesRetrieveUpdateDestroyView.as_view(), name="nursenotes-update"),
	path("postanaesthesiamonitoringrecordsheet/", PostAnaesthesiaMonitoringRecordsheetListCreateView.as_view(), name="postanaesthesiamonitoringrecordsheet-create"),
	path("postanaesthesiamonitoringrecordsheet/<pk>/", PostAnaesthesiaMonitoringRecordsheetRetrieveUpdateDestroyView.as_view(), name="postanaesthesiamonitoringrecordsheet-update"),
	path("preoperating/", PreOperatingListCreateView.as_view(), name="preoperating-create"),
	path("preoperating/<pk>/", PreOperatingRetrieveUpdateDestroyView.as_view(), name="preoperating-update"),
	path("surgicalsafetychecklist/", SurgicalSafetyChecklistListCreateView.as_view(), name="surgicalsafetychecklist-create"),
	path("surgicalsafetychecklist/<pk>/", SurgicalSafetyChecklistRetrieveUpdateDestroyView.as_view(), name="surgicalsafetychecklist-update"),
]