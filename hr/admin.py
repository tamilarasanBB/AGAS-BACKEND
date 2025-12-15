from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(HRShiftMasterLive)
class HRShiftMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['shift_name', 'start_time', 'end_time', 'description']

@admin.register(HRShiftMasterTemp)
class HRShiftMasterTempAdmin(admin.ModelAdmin):
    list_display=['shift_name', 'start_time', 'end_time', 'description']
        

@admin.register(LeaveMasterLive)
class LeaveMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['leave_type', 'description']

@admin.register(LeaveMasterTemp)
class LeaveMasterTempAdmin(admin.ModelAdmin):
    list_display=['leave_type', 'description']
        

@admin.register(TrainingEvaluationLive)
class TrainingEvaluationLiveAdmin(admin.ModelAdmin):
    list_display = ['training_id', 'datetime', 'evaluator_name', 'dept_id', 'candidate_name', 'evaluator_review', 'remarks']

@admin.register(TrainingEvaluationTemp)
class TrainingEvaluationTempAdmin(admin.ModelAdmin):
    list_display=['training_id', 'datetime', 'evaluator_name', 'dept_id', 'candidate_name', 'evaluator_review', 'remarks']
        

@admin.register(EmployeeDetailLive)
class EmployeeDetailLiveAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'date', 'department_id', 'shift_id', 'first_name', 'last_name', 'address', 'email_id', 'dob', 'mobile_no', 'gender', 'joining_date', 'attendance_status']

@admin.register(EmployeeDetailTemp)
class EmployeeDetailTempAdmin(admin.ModelAdmin):
    list_display=['employee_id', 'date', 'department_id', 'shift_id', 'first_name', 'last_name', 'address', 'email_id', 'dob', 'mobile_no', 'gender', 'joining_date', 'attendance_status']
        

@admin.register(EmployeeAttendanceLive)
class EmployeeAttendanceLiveAdmin(admin.ModelAdmin):
    list_display = ['attend_id', 'attend_date', 'emp_id', 'in_time', 'out_time']

@admin.register(EmployeeAttendanceTemp)
class EmployeeAttendanceTempAdmin(admin.ModelAdmin):
    list_display=['attend_id', 'attend_date', 'emp_id', 'in_time', 'out_time']
        

@admin.register(EmployeeBankDetailLive)
class EmployeeBankDetailLiveAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'datetime', 'bank_name', 'bank_branch', 'account_no']

@admin.register(EmployeeBankDetailTemp)
class EmployeeBankDetailTempAdmin(admin.ModelAdmin):
    list_display=['employee_id', 'datetime', 'bank_name', 'bank_branch', 'account_no']
        

@admin.register(EmployeeLeavesLive)
class EmployeeLeavesLiveAdmin(admin.ModelAdmin):
    list_display = ['leave_id', 'from_date', 'to_date', 'leave_type',  'remaining_leave', 'emp_id', 'dept_id', 'reason', 'status', 'payment_status']

@admin.register(EmployeeLeavesTemp)
class EmployeeLeavesTempAdmin(admin.ModelAdmin):
    list_display=['leave_id', 'from_date', 'to_date', 'leave_type', 'remaining_leave', 'emp_id', 'dept_id', 'reason', 'status', 'payment_status']
        

@admin.register(EmployeePaymentDetailLive)
class EmployeePaymentDetailLiveAdmin(admin.ModelAdmin):
    list_display = ['payslip_id', 'payment_date', 'emp_id', 'dept_id', 'leave_amt', 'total_earning', 'total_deduction', 'net_salary']

@admin.register(EmployeePaymentDetailTemp)
class EmployeePaymentDetailTempAdmin(admin.ModelAdmin):
    list_display=['payslip_id', 'payment_date', 'emp_id', 'dept_id', 'leave_amt', 'total_earning', 'total_deduction', 'net_salary']
        

@admin.register(EmployeePermissionLive)
class EmployeePermissionLiveAdmin(admin.ModelAdmin):
    list_display = ['permission_id', 'date', 'emp_id', 'in_time', 'out_time', 'reason']

@admin.register(EmployeePermissionTemp)
class EmployeePermissionTempAdmin(admin.ModelAdmin):
    list_display=['permission_id', 'date', 'emp_id', 'in_time', 'out_time', 'reason']
        

@admin.register(EmployeeSalaryStructureLive)
class EmployeeSalaryStructureLiveAdmin(admin.ModelAdmin):
    list_display = ['salary_id', 'dept_id', 'emp_id', 'date', 'net_salary', 'basic', 'da', 'hra', 'conveyance', 'allowance', 'medical_allowance', 'earning_other', 'tds', 'esi', 'pf', 'leave', 'prof_tax', 'labour_welfare', 'fund', 'deduct_other', 'status']

@admin.register(EmployeeSalaryStructureTemp)
class EmployeeSalaryStructureTempAdmin(admin.ModelAdmin):
    list_display=['salary_id', 'dept_id', 'emp_id', 'date', 'net_salary', 'basic', 'da', 'hra', 'conveyance', 'allowance', 'medical_allowance', 'earning_other', 'tds', 'esi', 'pf', 'leave', 'prof_tax', 'labour_welfare', 'fund', 'deduct_other', 'status']
        

@admin.register(ShiftAssignLive)
class ShiftAssignLiveAdmin(admin.ModelAdmin):
    list_display = ['assign_id', 'from_date', 'to_date', 'emp_id', 'dept_id', 'shift_id', 'status']

@admin.register(ShiftAssignTemp)
class ShiftAssignTempAdmin(admin.ModelAdmin):
    list_display=['assign_id', 'from_date', 'to_date', 'emp_id', 'dept_id', 'shift_id', 'status']
        

@admin.register(UploadDocumentLive)
class UploadDocumentLiveAdmin(admin.ModelAdmin):
    list_display = ['file_id', 'uploaded_at', 'employee_id', 'title', 'file']

@admin.register(UploadDocumentTemp)
class UploadDocumentTempAdmin(admin.ModelAdmin):
    list_display=['file_id', 'uploaded_at', 'employee_id', 'title', 'file']
        

@admin.register(FileTitleMasterLive)
class FileTitleMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['title', 'description']

@admin.register(FileTitleMasterTemp)
class FileTitleMasterTempAdmin(admin.ModelAdmin):
    list_display=['title', 'description']
        