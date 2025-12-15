from django.urls import path,include
from . import api_views

urlpatterns = [
    # VitalSignLive
    path('vitalsigns/live/', api_views.VitalSignLiveListCreateView.as_view(), name='vital-sign-live-list-create'),
    path('vitalsigns/live/<str:code>/', api_views.VitalSignLiveRetrieveUpdateView.as_view(), name='vital-sign-live-detail'),

]
