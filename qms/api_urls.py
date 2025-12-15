from django.urls import path,include
from .views import *
from .api_views import *

urlpatterns = [
    path('central_admin_get_token/', CentralisedAdminViewAPIView.as_view(), name='centralisedadmin-list'),          # GET + POST
    path('api/centralisedadmin/', CentralisedAdminViewListCreateAPIView.as_view(), name='centralisedadmin-list-create'),          # GET + POST
    path('centralisedadmin/<str:code>', CentralisedAdminViewRetrieveUpdateDeleteAPIView.as_view(), name='centralisedadmin-detail'),  # GET + PUT + DELETE
    
    path('token-records/', TokenCreationDoneAPIView.as_view(), name='token-records'),
    path('token-records/list-create/', TokenCreationDoneListCreateAPIView.as_view(), name='token-records-list-create'),
    path('token-records/<str:code>/', TokenCreationDoneRetrieveUpdateDeleteAPIView.as_view(), name='token-records-detail'),
    path('token-records-out/<str:code>/', TokenCreationDoneRetrieveUpdateDeleteAPIViewForOut.as_view(), name='token-records-out-detail'),
    path('token-records-missed/<str:code>/', TokenCreationDoneRetrieveUpdateDeleteAPIViewForMissed.as_view(), name='token-records-missed-detail'),
    
    path('token-master-conf/', TokenMasterConfAPIView.as_view(), name='token-master-conf'),
    path('token-master-conf/list-create/', TokenMasterConfListCreateAPIView.as_view(), name='token-master-conf-list-create'),
    path('token-master-conf/<str:code>/', TokenMasterConfRetrieveUpdateDeleteAPIView.as_view(), name='token-master-conf-detail'),
    
    path('replicated-token-conf/', ReplicatedTokenMasterConfLiveListCreateAPIView.as_view(), name='replicated-token-list-create'),
    path('replicated-token-conf/<str:code>/', ReplicatedTokenMasterConfLiveRetrieveUpdateDeleteAPIView.as_view(), name='replicated-token-detail'),
    path('replicated-token-master/', ReplicatedTokenMasterConfLiveAPIView.as_view(), name='replicated-token-master'),
    
    path('doctor-schedule/', DoctorScheduleTimeListCreateAPIView.as_view(), name='doctor-schedule-list-create'),
    path('doctor-schedule/<str:code>/', DoctorScheduleTimeRetrieveUpdateDeleteAPIView.as_view(), name='doctor-schedule-detail'),
    path('doctor-schedule/list-only/', DoctorScheduleTimeOnlyListAPIView.as_view(), name='doctor-schedule-list-only'),
    path('doctor-schedule/single/<str:code>/', DoctorScheduleTimeSingleGetAPIView.as_view(), name='doctor-schedule-single-get'),
    
    path('doctor-slots/', DoctorSlotListCreateAPIView.as_view(), name='doctor-slot-list-create'),
    path('doctor-slots/<str:code>/', DoctorSlotRetrieveUpdateDeleteAPIView.as_view(), name='doctor-slot-detail'),
    path('doctor-slots/list-only/', DoctorSlotOnlyListAPIView.as_view(), name='doctor-slot-list-only'),
    path('doctor-slots/single/<str:code>/', DoctorSlotSingleGetAPIView.as_view(), name='doctor-slot-single-get'),

]
