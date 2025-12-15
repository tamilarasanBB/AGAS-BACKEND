from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(DoctorAccountingLive)
class DoctorAccountingLiveAdmin(admin.ModelAdmin):
    list_display = ['service_name', 'service_rate', 'tariff_id', 'doctor_id', 'doctor_share', 'hospital_share', 'date']

# @admin.register(DoctorAccountingTemp)
# class DoctorAccountingTempAdmin(admin.ModelAdmin):
#     list_display=['service_name', 'service_rate', 'tariff_id', 'doctor_id', 'doctor_share', 'hospital_share', 'date']
        

@admin.register(DoctorAccountingTempLive)
class DoctorAccountingTempLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'doctor_share1', 'doctor_share2', 'doctor_share3', 'bill_no', 'bill_date', 'service_name', 'service_charge', 'doctor_share']

# @admin.register(DoctorAccountingTempTemp)
# class DoctorAccountingTempTempAdmin(admin.ModelAdmin):
#     list_display=['uhid', 'doctor_share1', 'doctor_share2', 'doctor_share3', 'bill_no', 'bill_date', 'service_name', 'service_charge', 'doctor_share']
        