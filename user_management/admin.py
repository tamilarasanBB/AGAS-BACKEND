from django.contrib import admin

from Procurement.models import StoreRegistration
from .models import *
# Register your models here.

# Register the ModelRegistration admin to allow searching in the foreign key field
class EmailSettingAdmin(admin.ModelAdmin):
    list_display=['gmail', 'password', 'branch', 'created_by']
admin.site.register(EmailSetting, EmailSettingAdmin)

class CompanyAdmin(admin.ModelAdmin):
    list_display=['name', 'address', 'email', 'country']
admin.site.register(Company, CompanyAdmin)

class BranchAdmin(admin.ModelAdmin):
    list_display=['company', 'name', 'multiple_visit', 'created_by']
admin.site.register(Branch, BranchAdmin)

class UserAdmin(admin.ModelAdmin):
    list_display=['first_name', 'email', 'user_id']
admin.site.register(User, UserAdmin)

class RoleAdmin(admin.ModelAdmin):
    list_display=['name', 'description']
admin.site.register(Role,RoleAdmin)

admin.site.register(TestCreate)
admin.site.register(LabTypeCreate)
