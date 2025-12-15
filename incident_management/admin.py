from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(IncidentTypeMasterLive)
class IncidentTypeMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['incident_type', 'description']

@admin.register(IncidentTypeMasterTemp)
class IncidentTypeMasterTempAdmin(admin.ModelAdmin):
    list_display=['incident_type', 'description']
        

@admin.register(ContributingFactorsMasterLive)
class ContributingFactorsMasterLiveAdmin(admin.ModelAdmin):
    list_display = ['contributing_factor', 'description']

@admin.register(ContributingFactorsMasterTemp)
class ContributingFactorsMasterTempAdmin(admin.ModelAdmin):
    list_display=['contributing_factor', 'description']
        

@admin.register(IncidentCreationFormLive)
class IncidentCreationFormLiveAdmin(admin.ModelAdmin):
    list_display = ['incident_id', 'submitter_name', 'incident_reported_date', 'incident_date', 'incident_type', 'incident_location', 'affected_people', 'responsible_department', 'incident_description']

@admin.register(IncidentCreationFormTemp)
class IncidentCreationFormTempAdmin(admin.ModelAdmin):
    list_display=['incident_id', 'submitter_name', 'incident_reported_date', 'incident_date', 'incident_type', 'incident_location', 'affected_people', 'responsible_department', 'incident_description']
        

@admin.register(InvestigationFormLive)
class InvestigationFormLiveAdmin(admin.ModelAdmin):
    list_display = ['investigation_id', 'incident_id', 'investigation_date', 'supervisor_name', 'comments_by_supervisor', 'comments_by_quality_manager', 'risk_assessment_score', 'contributing_factors', 'investigation_done_by', 'investigation_outcome', 'final_summary']

@admin.register(InvestigationFormTemp)
class InvestigationFormTempAdmin(admin.ModelAdmin):
    list_display=['investigation_id', 'incident_id', 'investigation_date', 'supervisor_name', 'comments_by_supervisor', 'comments_by_quality_manager', 'risk_assessment_score', 'contributing_factors', 'investigation_done_by', 'investigation_outcome', 'final_summary']
        