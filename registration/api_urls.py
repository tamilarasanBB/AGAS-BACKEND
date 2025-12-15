
from django.urls import path
from .api_views import * 
from .ashwinviews import *
import registration.ashwinviews as ashwinviews
from .triage import *

from django.conf.urls.static import static
from .view_api import *

urlpatterns = [
    path('api/patients/', PatientsListCreateView.as_view(), name='patients-list-create'),          # GET + POST
    path('api/opdpatients/', PatientAdmissionCreateView.as_view(), name='patients-list-create-opd'),          # GET + POST
    path('api/admissiontraking/', AdmissionTrakingView.as_view(), name='admission-traking'),          # GET + POST
    path('api/admissiondetails/', AdmissionDetailView.as_view(), name='admission-details'),          # GET + POST
    path('api/admissiondetailsupdate/<str:code>/', AdmissionDetailUpdate.as_view(), name='admission-details-update'),          # GET + POST
    path('patients1/<str:code>/', PatientsRetrieveUpdateDestroyView.as_view(), name='patients-detail'),  # GET + PUT + DELETE
    path('opdpatients/<str:code>/', PatientsCreateRetrieveUpdateDestroyView.as_view(), name='opd-patients-detail'),  # GET + PUT + DELETE
    path('api/admin_dashboard/', DashboardView.as_view(), name='dashboard'),
    path('patients/get/', patient_get, name='patients-detail_get'),  # GET + PUT + DELETE
    path('doctors/', DoctorListCreateAPIView.as_view(), name='doctor-list-create'),
    path('doctors/<str:code>/', DoctorRetrieveUpdateDeleteAPIView.as_view(), name='doctor-detail'),
    path('logout/', logout_with_jwt, name='logout'),

    path('doctors_list/', DoctorListCreatesAPIView.as_view(), name='doctor-list-create'),
    path('filter-doctor-by-date/', FilterDoctorByDateAPIView.as_view(), name='filter-doctor-by-date'),
    path("selecteddoctor/<str:code>/<str:date>/",selected_doctor_with_slots,name="selected_doctor_with_slots",),
    path("api/patient_email_otp/", PatientEmailOTPAPIView.as_view(), name="patient_email_otp"),
    path('api/book_appointment/', BookAppointmentAPIView.as_view(), name='book_appointment'),
    
    path('api/offline_book_appointments/', BookAppointmentsAPIView.as_view(), name='offline_book_appointments'),

    path('change-password/', ChangePasswordAPIView.as_view(), name='change-password'),
    path('forgot-password/send-otp/', SendOTPAPIView.as_view(), name='send-otp'),
    path('forgot-password/verify-otp/', VerifyOTPAPIView.as_view(), name='verify-otp'),
    path('forgot-password/reset-password/', ResetPasswordAPIView.as_view(), name='reset-password'),
    path('patient-feedback/', PatientFeedbackListCreateAPIView.as_view(), name='feedback-list-create'),
    path('patient-feedback/<str:code>/', PatientFeedbackRetrieveUpdateDeleteAPIView.as_view(), name='feedback-detail'),


    

    #mani
     path('api/titlemaster/live/', TitleMasterLiveListAPI.as_view(), name='titlemaster-live-list'),
     path('api/gendermaster/live/', GenderMasterLiveListAPI.as_view(), name='gendermaster-live-list'),
     path('api/bloodmaster/live/', BloodMasterLiveListAPI.as_view(), name='bloodmaster-live-list'),

     path('api/maritalmaster/live/', MaritalStatusMasterLiveListAPI.as_view(), name='maritalmaster-live-list'),

     path('api/citymaster/live/', CityMasterList.as_view(), name='city-live-list'),
     path('api/statemaster/live/', StateMasterList.as_view(), name='statemaster-live-list'),
     path('api/countrymaster/live/', CountryMasterList.as_view(), name='countrymaster-live-list'),
     path('api/referredbymaster/live/', ReferredByMasterLiveList.as_view(), name='referredbymaster-live-list'),
     path('api/relationmaster/live/', RelationMasterLiveList.as_view(), name='relationmaster-live-list'),

     path('api/branchmaster/live/', BranchMasterLiveList.as_view(), name='branchmaster-live-list'),

     path('branchlivelist/', BranchLiveList.as_view(), name='branch-live-list'),

     path('api/locationmaster/live/', LocationMasterLiveList.as_view(), name='locationmaster-live-list'),
     
     path('api/cleanicaldepartment/live/',ClinicalDepartmentLiveList.as_view(), name='cleanicaldepartment-live-list'),

    path('api/doctorclinicaldepartment/live/',DepartmentWithDoctorAvailableAPIView.as_view(),name='doctor-clinical-department-live-list'),

    path('api/billinggroup/live/', BillingGroupLiveList.as_view(), name='billinggroup-live-list'),
    path('api/corporatemaster/live/', CorporateMasterLiveList.as_view(), name='corporatemaster-live-list'),
    path('api/userList/', UserList.as_view(), name='UserList'),
        
    path('emrinfo-records/', EmrInfoRecordLiveListCreateView.as_view(), name='emrinfo-record-list-create'),
    path('emrinfo-records/<str:code>/', EmrInfoRecordLiveRetrieveUpdateDeleteView.as_view(), name='emrinfo-record-detail'),

    path('api/Patientvisitmains/live/', PatientVisitMainsLiveList.as_view(), name='Patientvisitmains-live-list'),
    
    
    
    path('api/departmentmaster/live/', DepartmentMasterLiveListCreateAPIView.as_view(), name='departmentmaster-live-create'),
    # path('api/departmentmaster/live/<str:code>/', DepartmentRetrieveAPIView.as_view(), name='departmentmaster-detail'),

    path('pay/', department_payment_view, name='department-payment'),
    path('api/departmentmaster/live/', DepartmentListAPIView.as_view(), name='departmentmaster_live'),    #check the qr code is correct based on the code and pk 
   
    path('api/verify-department-token/', verify_department_with_token, name='verify-department-token'),
    
    # tamilapi
    path('department_get/<str:pk>/',DepartmentGetAPIView.as_view(),name="department_get"),
    
    # wings
    path('api/wings/live/', WingLiveAPIView.as_view(), name='wings-live'),
    path('api/wings/', WingListCreateAPIView.as_view(), name='wing-list-create'),
    path('api/wings/<str:code>/', WingRetrieveUpdateDeleteAPIView.as_view(), name='wing-detail'),
    
    # floor
    path('api/floors/live/', FloorLiveAPIView.as_view(), name='floors-live'),
    path('api/floors/', FloorListCreateAPIView.as_view(), name='floor-list-create'),
    path('api/floors/<str:code>/', FloorRetrieveUpdateDeleteAPIView.as_view(), name='floor-detail'),
    
    # room no   
    path('api/roomnumbers/', RoomNumberListCreateAPIView.as_view(), name='roomnumber-list-create'),
    path('api/roomnumbers/<str:code>/', RoomNumberRetrieveUpdateDeleteAPIView.as_view(), name='roomnumber-detail'),
    path('api/roomnumbers/live', RoomnumbersiveAPIView.as_view(), name='Roomnumbers-live'),
    
    path("api/billing-dashboard/", BillingDashboardAPIView.as_view(), name="billing_dashboard"),
   
    # depending dropdown
    path('api/wings/', WingListView.as_view(), name='wing-list'),
    path('api/floor/<str:code>/', FloorByWingView.as_view(), name='floor-by-wing'),
    path('api/rooms/<str:code>/', RoomByFloorView.as_view(), name='room-by-floor'),

    # patients_visit 
    path('api/patients_visit/', PatientVisitMainsLiveListCreateView.as_view(), name='patients-visit-create'),          # GET + POST
    path('patients_visit/<str:code>', PatientVisitMainsLiveRetrieveUpdateDeleteView.as_view(), name='patients-visit-detail'),  # GET + PUT + DELETE
    path('api/patient_visit/create/', PatientVisitCreateAPIView.as_view(), name='patient_visit_create'),
    path('api/triage/', TriageListCreateView.as_view(), name='triage-create'),    # GET + POST
    
    #manii
    path('api/triage/create/', TriageCreateAPIView.as_view(), name='triage-create'),
    path('api/triage/approve/<int:pk>/', TriageApproveAPIView.as_view(), name='triage-approve'),
    path("api/triages/", TriageListAPIView.as_view(), name="triage-list"),
     path("api/triage-dashboard/", TriageDashboardAPIView.as_view()),
     path('triage/<int:pk>/risk-level', triage_risk_level, name="triage_risk_level"),
    
    path('triage/<pk>', TriageRetrieveUpdateDeleteView.as_view(), name='triage-update'),  # GET + PUT + DELETE
    path('triage_status/<pk>/', TriageRetrieveUpdateView.as_view(), name='triage-status'), 
    path('visit_update/<pk>/', TriageVisitUpdateView.as_view(), name='triage-visit-status'), 
    path('api/payment-bills/', PaymentBillsAPIView.as_view(), name='pending-payment-bills'),
    path('api/pending-payment-bills/', PendingPaymentBillsAPIView.as_view(), name='pending-payment-bills'),
    path('api/paid-payment-bills/', PaidPaymentBillsAPIView.as_view(), name='paid-payment-bills'),
    path('api/partial-payment-bills1/', PartialPaymentBillsAPIView.as_view(), name='partial-payment-bills1'),
    path('api/GetAllPaymentBillsAPIView/', GetAllPaymentBillsAPIView.as_view(), name='GetAllPaymentBillsAPIView'),
    path('visittype/',VisitTypeMasterLiveListView.as_view(),name='visittype-get'),
    # path('api/triages/', TriageListAPIView.as_view(), name='triage-list'),
    path('api/dr_visit/', TriageListGetDrAPIView.as_view(), name='triage-visit-list'),
    path('api/todaypatients/', NewPatientsTodayView.as_view(), name='NewPatientsTodayView'),
    path('api/pending-payment-bills/<str:code>/', PendingPaymentBillSingleAPIView.as_view(), name='pending_payment_bill_single'), 
    path('api/paid-payment-bills/<str:code>/', PaidPaymentBillSingleAPIView.as_view(), name='paid_payment_bill_single'), 
    path('api/partial-payment-bills/<str:code>/', PartialPaymentBillSingleAPIView.as_view(), name='partial_payment_bill_single'), 

    path("create-payment/<str:code>/", OpdPaymentCreateView.as_view(), name="create-payment"),


    path('api/patient_triage/<str:code>/', Patient_TriageGetAPIView.as_view(), name='patient-triage'),

    path('department_doctors/<str:code>/', DepartmentDoctorRetrieveAPIView.as_view(), name='departmemnt-doctors'),
    path('payment-modes/', PaymentModeLiveListCreateView.as_view(), name='paymentmode-list-create'),
    path('payment-modes/<int:pk>/', PaymentModeLiveRetrieveUpdateDestroyView.as_view(), name='paymentmode-detail'),


    path('FUN', create_default_payment_modes, name='create_default_payment_modes'),

    path('api/bill/<str:bill_id>/', get_bill_details, name='get_bill_details'),
    path('patient-visit-get/', PatientVisitListCreateView.as_view(), name='patient-visit-get'),
    path('patient-visit-post/<code>/', PatientVisitRetrieveUpdateDeleteView.as_view(), name='patient-visit-post'),

    path('patients_details/<uhid>/', PatientsDataView.as_view(), name='patients-get-detail'),  
    # for admin direct patientlist delete for data errors 
    path('api/delete-all/', ashwinviews.delete_all_data, name='delete_all_data'),
    
    
    
    path('api/PatientVisitDetailAPIView/<str:code>/', ashwinviews.PatientVisitDetailAPIView.as_view(), name='PatientVisitDetailAPIView'),
    
    # path('patient_visit_all/', PendingPaymentBillAPIView.as_view(), name='patient-visit-get'),
    
    
    # tamilsai 08/10/2025
    path('api/DialysisPatientListView/', DialysisPatientListView.as_view(), name='DialysisPatientListView'),
    path('api/patient_report/', PatientsListReportView.as_view(), name='PatientsListReportView'),   
    path('api/ExaminationReportAPIView/', ExaminationReportAPIView.as_view(), name='ExaminationReportAPIView'),

    path('report/visit/<str:visit_id>/', PatientVisitFullDetailAPIView.as_view(), name='patient_visit_detail'),
    path('visitdiagnosis/', VisitDiagnosisListCreateView.as_view(), name='visitdiagnosis-list-create'),
    path('visitdiagnosis/<int:pk>/', VisitDiagnosisRetrieveUpdateDeleteView.as_view(), name='visitdiagnosis-rud'),
    path('opd-billing-temp/', OpdBillingTempAPIView.as_view(), name='opd-billing-temp'),
   path('opd-billing-temp/<str:code>/', OpdBillingTempDetailAPIView.as_view(), name='opd-billing-temp-detail'),
   
    path('del_maa',del_maa),
    path('triage-by-visit/<str:visit_id>/', GetTriageByVisit.as_view()),
   
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)