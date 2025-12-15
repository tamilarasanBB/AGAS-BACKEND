"""
URL configuration for Bbhimsv2_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from mainapp.views import login_view
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)
from django.conf.urls.static import static
from django.conf import settings
from django.urls import include

urlpatterns = [
    path("ot/", include("ot.urls")),
    path("user_management/", include("user_management.api_urls")),
    path("in_patient/", include("in_patient.urls")),
    path("laboratory/", include("laboratory.urls")),
    path("laboratory_api/", include("laboratory.api_urls")),
    path("qms/", include("qms.urls")),
    path("master/", include("master.urls")),
    path("master_apis/", include("master.api_urls")),
    path("incident_management/", include("incident_management.urls")),
    path("doctor_accounting/", include("doctor_accounting.urls")),
    # path('registration/', include('registration.urls')),

    path('registration/', include('registration.urls')),
    path('registration_api/', include('registration.api_urls')),
    path('qms_api/', include('qms.api_urls')),
    path('ot_api/', include('ot.api_urls')),
    
    path('blood_bank/', include('blood_bank.urls')),
    path('blood_bank_api/', include('blood_bank.api_urls')),
    
   
    path('clinical_management_api/', include('clinical_management.api_urls')),
    path('clinical_management/', include('clinical_management.urls')),
    
    
    path('diet/', include('diet.urls')),
    path('nephrology/', include('nephrology.urls')),
    path('medical_equipment/', include('medical_equipment.urls')),
    path('hr/', include('hr.urls')),
    path('hr_api/', include('hr.api_urls')),
    
    path('insurance_claim/', include('insurance_claim.urls')),
    path('mrd/', include('mrd.urls')),
    path('appointment/', include('appointment.urls')),
    path('', include('mainapp.urls')),
    path('api/token/', login_view, name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('admin/', admin.site.urls),
    
    path('pharmacy/', include('pharmacy.urls')),
    path('Procurement/', include('Procurement.urls')),
    path('icd11/', include('ICD11.urls')),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
