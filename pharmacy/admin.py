from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin
from django.contrib import admin
from .models import VisitTyoeMaster, ClinicalOrDepartment

@admin.register(VisitTyoeMaster)
class VisitTyoeMasterAdmin(admin.ModelAdmin):
    list_display = ('visit_type', 'description')
    search_fields = ('visit_type', 'description')
    list_filter = ('visit_type',)

@admin.register(ClinicalOrDepartment)
class ClinicalOrDepartmentAdmin(admin.ModelAdmin):
    list_display = ('clinical_department', 'description')
    search_fields = ('clinical_department', 'description')
    list_filter = ('clinical_department',)


# admin.site.register()