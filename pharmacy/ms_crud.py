from django.core.exceptions import ValidationError
from django.apps import apps
from .models import *
from .serializers import *
from mainapp.middleware import get_current_request
from mainapp.scripts import *
from mainapp.serializers import *
from django.contrib.auth.hashers import make_password
from mainapp.ms_crud import *
from datetime import datetime
from bb_id_gen_app.scripts import generate_unique_id

APP_NAME = __name__.split('.')[0]


def validation_for_authorization(request, model_name, record_id, type):
    try:
        is_audit = model_audit(request,APP_NAME,model_name,record_id)
        if is_audit != True:
            return is_audit

        is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
        if is_authorization != True:
            return is_authorization
        
        user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
      
        if user_ids_resp != True:
            return True
        else:
            return True
    except Exception as e:
        return error(f"An error occurred: {e}")

