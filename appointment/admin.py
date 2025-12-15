from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(BookedAppointmentsLive)
class BookedAppointmentsLiveAdmin(admin.ModelAdmin):
    list_display = ['admin', 'patient_id', 'first_name', 'middle_name', 'last_name', 'patient_gender', 'patient_appointment_date', 'patient_appointment_id', 'patient_age', 'patient_mobile_number', 'patient_email_id', 'patient_schedule_date_and_time', 'patient_scheduled_id', 'patient_payment_mode', 'doctor_name']

@admin.register(BookedAppointmentsTemp)
class BookedAppointmentsTempAdmin(admin.ModelAdmin):
    list_display=['admin', 'patient_id', 'first_name', 'middle_name', 'last_name', 'patient_gender', 'patient_appointment_date', 'patient_appointment_id', 'patient_age', 'patient_mobile_number', 'patient_email_id', 'patient_schedule_date_and_time', 'patient_scheduled_id', 'patient_payment_mode', 'doctor_name']
        

@admin.register(AppointmentPrescriptionLive)
class AppointmentPrescriptionLiveAdmin(admin.ModelAdmin):
    list_display = ['prescrib_id', 'appoint_id', 'datetime', 'arrival', 'examination', 'completion', 'condition_arrival', 'examination_general', 'examination_systemic', 'pallor_condition', 'chief_complaints', 'drug_allergy', 'working_diagnosis', 'treatment_given', 'treatment_advised']

@admin.register(AppointmentPrescriptionTemp)
class AppointmentPrescriptionTempAdmin(admin.ModelAdmin):
    list_display=['prescrib_id', 'appoint_id', 'datetime', 'arrival', 'examination', 'completion', 'condition_arrival', 'examination_general', 'examination_systemic', 'pallor_condition', 'chief_complaints', 'drug_allergy', 'working_diagnosis', 'treatment_given', 'treatment_advised']
        

@admin.register(FileRequestMRDLive)
class FileRequestMRDLiveAdmin(admin.ModelAdmin):
    list_display = ['filerequest_id', 'admission_id', 'uhid', 'patient_name', 'requester_department', 'requested_date', 'sending_date', 'received_date', 'requester_name', 'doctor_name', 'request_reason', 'cancel_reason', 'file_status']

@admin.register(FileRequestMRDTemp)
class FileRequestMRDTempAdmin(admin.ModelAdmin):
    list_display=['filerequest_id', 'admission_id', 'uhid', 'patient_name', 'requester_department', 'requested_date', 'sending_date', 'received_date', 'requester_name', 'doctor_name', 'request_reason', 'cancel_reason', 'file_status']
        

@admin.register(AvailabilityIntradayScheduleMasterLive)
class AvailabilityIntradayScheduleMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['time_slot_id', 'time_slot_start_time', 'time_slot_end_time', 'doctor_id']

@admin.register(AvailabilityIntradayScheduleMasterTemp)
class AvailabilityIntradayScheduleMasterTempAdmin(admin.ModelAdmin):
    list_display=['time_slot_id', 'time_slot_start_time', 'time_slot_end_time', 'doctor_id']
        