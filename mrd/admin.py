from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(ChecklistComplaintsMasterLive)
class ChecklistComplaintsMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['complaints', 'status', 'description']

@admin.register(ChecklistComplaintsMasterTemp)
class ChecklistComplaintsMasterTempAdmin(admin.ModelAdmin):
    list_display=['complaints', 'status', 'description']
        

@admin.register(MRDRackMasterLive)
class MRDRackMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['wing_name', 'floor_name', 'room_number', 'rack_no']

@admin.register(MRDRackMasterTemp)
class MRDRackMasterTempAdmin(admin.ModelAdmin):
    list_display=['wing_name', 'floor_name', 'room_number', 'rack_no']
        

@admin.register(BirthRegistrationsLive)
class BirthRegistrationsLiveAdmin(admin.ModelAdmin):
    list_display = ['birth_id', 'first_name', 'middle_name', 'last_name', 'suffix', 'gender', 'birthdate', 'birth_time', 'place_of_birth', 'address', 'city', 'state', 'zip_code', 'type_of_birth', 'birth_order', 'body_weight', 'mother_name', 'mother_dob', 'father_name', 'father_dob', 'mobile_number', 'parents_address']

@admin.register(BirthRegistrationsTemp)
class BirthRegistrationsTempAdmin(admin.ModelAdmin):
    list_display=['birth_id', 'first_name', 'middle_name', 'last_name', 'suffix', 'gender', 'birthdate', 'birth_time', 'place_of_birth', 'address', 'city', 'state', 'zip_code', 'type_of_birth', 'birth_order', 'body_weight', 'mother_name', 'mother_dob', 'father_name', 'father_dob', 'mobile_number', 'parents_address']
        

@admin.register(DeathRegistrationsLive)
class DeathRegistrationsLiveAdmin(admin.ModelAdmin):
    list_display = ['death_id', 'first_name', 'middle_name', 'last_name', 'gender', 'date_of_death', 'death_time', 'age', 'address', 'city', 'state', 'zip_code', 'material_status', 'mother_name', 'father_name', 'surviving_spouse', 'place_of_death', 'type_of_place_of_death', 'death_occupied_hospital', 'method_deposition', 'death_address', 'disposition_address', 'disposition_zipcode', 'name_funeral', 'name_funeral_service_agent', 'license_no', 'funeral_facility_address', 'funeral_facility_zipcode', 'case_death', 'autopsy_find_reason', 'manner_of_death', 'name_of_certifier', 'license_number', 'date_signed']

@admin.register(DeathRegistrationsTemp)
class DeathRegistrationsTempAdmin(admin.ModelAdmin):
    list_display=['death_id', 'first_name', 'middle_name', 'last_name', 'gender', 'date_of_death', 'death_time', 'age', 'address', 'city', 'state', 'zip_code', 'material_status', 'mother_name', 'father_name', 'surviving_spouse', 'place_of_death', 'type_of_place_of_death', 'death_occupied_hospital', 'method_deposition', 'death_address', 'disposition_address', 'disposition_zipcode', 'name_funeral', 'name_funeral_service_agent', 'license_no', 'funeral_facility_address', 'funeral_facility_zipcode', 'case_death', 'autopsy_find_reason', 'manner_of_death', 'name_of_certifier', 'license_number', 'date_signed']
        

@admin.register(FileRequestLive)
class FileRequestLiveAdmin(admin.ModelAdmin):
    list_display = ['file_request_id', 'complaint_name', 'admission_id', 'uhid', 'doctor', 'requested_date', 'sended_date', 'received_date', 'requester_name', 'request_reason', 'reason_canceled']

@admin.register(FileRequestTemp)
class FileRequestTempAdmin(admin.ModelAdmin):
    list_display=['file_request_id', 'complaint_name', 'admission_id', 'uhid', 'doctor', 'requested_date', 'sended_date', 'received_date', 'requester_name', 'request_reason', 'reason_canceled']
        

@admin.register(FileRequestMRDComplaintsLive)
class FileRequestMRDComplaintsLiveAdmin(admin.ModelAdmin):
    list_display = ['file_request_id', 'admission_id', 'complaint_name', 'sending_date', 'received_date']

@admin.register(FileRequestMRDComplaintsTemp)
class FileRequestMRDComplaintsTempAdmin(admin.ModelAdmin):
    list_display=['file_request_id', 'admission_id', 'complaint_name', 'sending_date', 'received_date']
        

@admin.register(ChecklistParentLive)
class ChecklistParentLiveAdmin(admin.ModelAdmin):
    list_display = ['file_no', 'uhid', 'admission_id', 'doctor', 'requested_id']

@admin.register(ChecklistParentTemp)
class ChecklistParentTempAdmin(admin.ModelAdmin):
    list_display=['file_no', 'uhid', 'admission_id', 'doctor', 'requested_id']
        

@admin.register(ChecklistChildLive)
class ChecklistChildLiveAdmin(admin.ModelAdmin):
    list_display = ['file_no', 'admission_id', 'complaints', 'requested_id']

@admin.register(ChecklistChildTemp)
class ChecklistChildTempAdmin(admin.ModelAdmin):
    list_display=['file_no', 'admission_id', 'complaints', 'requested_id']
        

@admin.register(FileLocationLive)
class FileLocationLiveAdmin(admin.ModelAdmin):
    list_display = ['file', 'wing_name', 'floor_name', 'room_number', 'rack_no', 'description']

@admin.register(FileLocationTemp)
class FileLocationTempAdmin(admin.ModelAdmin):
    list_display=['file', 'wing_name', 'floor_name', 'room_number', 'rack_no', 'description']
        