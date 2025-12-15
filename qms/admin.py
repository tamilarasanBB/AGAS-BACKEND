from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(CentralisedAdminViewLive)
class CentralisedAdminViewLiveAdmin(admin.ModelAdmin):
    list_display = ['date', 'room_number', 'doc_name', 'max_token', 'token_issued', 'current_in', 'next_waiting']

@admin.register(CentralisedAdminViewTemp)
class CentralisedAdminViewTempAdmin(admin.ModelAdmin):
    list_display=['date', 'room_number', 'doc_name', 'max_token', 'token_issued', 'current_in', 'next_waiting']
        

@admin.register(ReplicatedTokenMasterConfLive)
class ReplicatedTokenMasterConfLiveAdmin(admin.ModelAdmin):
    list_display = ['date', 'doctor_name', 'status', 'room_no', 'max_token_assigned']

@admin.register(ReplicatedTokenMasterConfTemp)
class ReplicatedTokenMasterConfTempAdmin(admin.ModelAdmin):
    list_display=['date', 'doctor_name', 'status', 'room_no', 'max_token_assigned']
        

@admin.register(TokenCreationDoneLive)
class reationDoneLiveAdmin(admin.ModelAdmin):
    list_display = ['date', 'doct_name', 'speciality', 'pt_id', 'pt_name', 'token_no', 'room_no', 'status']

@admin.register(TokenCreationDoneTemp)
class TokenCreationDoneTempAdmin(admin.ModelAdmin):
    list_display=['date', 'doct_name', 'speciality', 'pt_id', 'pt_name', 'token_no', 'room_no', 'status']
        

@admin.register(TokenMasterConfLive)
class TokenMasterConfLiveAdmin(admin.ModelAdmin):
    list_display = ['date', 'doct_name', 'status', 'room_no', 'max_token_assigned']

@admin.register(TokenMasterConfTemp)
class TokenMasterConfTempAdmin(admin.ModelAdmin):
    list_display=['date', 'doct_name', 'status', 'room_no', 'max_token_assigned']
        

@admin.register(TokenCreationsLive)
class TokenCreationsLiveAdmin(admin.ModelAdmin):
    list_display = ['date', 'doct_id', 'doct_name', 'speciality', 'patient_name', 'token_no', 'room_no']

@admin.register(TokenCreationsTemp)
class TokenCreationsTempAdmin(admin.ModelAdmin):
    list_display=['date', 'doct_id', 'doct_name', 'speciality', 'patient_name', 'token_no', 'room_no']
        

@admin.register(SlipCreationLive)
class SlipCreationLiveAdmin(admin.ModelAdmin):
    list_display = ['select_token_number', 'patient_id', 'patient_name', 'doctor_name', 'room_no']

@admin.register(SlipCreationTemp)
class SlipCreationTempAdmin(admin.ModelAdmin):
    list_display=['select_token_number', 'patient_id', 'patient_name', 'doctor_name', 'room_no']
        