from django.urls import path,include
from .api_views import *
urlpatterns = [
    
	path("filetitlemaster/", FileTitleMasterListCreateView.as_view(), name="filetitlemaster-create"),
	path("filetitlemaster/<code>/", FileTitleMasterRetrieveUpdateDestroyView.as_view(), name="filetitlemaster-update"),
 
	path("hrshiftmaster/", HRShiftMasterListCreateView.as_view(), name="hrshiftmaster-create"),
	path("hrshiftmaster/<code>/", HRShiftMasterRetrieveUpdateDestroyView.as_view(), name="hrshiftmaster-update"),
 
	path("leavemaster/", LeaveMasterListCreateView.as_view(), name="leavemaster-create"),
	path("leavemaster/<code>/", LeaveMasterRetrieveUpdateDestroyView.as_view(), name="leavemaster-update"),
 
	path("employeeattendance/", EmployeeAttendanceListCreateView.as_view(), name="employeeattendance-create"),
	path("employeeattendance/<code>/", EmployeeAttendanceRetrieveUpdateDestroyView.as_view(), name="employeeattendance-update"),
 
	path("employeebankdetail/", EmployeeBankDetailListCreateView.as_view(), name="employeebankdetail-create"),
	path("employeebankdetail/<code>/", EmployeeBankDetailRetrieveUpdateDestroyView.as_view(), name="employeebankdetail-update"),
 
	path("employeepermission/", EmployeePermissionListCreateView.as_view(), name="employeepermission-create"),
	path("employeepermission/<code>/", EmployeePermissionRetrieveUpdateDestroyView.as_view(), name="employeepermission-update"),
 
	path("uploaddocument/", UploadDocumentListCreateView.as_view(), name="uploaddocument-create"),
	path("uploaddocument/<code>/", UploadDocumentRetrieveUpdateDestroyView.as_view(), name="uploaddocument-update"),
 
	path("employeepaymentdetail/", EmployeePaymentDetailListCreateView.as_view(), name="employeepaymentdetail-create"),
	path("employeepaymentdetail/<code>/", EmployeePaymentDetailRetrieveUpdateDestroyView.as_view(), name="employeepaymentdetail-update"),
 
	path("employeesalarystructure/", EmployeeSalaryStructureListCreateView.as_view(), name="employeesalarystructure-create"),
	path("employeesalarystructure/<code>/", EmployeeSalaryStructureRetrieveUpdateDestroyView.as_view(), name="employeesalarystructure-update"),
 
	path("trainingevaluation/", TrainingEvaluationListCreateView.as_view(), name="trainingevaluation-create"),
	path("trainingevaluation/<code>/", TrainingEvaluationRetrieveUpdateDestroyView.as_view(), name="trainingevaluation-update"),
 
	path("shiftassign/", ShiftAssignListCreateView.as_view(), name="shiftassign-create"),
	path("shiftassign/<code>/", ShiftAssignRetrieveUpdateDestroyView.as_view(), name="shiftassign-update"),
 
	path("department/", DepartmentMasterListCreateView.as_view(), name="department"),

	path("employeedetail/", EmployeeDetailListCreateView.as_view(), name="employeedetail-create"),
	path("employeedetail/<code>/", EmployeeDetailRetrieveUpdateDestroyView.as_view(), name="employeedetail-update"),
 
	path("employeeleaves/", EmployeeLeavesListCreateView.as_view(), name="employeeleaves-create"),
	path("employeeleaves/<code>/", EmployeeLeavesRetrieveUpdateDestroyView.as_view(), name="employeeleaves-update"),
]