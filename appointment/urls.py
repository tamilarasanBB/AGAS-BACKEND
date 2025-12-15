from django.urls import path,include
from .views import *

from .API_VIEWS import *

urlpatterns = [
    path("doctor_dashboard_summary", DashboardSummaryAPIView.as_view(), name="dashboard-summary"),
    path("doctor_admin_dashboard/summary/", doctor_dashboard_api, name="hospital-dashboard-summary"),
    path('api/top-doctors/', top_doctors_by_appointments, name='top_doctors_by_appointments'),
    
]
