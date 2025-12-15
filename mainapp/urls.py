from django.urls import path
from .views import *
from bb_id_gen_app.views import app_and_model_registration

urlpatterns = [
    path("micro-service/",MSAPIModule.as_view(), name="MS"),
    path('setup/',app_and_model_registration,name='function_setup'),
    path('',success_page,name='success_page'),
    path('branch_add',add_branch,name='branch_add'),
    
    path('branch_add1',fix_all_branches,name='fix_all_branches'),
    path('force_updatebrach1',fix_all_branches_force,name='fix_all_branches_force'),
    path("api/audit/models/", AuditModelListAPI.as_view()),
    path("api/audit/logs/", AuditLogListAPI.as_view()),

     
]