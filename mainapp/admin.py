from django.contrib import admin
from .models import *

class MSRegistrationAdmin(admin.ModelAdmin):
    list_display = ['mservice_id', 'mservice_name','arguments','arguments_list','required_parameter','optional_parameter']  # Adjust fields as needed
    search_fields = ['mservice_id', 'mservice_name',]  # Enables search by 'id' and 'name'

admin.site.register(MSRegistration, MSRegistrationAdmin)

admin.site.register(ModuleRegistration)
admin.site.register(MsToModuleMapping)
# Register the ModelRegistration admin to allow searching in the foreign key field
class ModelRegistrationAdmin(admin.ModelAdmin):
    search_fields = ['model_name']  # Search by name in the ModelRegistration
admin.site.register(ModelRegistration, ModelRegistrationAdmin)
class AppRegistrationAdmin(admin.ModelAdmin):
    search_fields = ['app_name']  # Search by name in the appname
admin.site.register(AppRegistration, AppRegistrationAdmin)
admin.site.register(ApprovalRecords)
admin.site.register(AuthorizeRequest)
admin.site.register(WorkflowMapping)
# Register ModelPrefixConfigure with a customizable admin
class ModelPrefixConfigureAdmin(admin.ModelAdmin):
    list_display = ('model_name', 'prefix', 'date_format', 'length')
    search_fields = ['model_name__model_name', 'prefix']  # Allow search on ModelRegistration's name and the prefix field
    autocomplete_fields = ['model_name']  # Enable an autocomplete search field for model_name foreign key
admin.site.register(ModelPrefixConfigure, ModelPrefixConfigureAdmin)
class IdGenSetUpAdmin(admin.ModelAdmin):
    list_display = ('model_name', 'prefix', 'id_padding', 'suffix_type','suffix_length','branch')
    search_fields = ['model_name__model_name', 'prefix']  # Allow search on ModelRegistration's name and the prefix field
    autocomplete_fields = ['model_name']  # Enable an autocomplete search field for model_name foreign key
admin.site.register(IdGenSetUp, IdGenSetUpAdmin)

class IdGenerationAdmin(admin.ModelAdmin):
    list_display = ('id_gen_setup', 'next_id', 'current_id', 'previous_id','branch')
    search_fields = ['model_name__model_name', 'next_id']  # Allow search on ModelRegistration's name and the prefix field
    autocomplete_fields = ['id_gen_setup']  # Enable an autocomplete search field for model_name foreign key
admin.site.register(IdGeneration, IdGenerationAdmin)