from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(MaintenanceDetailsLive)
class MaintenanceDetailsLiveAdmin(admin.ModelAdmin):
    list_display = ['schedule_name', 'item_sub_id', 'item_id', 'item_model_no', 'due_date', 'description']

@admin.register(MaintenanceDetailsTemp)
class MaintenanceDetailsTempAdmin(admin.ModelAdmin):
    list_display=['schedule_name', 'item_sub_id', 'item_id', 'item_model_no', 'due_date', 'description']
        

@admin.register(UnplannedMaintenanceLive)
class UnplannedMaintenanceLiveAdmin(admin.ModelAdmin):
    list_display = ['item_sub_id', 'item_id', 'item_model_no', 'done_by', 'problem_occur_date', 'problem_name', 'resolve_date', 'remark']

@admin.register(UnplannedMaintenanceTemp)
class UnplannedMaintenanceTempAdmin(admin.ModelAdmin):
    list_display=['item_sub_id', 'item_id', 'item_model_no', 'done_by', 'problem_occur_date', 'problem_name', 'resolve_date', 'remark']
        

@admin.register(PreventMaintenanceLive)
class PreventMaintenanceLiveAdmin(admin.ModelAdmin):
    list_display = ['item_sub_id', 'item_id', 'item_model_no', 'done_by', 'done_date', 'due_date', 'description', 'remark', 'delay_days']

@admin.register(PreventMaintenanceTemp)
class PreventMaintenanceTempAdmin(admin.ModelAdmin):
    list_display=['item_sub_id', 'item_id', 'item_model_no', 'done_by', 'done_date', 'due_date', 'description', 'remark', 'delay_days']
        

@admin.register(ValidationCalibrationLive)
class ValidationCalibrationLiveAdmin(admin.ModelAdmin):
    list_display = ['item_sub_id', 'item_id', 'item_model_no', 'done_by', 'schedule_name', 'dispersive', 'date_time', 'validation_date', 'remark']

@admin.register(ValidationCalibrationTemp)
class ValidationCalibrationTempAdmin(admin.ModelAdmin):
    list_display=['item_sub_id', 'item_id', 'item_model_no', 'done_by', 'schedule_name', 'dispersive', 'date_time', 'validation_date', 'remark']
        