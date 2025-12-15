from django.urls import path
from .api_views import *
from django.conf.urls.static import static
from laboratory.api_views import *

urlpatterns = [
    # lab pending
    path('lab-pending-investigations/', LabPendingInvestigationListCreateView.as_view(), name='lab-investigation-list-create'),
    path('lab-pending-investigations/<str:code>/', LabPendingInvestigationRetrieveUpdateDeleteView.as_view(), name='lab-investigation-detail'),

    # sample collected 
    path('sample-collected/', SampleCollectedListCreateAPIView.as_view(), name='sample-collected-list-create'),
    path('sample-collected/<str:code>/', SampleCollectedRetrieveUpdateDeleteAPIView.as_view(), name='sample-collected-detail'),
    # path('sample-collected/export/', SampleCollectedExportAPIView.as_view(), name='sample-collected-export'),

    # lab result
    path('lab-result-entry/', LabResultEntryListCreateAPIView.as_view(), name='lab-result-list-create'),
    path('lab-result-entry/<str:code>/', LabResultEntryRetrieveUpdateDeleteAPIView.as_view(), name='lab-result-detail'),
    
    # validation record
    path('validation-records/', ValidationRecordListCreateAPIView.as_view(), name='validation-list-create'),
    path('validation-records/<str:code>/', ValidationRecordRetrieveUpdateDeleteAPIView.as_view(), name='validation-detail'),
    
    # pending investigation ipd
    path('pending-investigation-ipd/', PendingInvestigationIPDListCreateAPIView.as_view(), name='pending-ipd-list-create'),
    path('pending-investigation-ipd/<str:code>/', PendingInvestigationIPDRetrieveUpdateDeleteAPIView.as_view(), name='pending-ipd-detail'),
    
    # pending get only
    path('pending-investigation-ipd/get-only/', PendingInvestigationIPDOnlyListAPIView.as_view(), name='pending-ipd-get-list'),
    path('pending-investigation-ipd/get-only/<str:code>/', PendingInvestigationIPDSingleGetAPIView.as_view(), name='pending-ipd-get-single'),
    
    path('sample-collected-ipd/', SampleCollectedIPDListCreateAPIView.as_view(), name='sample-collected-ipd-list-create'),
    path('sample-collected-ipd/<str:code>/', SampleCollectedIPDRetrieveUpdateDeleteAPIView.as_view(), name='sample-collected-ipd-detail'),
    path('sample-collected-ipd/get-only/', SampleCollectedIPDOnlyListAPIView.as_view(), name='sample-collected-ipd-get-list'),
    path('sample-collected-ipd/get-only/<str:code>/', SampleCollectedIPDSingleGetAPIView.as_view(), name='sample-collected-ipd-get-single'),

# chandru
    # path('result_main/', ResultListCreateMainAPIView.as_view(), name='result_main'),
    # path('result_temp/', ResultListCreateTempAPIView.as_view(), name='result_temp'),
    path('result_main/', ResultListCreateMainAPIView.as_view(), name='result_main'),
    path('result_temp/', ResultListCreateTempAPIView.as_view(), name='result_temp'),
    path('result_temp_all/<str:code>/', ResultListCreateTempAPIViewALL.as_view(), name='result_temp'),

#Afsal
    path("pendinginvestigationmainlive/", PendingInvestigationmainLiveAPIView.as_view()),
    path("PendingInvestigationmainViewLive/<str:ptid>/", PendingInvestigationmainViewLiveAPIView.as_view()),
    path("samplemasterlive/", SampleMasterLiveAPIView.as_view()),
    path("samplecollectedlive/", SampleCollectedLiveAPIView.as_view()),
    
    path("pending-investigation-ptid/", PendingInvestigationPTIDGroupedAPIView.as_view()),
    
    path("tubetypemaster/", TubeTypeMasterListCreateView.as_view(), name="tubetypemaster-create"),
    path("tubetypemaster/<int:pk>/", TubeTypeMasterRetrieveUpdateDestroyView.as_view(), name="tubetypemaster-update"),
    path("pending-investigation-detail/<str:ptid>/",PendingInvestigationDetailAPIView.as_view()),
    path("sample-collection/",SampleCollectionAPIView.as_view())


]