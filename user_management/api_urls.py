from django.urls import path,include
from .api_views import *
from .service import *

urlpatterns = [
    path('api/register/patient-create/', patient_register, name='patient-register'),
    path('api/login/', login_with_jwt, name='login_with_jwt'),
    path('companies/', CompanyListCreateAPIView.as_view(), name='company-list-create'),
    path('api/branch/', BranchListAPI.as_view(), name='branch-list'),

    path('companies/<int:pk>/', CompanyRetrieveUpdateDeleteAPIView.as_view(), name='company-rud'),
    # path('branches/company/<int:company_id>/', BranchListByCompanyAPIView.as_view(), name='branch-list-by-company'),
    # path('api/branch/create/', branch_api_create, name='branch_api_create'),
    path('branches/company/<int:company_id>/', BranchListCreateAPIView.as_view(), name='branch_list_create'),
    path('branch/scan/<str:token>/', scan_qr_branch, name='scan_qr_branch'),


    path('function_setup/', function_setup, name='function_setup'),


    # path('api/register/otp_verification/', otp_verification, name='otp-verification'),
    # path('api/register/resend-otp/', resend_otp, name='resend-otp'),
    # path('api/register/through-call-otp/', resend_otp_call, name='resend-otp-call'),

# chandru

    path("role/", RoleListCreateAPIView.as_view(), name="role-list-create"),
    path("role/<pk>/", RoleRetrieveUpdateDestroyView.as_view(), name="role-detail"),
    path("FunctionSetupAPI/", FunctionSetupAPI.as_view(), name="FunctionSetupAPI"),
    path("role_permission/<pk>/", GetRolePermissionAPI.as_view(), name="role_permission"),
    path("createemployee/", CreateEmployeesDetail.as_view(), name="createemployee"),
    path("createlabtesttype/", CreateLabTestType.as_view(), name="createlabtesttype"),
    path("createtest/", CreateTest.as_view(), name="createtest"),
    path("labtypecreate/", LabTypeCreateListCreateView.as_view(), name="labtypecreate-create"),
	path("labtypecreate/<pk>/", LabTypeCreateRetrieveUpdateDestroyView.as_view(), name="labtypecreate-update"),
	path("testcreate/", TestCreateListCreateView.as_view(), name="testcreate-create"),
	path("testcreate/<pk>/", TestCreateRetrieveUpdateDestroyView.as_view(), name="testcreate-update"),
    #===================================================================================================================
    
    path("user/update-branch/", UpdateUserBranchAPI.as_view(), name="update-branch-api"),
]
