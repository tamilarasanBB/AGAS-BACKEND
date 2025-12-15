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

APP_NAME = __name__.split('.')[0]



#add foreign key import model.


def create_surgicalsafetychecklistidentitychoices(identity, description):
    """
    Creates a SurgicalSafetyChecklistIdentityChoices instance with the provided data.
        Args:
        identity, description: Keyword arguments for SurgicalSafetyChecklistIdentityChoices fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'identity': identity,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = SurgicalSafetyChecklistIdentityChoicesTempSerializer(data=data_create)
        serializer_live=SurgicalSafetyChecklistIdentityChoicesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='SurgicalSafetyChecklistIdentityChoices'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_surgicalsafetychecklistidentitychoices_temp(code,type,identity=None, description=None):
    """
    Updates a SurgicalSafetyChecklistIdentityChoices instance with the provided data.
    
    Args:
        surgicalsafetychecklistidentitychoices_id (int): ID of the SurgicalSafetyChecklistIdentityChoices to update.
        identity=None, description=None: Keyword arguments for SurgicalSafetyChecklistIdentityChoices fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'SurgicalSafetyChecklistIdentityChoices',code):

            existing_instance = SurgicalSafetyChecklistIdentityChoicesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'identity': identity,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = SurgicalSafetyChecklistIdentityChoicesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='SurgicalSafetyChecklistIdentityChoices'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'identity': identity,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = SurgicalSafetyChecklistIdentityChoicesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='SurgicalSafetyChecklistIdentityChoices'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  SurgicalSafetyChecklistIdentityChoicesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_surgicalsafetychecklistidentitychoices(surgicalsafetychecklistidentitychoices_id=None):
    """
    Retrieves and serializes a SurgicalSafetyChecklistIdentityChoices instance by its ID or all instances if ID is None.
    
    Args:
        SurgicalSafetyChecklistIdentityChoices_id (int, optional): ID of the SurgicalSafetyChecklistIdentityChoices to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if surgicalsafetychecklistidentitychoices_id is not None:
            record = SurgicalSafetyChecklistIdentityChoicesTemp.objects.get(pk=surgicalsafetychecklistidentitychoices_id,branch_id=branch_id)
            serializer = SurgicalSafetyChecklistIdentityChoicesTempSerializer(record).data
        else:
            obj = SurgicalSafetyChecklistIdentityChoicesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            print("obj##########", obj)
            mapping = WorkflowMapping.objects.filter(table_name__model_name__exact='SurgicalSafetyChecklistIdentityChoices',branch_id=branch_id)
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'SurgicalSafetyChecklistIdentityChoices').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'SurgicalSafetyChecklistIdentityChoices')
            live_data = SurgicalSafetyChecklistIdentityChoicesLiveSerializer(obj, many=True).data
            temp_data = SurgicalSafetyChecklistIdentityChoicesTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data       
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_surgicalsafetychecklistidentitychoices_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistIdentityChoicesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistIdentityChoicesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_surgicalsafetychecklistidentitychoices(surgicalsafetychecklistidentitychoices_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistIdentityChoicesTemp.objects.get(pk=surgicalsafetychecklistidentitychoices_id,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistIdentityChoicesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'surgicalsafetychecklistidentitychoices':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_surgicalsafetychecklistidentitychoices(surgicalsafetychecklistidentitychoices_id,model_name):
    """
    Deletes a SurgicalSafetyChecklistIdentityChoices instance with the given ID.
    
    Args:
        surgicalsafetychecklistidentitychoices_id (int): ID of the SurgicalSafetyChecklistIdentityChoices to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'SurgicalSafetyChecklistIdentityChoices', surgicalsafetychecklistidentitychoices_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, surgicalsafetychecklistidentitychoices_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=surgicalsafetychecklistidentitychoices_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = SurgicalSafetyChecklistIdentityChoicesLive.objects.get(pk=surgicalsafetychecklistidentitychoices_id,branch_id=branch_id)
            serializer = SurgicalSafetyChecklistIdentityChoicesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'SurgicalSafetyChecklistIdentityChoices', surgicalsafetychecklistidentitychoices_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'SurgicalSafetyChecklistIdentityChoices':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except SurgicalSafetyChecklistIdentityChoicesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_surgicalsafetychecklistidentitychoices_tempdata(surgicalsafetychecklistidentitychoices_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistIdentityChoicesTemp.objects.get(code=surgicalsafetychecklistidentitychoices_id,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistIdentityChoicesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_surgicalsafetychecklistidentitychoices_live(surgicalsafetychecklistidentitychoices_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistIdentityChoicesLive.objects.get(code=surgicalsafetychecklistidentitychoices_id,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistIdentityChoicesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_SurgicalSafetyChecklistIdentityChoices(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=SurgicalSafetyChecklistIdentityChoicesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except SurgicalSafetyChecklistIdentityChoicesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_SurgicalSafetyChecklistIdentityChoices(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=SurgicalSafetyChecklistIdentityChoicesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except SurgicalSafetyChecklistIdentityChoicesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_availabledayschedulemastertemp(doctor_id, dates_available, schedule_id_of_each_slot, time_slots):
    """
    Creates a AvailableDayScheduleMasterTemp instance with the provided data.
        Args:
        doctor_id, dates_available, schedule_id_of_each_slot, time_slots: Keyword arguments for AvailableDayScheduleMasterTemp fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'doctor_id': doctor_id,
			'dates_available': dates_available,
			'schedule_id_of_each_slot': schedule_id_of_each_slot,
			'time_slots': time_slots,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AvailableDayScheduleMasterTempTempSerializer(data=data_create)
        serializer_live=AvailableDayScheduleMasterTempLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AvailableDayScheduleMasterTemp'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_availabledayschedulemastertemp_temp(code,type,doctor_id=None, dates_available=None, schedule_id_of_each_slot=None, time_slots=None):
    """
    Updates a AvailableDayScheduleMasterTemp instance with the provided data.
    
    Args:
        availabledayschedulemastertemp_id (int): ID of the AvailableDayScheduleMasterTemp to update.
        doctor_id=None, dates_available=None, schedule_id_of_each_slot=None, time_slots=None: Keyword arguments for AvailableDayScheduleMasterTemp fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AvailableDayScheduleMasterTemp',code):

            existing_instance = AvailableDayScheduleMasterTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'doctor_id': doctor_id,
			'dates_available': dates_available,
			'schedule_id_of_each_slot': schedule_id_of_each_slot,
			'time_slots': time_slots,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AvailableDayScheduleMasterTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AvailableDayScheduleMasterTemp'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'doctor_id': doctor_id,
			'dates_available': dates_available,
			'schedule_id_of_each_slot': schedule_id_of_each_slot,
			'time_slots': time_slots,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AvailableDayScheduleMasterTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AvailableDayScheduleMasterTemp'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  AvailableDayScheduleMasterTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_availabledayschedulemastertemp(availabledayschedulemastertemp_id=None):
    """
    Retrieves and serializes a AvailableDayScheduleMasterTemp instance by its ID or all instances if ID is None.
    
    Args:
        AvailableDayScheduleMasterTemp_id (int, optional): ID of the AvailableDayScheduleMasterTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if availabledayschedulemastertemp_id is not None:
            record = AvailableDayScheduleMasterTempTemp.objects.get(pk=availabledayschedulemastertemp_id,branch_id=branch_id)
            serializer = AvailableDayScheduleMasterTempTempSerializer(record).data
        else:
            obj = AvailableDayScheduleMasterTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AvailableDayScheduleMasterTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AvailableDayScheduleMasterTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AvailableDayScheduleMasterTemp')
            live_data = AvailableDayScheduleMasterTempLiveSerializer(obj, many=True).data
            temp_data = AvailableDayScheduleMasterTempTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_availabledayschedulemastertemp_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AvailableDayScheduleMasterTempLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AvailableDayScheduleMasterTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_availabledayschedulemastertemp(availabledayschedulemastertemp_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AvailableDayScheduleMasterTempTemp.objects.get(pk=availabledayschedulemastertemp_id,branch_id=branch_id)
        serializer = AvailableDayScheduleMasterTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'availabledayschedulemastertemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_availabledayschedulemastertemp(availabledayschedulemastertemp_id,model_name):
    """
    Deletes a AvailableDayScheduleMasterTemp instance with the given ID.
    
    Args:
        availabledayschedulemastertemp_id (int): ID of the AvailableDayScheduleMasterTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AvailableDayScheduleMasterTemp', availabledayschedulemastertemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, availabledayschedulemastertemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=availabledayschedulemastertemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AvailableDayScheduleMasterTempLive.objects.get(pk=availabledayschedulemastertemp_id,branch_id=branch_id)
            serializer = AvailableDayScheduleMasterTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AvailableDayScheduleMasterTemp', availabledayschedulemastertemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AvailableDayScheduleMasterTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AvailableDayScheduleMasterTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_availabledayschedulemastertemp_tempdata(availabledayschedulemastertemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AvailableDayScheduleMasterTempTemp.objects.get(code=availabledayschedulemastertemp_id,branch_id=branch_id)
        serializer = AvailableDayScheduleMasterTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_availabledayschedulemastertemp_live(availabledayschedulemastertemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AvailableDayScheduleMasterTempLive.objects.get(code=availabledayschedulemastertemp_id,branch_id=branch_id)
        serializer = AvailableDayScheduleMasterTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AvailableDayScheduleMasterTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AvailableDayScheduleMasterTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AvailableDayScheduleMasterTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AvailableDayScheduleMasterTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AvailableDayScheduleMasterTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AvailableDayScheduleMasterTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_opdoctors(op_id, doctor_id, department, surgery_name):
    """
    Creates a OPDoctors instance with the provided data.
        Args:
        op_id, doctor_id, department, surgery_name: Keyword arguments for OPDoctors fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'op_id': op_id,
			'doctor_id': doctor_id,
			'department': department,
			'surgery_name': surgery_name,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = OPDoctorsTempSerializer(data=data_create)
        serializer_live=OPDoctorsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='OPDoctors'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_opdoctors_temp(code,type,op_id=None, doctor_id=None, department=None, surgery_name=None):
    """
    Updates a OPDoctors instance with the provided data.
    
    Args:
        opdoctors_id (int): ID of the OPDoctors to update.
        op_id=None, doctor_id=None, department=None, surgery_name=None: Keyword arguments for OPDoctors fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OPDoctors',code):

            existing_instance = OPDoctorsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'op_id': op_id,
			'doctor_id': doctor_id,
			'department': department,
			'surgery_name': surgery_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OPDoctorsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OPDoctors'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'op_id': op_id,
			'doctor_id': doctor_id,
			'department': department,
			'surgery_name': surgery_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OPDoctorsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OPDoctors'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  OPDoctorsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_opdoctors(opdoctors_id=None):
    """
    Retrieves and serializes a OPDoctors instance by its ID or all instances if ID is None.
    
    Args:
        OPDoctors_id (int, optional): ID of the OPDoctors to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if opdoctors_id is not None:
            record = OPDoctorsTemp.objects.get(pk=opdoctors_id,branch_id=branch_id)
            serializer = OPDoctorsTempSerializer(record).data
        else:
            obj = OPDoctorsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='OPDoctors')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'OPDoctors').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'OPDoctors')
            live_data = OPDoctorsLiveSerializer(obj, many=True).data
            temp_data = OPDoctorsTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opdoctors_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPDoctorsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = OPDoctorsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_opdoctors(opdoctors_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPDoctorsTemp.objects.get(pk=opdoctors_id,branch_id=branch_id)
        serializer = OPDoctorsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'opdoctors':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_opdoctors(opdoctors_id,model_name):
    """
    Deletes a OPDoctors instance with the given ID.
    
    Args:
        opdoctors_id (int): ID of the OPDoctors to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OPDoctors', opdoctors_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, opdoctors_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=opdoctors_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = OPDoctorsLive.objects.get(pk=opdoctors_id,branch_id=branch_id)
            serializer = OPDoctorsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'OPDoctors', opdoctors_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'OPDoctors':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except OPDoctorsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opdoctors_tempdata(opdoctors_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPDoctorsTemp.objects.get(code=opdoctors_id,branch_id=branch_id)
        serializer = OPDoctorsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_opdoctors_live(opdoctors_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPDoctorsLive.objects.get(code=opdoctors_id,branch_id=branch_id)
        serializer = OPDoctorsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_OPDoctors(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OPDoctorsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except OPDoctorsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_OPDoctors(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OPDoctorsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except OPDoctorsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_admittedotbooking(op_id, uhid, admission_id, date_operation, op_starttime, op_endtime, duration, surgery_name, op_theater, surgery_procedure, group, subgroup, operation_instruction, cancellation_reason, patient_status, voucher_status, booking_status):
    """
    Creates a AdmittedOTBooking instance with the provided data.
        Args:
        op_id, uhid, admission_id, date_operation, op_starttime, op_endtime, duration, surgery_name, op_theater, surgery_procedure, group, subgroup, operation_instruction, cancellation_reason, patient_status, voucher_status, booking_status: Keyword arguments for AdmittedOTBooking fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'op_id': op_id,
			'uhid': uhid,
			'admission_id': admission_id,
			'date_operation': date_operation,
			'op_starttime': op_starttime,
			'op_endtime': op_endtime,
			'duration': duration,
			'surgery_name': surgery_name,
			'op_theater': op_theater,
			'surgery_procedure': surgery_procedure,
			'group': group,
			'subgroup': subgroup,
			'operation_instruction': operation_instruction,
			'cancellation_reason': cancellation_reason,
			'patient_status': patient_status,
			'voucher_status': voucher_status,
			'booking_status': booking_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AdmittedOTBookingTempSerializer(data=data_create)
        serializer_live=AdmittedOTBookingLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AdmittedOTBooking'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_admittedotbooking_temp(code,type,op_id=None, uhid=None, admission_id=None, date_operation=None, op_starttime=None, op_endtime=None, duration=None, surgery_name=None, op_theater=None, surgery_procedure=None, group=None, subgroup=None, operation_instruction=None, cancellation_reason=None, patient_status=None, voucher_status=None, booking_status=None):
    """
    Updates a AdmittedOTBooking instance with the provided data.
    
    Args:
        admittedotbooking_id (int): ID of the AdmittedOTBooking to update.
        op_id=None, uhid=None, admission_id=None, date_operation=None, op_starttime=None, op_endtime=None, duration=None, surgery_name=None, op_theater=None, surgery_procedure=None, group=None, subgroup=None, operation_instruction=None, cancellation_reason=None, patient_status=None, voucher_status=None, booking_status=None: Keyword arguments for AdmittedOTBooking fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AdmittedOTBooking',code):

            existing_instance = AdmittedOTBookingTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'op_id': op_id,
			'uhid': uhid,
			'admission_id': admission_id,
			'date_operation': date_operation,
			'op_starttime': op_starttime,
			'op_endtime': op_endtime,
			'duration': duration,
			'surgery_name': surgery_name,
			'op_theater': op_theater,
			'surgery_procedure': surgery_procedure,
			'group': group,
			'subgroup': subgroup,
			'operation_instruction': operation_instruction,
			'cancellation_reason': cancellation_reason,
			'patient_status': patient_status,
			'voucher_status': voucher_status,
			'booking_status': booking_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmittedOTBookingTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmittedOTBooking'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'op_id': op_id,
			'uhid': uhid,
			'admission_id': admission_id,
			'date_operation': date_operation,
			'op_starttime': op_starttime,
			'op_endtime': op_endtime,
			'duration': duration,
			'surgery_name': surgery_name,
			'op_theater': op_theater,
			'surgery_procedure': surgery_procedure,
			'group': group,
			'subgroup': subgroup,
			'operation_instruction': operation_instruction,
			'cancellation_reason': cancellation_reason,
			'patient_status': patient_status,
			'voucher_status': voucher_status,
			'booking_status': booking_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmittedOTBookingTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmittedOTBooking'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  AdmittedOTBookingTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_admittedotbooking(admittedotbooking_id=None):
    """
    Retrieves and serializes a AdmittedOTBooking instance by its ID or all instances if ID is None.
    
    Args:
        AdmittedOTBooking_id (int, optional): ID of the AdmittedOTBooking to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if admittedotbooking_id is not None:
            record = AdmittedOTBookingTemp.objects.get(pk=admittedotbooking_id,branch_id=branch_id)
            serializer = AdmittedOTBookingTempSerializer(record).data
        else:
            obj = AdmittedOTBookingLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AdmittedOTBooking')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AdmittedOTBooking').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AdmittedOTBooking')
            live_data = AdmittedOTBookingLiveSerializer(obj, many=True).data
            temp_data = AdmittedOTBookingTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_admittedotbooking_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmittedOTBookingLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AdmittedOTBookingLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_admittedotbooking(admittedotbooking_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmittedOTBookingTemp.objects.get(pk=admittedotbooking_id,branch_id=branch_id)
        serializer = AdmittedOTBookingTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'admittedotbooking':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_admittedotbooking(admittedotbooking_id,model_name):
    """
    Deletes a AdmittedOTBooking instance with the given ID.
    
    Args:
        admittedotbooking_id (int): ID of the AdmittedOTBooking to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AdmittedOTBooking', admittedotbooking_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, admittedotbooking_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=admittedotbooking_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AdmittedOTBookingLive.objects.get(pk=admittedotbooking_id,branch_id=branch_id)
            serializer = AdmittedOTBookingLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AdmittedOTBooking', admittedotbooking_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AdmittedOTBooking':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AdmittedOTBookingLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_admittedotbooking_tempdata(admittedotbooking_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmittedOTBookingTemp.objects.get(code=admittedotbooking_id,branch_id=branch_id)
        serializer = AdmittedOTBookingTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_admittedotbooking_live(admittedotbooking_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmittedOTBookingLive.objects.get(code=admittedotbooking_id,branch_id=branch_id)
        serializer = AdmittedOTBookingLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AdmittedOTBooking(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmittedOTBookingTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AdmittedOTBookingTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AdmittedOTBooking(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmittedOTBookingLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AdmittedOTBookingTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from ot.models import *


def create_surgicalsafetychecklist(uhid, admission_id, diagnosis, date_of_time_surgery, identity, remark_identity, site_marketing, remark_site_marketing, procedure, remark_procedure, consent, remark_consent, anaesthesia_safety, remark_anaesthesia_safety, pulse_oxidate, remark_pulse_oxidate, patient_have_allergy, remark_patient_have_allergy, difficult_airways, remark_difficult_airways, risk_of, remark_risk_of, conform_all_team, remark_conform_all_team, patient, remark_patient, site, remark_site, procedure_surgeon, remark_procedure_surgeon, unexpected_steps, remark_unexpected_steps, operation_duration, remark_operation_duration, anticipated, remark_anticipated, specific_patient_concerns, remark_specific_patient_concerns, sterility, remark_sterility, equipments_received, remark_equipments_received, antibiotics_prophylaxis, remark_antibiotics_prophylaxis, essential_imaging, remark_essential_imaging, procedure_done, remark_procedure_done, instrument_sponge, remark_instrument_sponge, specimen_is_labeled, remark_specimen_is_labeled, equipment_problems, remark_equipment_problems, surgeon_anaesthesia_professiona, remark_surgeon_anaesthesia_professiona):
    """
    Creates a SurgicalSafetyChecklist instance with the provided data.
        Args:
        uhid, admission_id, diagnosis, date_of_time_surgery, identity, remark_identity, site_marketing, remark_site_marketing, procedure, remark_procedure, consent, remark_consent, anaesthesia_safety, remark_anaesthesia_safety, pulse_oxidate, remark_pulse_oxidate, patient_have_allergy, remark_patient_have_allergy, difficult_airways, remark_difficult_airways, risk_of, remark_risk_of, conform_all_team, remark_conform_all_team, patient, remark_patient, site, remark_site, procedure_surgeon, remark_procedure_surgeon, unexpected_steps, remark_unexpected_steps, operation_duration, remark_operation_duration, anticipated, remark_anticipated, specific_patient_concerns, remark_specific_patient_concerns, sterility, remark_sterility, equipments_received, remark_equipments_received, antibiotics_prophylaxis, remark_antibiotics_prophylaxis, essential_imaging, remark_essential_imaging, procedure_done, remark_procedure_done, instrument_sponge, remark_instrument_sponge, specimen_is_labeled, remark_specimen_is_labeled, equipment_problems, remark_equipment_problems, surgeon_anaesthesia_professiona, remark_surgeon_anaesthesia_professiona: Keyword arguments for SurgicalSafetyChecklist fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'admission_id': admission_id,
			'diagnosis': diagnosis,
			'date_of_time_surgery': date_of_time_surgery,
			'identity': identity,
			'remark_identity': remark_identity,
			'site_marketing': site_marketing,
			'remark_site_marketing': remark_site_marketing,
			'procedure': procedure,
			'remark_procedure': remark_procedure,
			'consent': consent,
			'remark_consent': remark_consent,
			'anaesthesia_safety': anaesthesia_safety,
			'remark_anaesthesia_safety': remark_anaesthesia_safety,
			'pulse_oxidate': pulse_oxidate,
			'remark_pulse_oxidate': remark_pulse_oxidate,
			'patient_have_allergy': patient_have_allergy,
			'remark_patient_have_allergy': remark_patient_have_allergy,
			'difficult_airways': difficult_airways,
			'remark_difficult_airways': remark_difficult_airways,
			'risk_of': risk_of,
			'remark_risk_of': remark_risk_of,
			'conform_all_team': conform_all_team,
			'remark_conform_all_team': remark_conform_all_team,
			'patient': patient,
			'remark_patient': remark_patient,
			'site': site,
			'remark_site': remark_site,
			'procedure_surgeon': procedure_surgeon,
			'remark_procedure_surgeon': remark_procedure_surgeon,
			'unexpected_steps': unexpected_steps,
			'remark_unexpected_steps': remark_unexpected_steps,
			'operation_duration': operation_duration,
			'remark_operation_duration': remark_operation_duration,
			'anticipated': anticipated,
			'remark_anticipated': remark_anticipated,
			'specific_patient_concerns': specific_patient_concerns,
			'remark_specific_patient_concerns': remark_specific_patient_concerns,
			'sterility': sterility,
			'remark_sterility': remark_sterility,
			'equipments_received': equipments_received,
			'remark_equipments_received': remark_equipments_received,
			'antibiotics_prophylaxis': antibiotics_prophylaxis,
			'remark_antibiotics_prophylaxis': remark_antibiotics_prophylaxis,
			'essential_imaging': essential_imaging,
			'remark_essential_imaging': remark_essential_imaging,
			'procedure_done': procedure_done,
			'remark_procedure_done': remark_procedure_done,
			'instrument_sponge': instrument_sponge,
			'remark_instrument_sponge': remark_instrument_sponge,
			'specimen_is_labeled': specimen_is_labeled,
			'remark_specimen_is_labeled': remark_specimen_is_labeled,
			'equipment_problems': equipment_problems,
			'remark_equipment_problems': remark_equipment_problems,
			'surgeon_anaesthesia_professiona': surgeon_anaesthesia_professiona,
			'remark_surgeon_anaesthesia_professiona': remark_surgeon_anaesthesia_professiona,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = SurgicalSafetyChecklistTempSerializer(data=data_create)
        serializer_live=SurgicalSafetyChecklistLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='SurgicalSafetyChecklist'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_surgicalsafetychecklist_temp(code,type,uhid=None, admission_id=None, diagnosis=None, date_of_time_surgery=None, identity=None, remark_identity=None, site_marketing=None, remark_site_marketing=None, procedure=None, remark_procedure=None, consent=None, remark_consent=None, anaesthesia_safety=None, remark_anaesthesia_safety=None, pulse_oxidate=None, remark_pulse_oxidate=None, patient_have_allergy=None, remark_patient_have_allergy=None, difficult_airways=None, remark_difficult_airways=None, risk_of=None, remark_risk_of=None, conform_all_team=None, remark_conform_all_team=None, patient=None, remark_patient=None, site=None, remark_site=None, procedure_surgeon=None, remark_procedure_surgeon=None, unexpected_steps=None, remark_unexpected_steps=None, operation_duration=None, remark_operation_duration=None, anticipated=None, remark_anticipated=None, specific_patient_concerns=None, remark_specific_patient_concerns=None, sterility=None, remark_sterility=None, equipments_received=None, remark_equipments_received=None, antibiotics_prophylaxis=None, remark_antibiotics_prophylaxis=None, essential_imaging=None, remark_essential_imaging=None, procedure_done=None, remark_procedure_done=None, instrument_sponge=None, remark_instrument_sponge=None, specimen_is_labeled=None, remark_specimen_is_labeled=None, equipment_problems=None, remark_equipment_problems=None, surgeon_anaesthesia_professiona=None, remark_surgeon_anaesthesia_professiona=None):
    """
    Updates a SurgicalSafetyChecklist instance with the provided data.
    
    Args:
        surgicalsafetychecklist_id (int): ID of the SurgicalSafetyChecklist to update.
        uhid=None, admission_id=None, diagnosis=None, date_of_time_surgery=None, identity=None, remark_identity=None, site_marketing=None, remark_site_marketing=None, procedure=None, remark_procedure=None, consent=None, remark_consent=None, anaesthesia_safety=None, remark_anaesthesia_safety=None, pulse_oxidate=None, remark_pulse_oxidate=None, patient_have_allergy=None, remark_patient_have_allergy=None, difficult_airways=None, remark_difficult_airways=None, risk_of=None, remark_risk_of=None, conform_all_team=None, remark_conform_all_team=None, patient=None, remark_patient=None, site=None, remark_site=None, procedure_surgeon=None, remark_procedure_surgeon=None, unexpected_steps=None, remark_unexpected_steps=None, operation_duration=None, remark_operation_duration=None, anticipated=None, remark_anticipated=None, specific_patient_concerns=None, remark_specific_patient_concerns=None, sterility=None, remark_sterility=None, equipments_received=None, remark_equipments_received=None, antibiotics_prophylaxis=None, remark_antibiotics_prophylaxis=None, essential_imaging=None, remark_essential_imaging=None, procedure_done=None, remark_procedure_done=None, instrument_sponge=None, remark_instrument_sponge=None, specimen_is_labeled=None, remark_specimen_is_labeled=None, equipment_problems=None, remark_equipment_problems=None, surgeon_anaesthesia_professiona=None, remark_surgeon_anaesthesia_professiona=None: Keyword arguments for SurgicalSafetyChecklist fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'SurgicalSafetyChecklist',code):

            existing_instance = SurgicalSafetyChecklistTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'diagnosis': diagnosis,
			'date_of_time_surgery': date_of_time_surgery,
			'identity': identity,
			'remark_identity': remark_identity,
			'site_marketing': site_marketing,
			'remark_site_marketing': remark_site_marketing,
			'procedure': procedure,
			'remark_procedure': remark_procedure,
			'consent': consent,
			'remark_consent': remark_consent,
			'anaesthesia_safety': anaesthesia_safety,
			'remark_anaesthesia_safety': remark_anaesthesia_safety,
			'pulse_oxidate': pulse_oxidate,
			'remark_pulse_oxidate': remark_pulse_oxidate,
			'patient_have_allergy': patient_have_allergy,
			'remark_patient_have_allergy': remark_patient_have_allergy,
			'difficult_airways': difficult_airways,
			'remark_difficult_airways': remark_difficult_airways,
			'risk_of': risk_of,
			'remark_risk_of': remark_risk_of,
			'conform_all_team': conform_all_team,
			'remark_conform_all_team': remark_conform_all_team,
			'patient': patient,
			'remark_patient': remark_patient,
			'site': site,
			'remark_site': remark_site,
			'procedure_surgeon': procedure_surgeon,
			'remark_procedure_surgeon': remark_procedure_surgeon,
			'unexpected_steps': unexpected_steps,
			'remark_unexpected_steps': remark_unexpected_steps,
			'operation_duration': operation_duration,
			'remark_operation_duration': remark_operation_duration,
			'anticipated': anticipated,
			'remark_anticipated': remark_anticipated,
			'specific_patient_concerns': specific_patient_concerns,
			'remark_specific_patient_concerns': remark_specific_patient_concerns,
			'sterility': sterility,
			'remark_sterility': remark_sterility,
			'equipments_received': equipments_received,
			'remark_equipments_received': remark_equipments_received,
			'antibiotics_prophylaxis': antibiotics_prophylaxis,
			'remark_antibiotics_prophylaxis': remark_antibiotics_prophylaxis,
			'essential_imaging': essential_imaging,
			'remark_essential_imaging': remark_essential_imaging,
			'procedure_done': procedure_done,
			'remark_procedure_done': remark_procedure_done,
			'instrument_sponge': instrument_sponge,
			'remark_instrument_sponge': remark_instrument_sponge,
			'specimen_is_labeled': specimen_is_labeled,
			'remark_specimen_is_labeled': remark_specimen_is_labeled,
			'equipment_problems': equipment_problems,
			'remark_equipment_problems': remark_equipment_problems,
			'surgeon_anaesthesia_professiona': surgeon_anaesthesia_professiona,
			'remark_surgeon_anaesthesia_professiona': remark_surgeon_anaesthesia_professiona,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = SurgicalSafetyChecklistTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='SurgicalSafetyChecklist'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'diagnosis': diagnosis,
			'date_of_time_surgery': date_of_time_surgery,
			'identity': identity,
			'remark_identity': remark_identity,
			'site_marketing': site_marketing,
			'remark_site_marketing': remark_site_marketing,
			'procedure': procedure,
			'remark_procedure': remark_procedure,
			'consent': consent,
			'remark_consent': remark_consent,
			'anaesthesia_safety': anaesthesia_safety,
			'remark_anaesthesia_safety': remark_anaesthesia_safety,
			'pulse_oxidate': pulse_oxidate,
			'remark_pulse_oxidate': remark_pulse_oxidate,
			'patient_have_allergy': patient_have_allergy,
			'remark_patient_have_allergy': remark_patient_have_allergy,
			'difficult_airways': difficult_airways,
			'remark_difficult_airways': remark_difficult_airways,
			'risk_of': risk_of,
			'remark_risk_of': remark_risk_of,
			'conform_all_team': conform_all_team,
			'remark_conform_all_team': remark_conform_all_team,
			'patient': patient,
			'remark_patient': remark_patient,
			'site': site,
			'remark_site': remark_site,
			'procedure_surgeon': procedure_surgeon,
			'remark_procedure_surgeon': remark_procedure_surgeon,
			'unexpected_steps': unexpected_steps,
			'remark_unexpected_steps': remark_unexpected_steps,
			'operation_duration': operation_duration,
			'remark_operation_duration': remark_operation_duration,
			'anticipated': anticipated,
			'remark_anticipated': remark_anticipated,
			'specific_patient_concerns': specific_patient_concerns,
			'remark_specific_patient_concerns': remark_specific_patient_concerns,
			'sterility': sterility,
			'remark_sterility': remark_sterility,
			'equipments_received': equipments_received,
			'remark_equipments_received': remark_equipments_received,
			'antibiotics_prophylaxis': antibiotics_prophylaxis,
			'remark_antibiotics_prophylaxis': remark_antibiotics_prophylaxis,
			'essential_imaging': essential_imaging,
			'remark_essential_imaging': remark_essential_imaging,
			'procedure_done': procedure_done,
			'remark_procedure_done': remark_procedure_done,
			'instrument_sponge': instrument_sponge,
			'remark_instrument_sponge': remark_instrument_sponge,
			'specimen_is_labeled': specimen_is_labeled,
			'remark_specimen_is_labeled': remark_specimen_is_labeled,
			'equipment_problems': equipment_problems,
			'remark_equipment_problems': remark_equipment_problems,
			'surgeon_anaesthesia_professiona': surgeon_anaesthesia_professiona,
			'remark_surgeon_anaesthesia_professiona': remark_surgeon_anaesthesia_professiona,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = SurgicalSafetyChecklistTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='SurgicalSafetyChecklist'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  SurgicalSafetyChecklistTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_surgicalsafetychecklist(surgicalsafetychecklist_id=None):
    """
    Retrieves and serializes a SurgicalSafetyChecklist instance by its ID or all instances if ID is None.
    
    Args:
        SurgicalSafetyChecklist_id (int, optional): ID of the SurgicalSafetyChecklist to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if surgicalsafetychecklist_id is not None:
            record = SurgicalSafetyChecklistTemp.objects.get(pk=surgicalsafetychecklist_id,branch_id=branch_id)
            serializer = SurgicalSafetyChecklistTempSerializer(record).data
        else:
            obj = SurgicalSafetyChecklistLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='SurgicalSafetyChecklist')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'SurgicalSafetyChecklist').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'SurgicalSafetyChecklist')
            live_data = SurgicalSafetyChecklistLiveSerializer(obj, many=True).data
            temp_data = SurgicalSafetyChecklistTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_surgicalsafetychecklist_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistLive.objects.get(pk=code,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_surgicalsafetychecklist(surgicalsafetychecklist_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistTemp.objects.get(pk=surgicalsafetychecklist_id,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'surgicalsafetychecklist':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_surgicalsafetychecklist(surgicalsafetychecklist_id,model_name):
    """
    Deletes a SurgicalSafetyChecklist instance with the given ID.
    
    Args:
        surgicalsafetychecklist_id (int): ID of the SurgicalSafetyChecklist to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'SurgicalSafetyChecklist', surgicalsafetychecklist_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, surgicalsafetychecklist_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=surgicalsafetychecklist_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = SurgicalSafetyChecklistLive.objects.get(pk=surgicalsafetychecklist_id,branch_id=branch_id)
            serializer = SurgicalSafetyChecklistLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'SurgicalSafetyChecklist', surgicalsafetychecklist_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'SurgicalSafetyChecklist':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except SurgicalSafetyChecklistLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_surgicalsafetychecklist_tempdata(surgicalsafetychecklist_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistTemp.objects.get(code=surgicalsafetychecklist_id,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_surgicalsafetychecklist_live(surgicalsafetychecklist_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SurgicalSafetyChecklistLive.objects.get(code=surgicalsafetychecklist_id,branch_id=branch_id)
        serializer = SurgicalSafetyChecklistLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_SurgicalSafetyChecklist(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=SurgicalSafetyChecklistTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except SurgicalSafetyChecklistTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_SurgicalSafetyChecklist(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=SurgicalSafetyChecklistLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except SurgicalSafetyChecklistTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from ot.models import *
from master.models import *


def create_clinicalnotes(uhid, admission_id, op_id, consultant, template1, template2, medication_adm, chest, cvs, temperature, blood_pressure, select1, select2):
    """
    Creates a ClinicalNotes instance with the provided data.
        Args:
        uhid, admission_id, op_id, consultant, template1, template2, medication_adm, chest, cvs, temperature, blood_pressure, select1, select2: Keyword arguments for ClinicalNotes fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'consultant': consultant,
			'template1': template1,
			'template2': template2,
			'medication_adm': medication_adm,
			'chest': chest,
			'cvs': cvs,
			'temperature': temperature,
			'blood_pressure': blood_pressure,
			'select1': select1,
			'select2': select2,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ClinicalNotesTempSerializer(data=data_create)
        serializer_live=ClinicalNotesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ClinicalNotes'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_clinicalnotes_temp(code,type,uhid=None, admission_id=None, op_id=None, consultant=None, template1=None, template2=None, medication_adm=None, chest=None, cvs=None, temperature=None, blood_pressure=None, select1=None, select2=None):
    """
    Updates a ClinicalNotes instance with the provided data.
    
    Args:
        clinicalnotes_id (int): ID of the ClinicalNotes to update.
        uhid=None, admission_id=None, op_id=None, consultant=None, template1=None, template2=None, medication_adm=None, chest=None, cvs=None, temperature=None, blood_pressure=None, select1=None, select2=None: Keyword arguments for ClinicalNotes fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ClinicalNotes',code):

            existing_instance = ClinicalNotesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'consultant': consultant,
			'template1': template1,
			'template2': template2,
			'medication_adm': medication_adm,
			'chest': chest,
			'cvs': cvs,
			'temperature': temperature,
			'blood_pressure': blood_pressure,
			'select1': select1,
			'select2': select2,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ClinicalNotesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ClinicalNotes'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'consultant': consultant,
			'template1': template1,
			'template2': template2,
			'medication_adm': medication_adm,
			'chest': chest,
			'cvs': cvs,
			'temperature': temperature,
			'blood_pressure': blood_pressure,
			'select1': select1,
			'select2': select2,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ClinicalNotesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ClinicalNotes'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  ClinicalNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_clinicalnotes(clinicalnotes_id=None):
    """
    Retrieves and serializes a ClinicalNotes instance by its ID or all instances if ID is None.
    
    Args:
        ClinicalNotes_id (int, optional): ID of the ClinicalNotes to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if clinicalnotes_id is not None:
            record = ClinicalNotesTemp.objects.get(pk=clinicalnotes_id,branch_id=branch_id)
            serializer = ClinicalNotesTempSerializer(record).data
        else:
            obj = ClinicalNotesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ClinicalNotes')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ClinicalNotes').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ClinicalNotes')
            live_data = ClinicalNotesLiveSerializer(obj, many=True).data
            temp_data = ClinicalNotesTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_clinicalnotes_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ClinicalNotesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ClinicalNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_clinicalnotes(clinicalnotes_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ClinicalNotesTemp.objects.get(pk=clinicalnotes_id,branch_id=branch_id)
        serializer = ClinicalNotesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'clinicalnotes':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_clinicalnotes(clinicalnotes_id,model_name):
    """
    Deletes a ClinicalNotes instance with the given ID.
    
    Args:
        clinicalnotes_id (int): ID of the ClinicalNotes to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ClinicalNotes', clinicalnotes_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, clinicalnotes_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=clinicalnotes_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ClinicalNotesLive.objects.get(pk=clinicalnotes_id,branch_id=branch_id)
            serializer = ClinicalNotesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ClinicalNotes', clinicalnotes_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ClinicalNotes':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ClinicalNotesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_clinicalnotes_tempdata(clinicalnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ClinicalNotesTemp.objects.get(code=clinicalnotes_id,branch_id=branch_id)
        serializer = ClinicalNotesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_clinicalnotes_live(clinicalnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ClinicalNotesLive.objects.get(code=clinicalnotes_id,branch_id=branch_id)
        serializer = ClinicalNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ClinicalNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ClinicalNotesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ClinicalNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ClinicalNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ClinicalNotesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ClinicalNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from ot.models import *
from master.models import *


def create_consultantnotes(uhid, admission_id, op_id, date, consultant, notes, user):
    """
    Creates a ConsultantNotes instance with the provided data.
        Args:
        uhid, admission_id, op_id, date, consultant, notes, user: Keyword arguments for ConsultantNotes fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'date': date,
			'consultant': consultant,
			'notes': notes,
			'user': user,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ConsultantNotesTempSerializer(data=data_create)
        serializer_live=ConsultantNotesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ConsultantNotes'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_consultantnotes_temp(code,type,uhid=None, admission_id=None, op_id=None, date=None, consultant=None, notes=None, user=None):
    """
    Updates a ConsultantNotes instance with the provided data.
    
    Args:
        consultantnotes_id (int): ID of the ConsultantNotes to update.
        uhid=None, admission_id=None, op_id=None, date=None, consultant=None, notes=None, user=None: Keyword arguments for ConsultantNotes fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ConsultantNotes',code):

            existing_instance = ConsultantNotesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'date': date,
			'consultant': consultant,
			'notes': notes,
			'user': user,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsultantNotesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsultantNotes'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'date': date,
			'consultant': consultant,
			'notes': notes,
			'user': user,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsultantNotesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsultantNotes'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  ConsultantNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_consultantnotes(consultantnotes_id=None):
    """
    Retrieves and serializes a ConsultantNotes instance by its ID or all instances if ID is None.
    
    Args:
        ConsultantNotes_id (int, optional): ID of the ConsultantNotes to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if consultantnotes_id is not None:
            record = ConsultantNotesTemp.objects.get(pk=consultantnotes_id,branch_id=branch_id)
            serializer = ConsultantNotesTempSerializer(record).data
        else:
            obj = ConsultantNotesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ConsultantNotes')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ConsultantNotes').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ConsultantNotes')
            live_data = ConsultantNotesLiveSerializer(obj, many=True).data
            temp_data = ConsultantNotesTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_consultantnotes_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultantNotesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ConsultantNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_consultantnotes(consultantnotes_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultantNotesTemp.objects.get(pk=consultantnotes_id,branch_id=branch_id)
        serializer = ConsultantNotesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'consultantnotes':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_consultantnotes(consultantnotes_id,model_name):
    """
    Deletes a ConsultantNotes instance with the given ID.
    
    Args:
        consultantnotes_id (int): ID of the ConsultantNotes to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ConsultantNotes', consultantnotes_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, consultantnotes_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=consultantnotes_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ConsultantNotesLive.objects.get(pk=consultantnotes_id,branch_id=branch_id)
            serializer = ConsultantNotesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ConsultantNotes', consultantnotes_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ConsultantNotes':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ConsultantNotesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_consultantnotes_tempdata(consultantnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultantNotesTemp.objects.get(code=consultantnotes_id,branch_id=branch_id)
        serializer = ConsultantNotesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_consultantnotes_live(consultantnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultantNotesLive.objects.get(code=consultantnotes_id,branch_id=branch_id)
        serializer = ConsultantNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ConsultantNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsultantNotesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ConsultantNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ConsultantNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsultantNotesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ConsultantNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from ot.models import *
from master.models import *


def create_nursenotes(uhid, admission_id, op_id, consultant, subjective, objective, assessment, plan):
    """
    Creates a NurseNotes instance with the provided data.
        Args:
        uhid, admission_id, op_id, consultant, subjective, objective, assessment, plan: Keyword arguments for NurseNotes fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'consultant': consultant,
			'subjective': subjective,
			'objective': objective,
			'assessment': assessment,
			'plan': plan,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = NurseNotesTempSerializer(data=data_create)
        serializer_live=NurseNotesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='NurseNotes'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_nursenotes_temp(code,type,uhid=None, admission_id=None, op_id=None, consultant=None, subjective=None, objective=None, assessment=None, plan=None):
    """
    Updates a NurseNotes instance with the provided data.
    
    Args:
        nursenotes_id (int): ID of the NurseNotes to update.
        uhid=None, admission_id=None, op_id=None, consultant=None, subjective=None, objective=None, assessment=None, plan=None: Keyword arguments for NurseNotes fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'NurseNotes',code):

            existing_instance = NurseNotesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'consultant': consultant,
			'subjective': subjective,
			'objective': objective,
			'assessment': assessment,
			'plan': plan,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = NurseNotesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='NurseNotes'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'consultant': consultant,
			'subjective': subjective,
			'objective': objective,
			'assessment': assessment,
			'plan': plan,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = NurseNotesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='NurseNotes'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  NurseNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_nursenotes(nursenotes_id=None):
    """
    Retrieves and serializes a NurseNotes instance by its ID or all instances if ID is None.
    
    Args:
        NurseNotes_id (int, optional): ID of the NurseNotes to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if nursenotes_id is not None:
            record = NurseNotesTemp.objects.get(pk=nursenotes_id,branch_id=branch_id)
            serializer = NurseNotesTempSerializer(record).data
        else:
            obj = NurseNotesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='NurseNotes')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'NurseNotes').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'NurseNotes')
            live_data = NurseNotesLiveSerializer(obj, many=True).data
            temp_data = NurseNotesTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_nursenotes_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NurseNotesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = NurseNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_nursenotes(nursenotes_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NurseNotesTemp.objects.get(pk=nursenotes_id,branch_id=branch_id)
        serializer = NurseNotesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'nursenotes':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_nursenotes(nursenotes_id,model_name):
    """
    Deletes a NurseNotes instance with the given ID.
    
    Args:
        nursenotes_id (int): ID of the NurseNotes to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'NurseNotes', nursenotes_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, nursenotes_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=nursenotes_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = NurseNotesLive.objects.get(pk=nursenotes_id,branch_id=branch_id)
            serializer = NurseNotesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'NurseNotes', nursenotes_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'NurseNotes':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except NurseNotesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_nursenotes_tempdata(nursenotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NurseNotesTemp.objects.get(code=nursenotes_id,branch_id=branch_id)
        serializer = NurseNotesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_nursenotes_live(nursenotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NurseNotesLive.objects.get(code=nursenotes_id,branch_id=branch_id)
        serializer = NurseNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_NurseNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=NurseNotesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except NurseNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_NurseNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=NurseNotesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except NurseNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from ot.models import *


def create_postanaesthesiamonitoringrecordsheet(uhid, admission_id, op_id, time, diagnosis, name_of_procedure, name_of_anaesthetist, awake_alert_asleep, heart_rate, blood_pressure, respiration_rate, pulse_rate, sp02, iv_fluids, responsiveness, nausea_emesis, shifting, transfer_note, other_notes):
    """
    Creates a PostAnaesthesiaMonitoringRecordsheet instance with the provided data.
        Args:
        uhid, admission_id, op_id, time, diagnosis, name_of_procedure, name_of_anaesthetist, awake_alert_asleep, heart_rate, blood_pressure, respiration_rate, pulse_rate, sp02, iv_fluids, responsiveness, nausea_emesis, shifting, transfer_note, other_notes: Keyword arguments for PostAnaesthesiaMonitoringRecordsheet fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'time': time,
			'diagnosis': diagnosis,
			'name_of_procedure': name_of_procedure,
			'name_of_anaesthetist': name_of_anaesthetist,
			'awake_alert_asleep': awake_alert_asleep,
			'heart_rate': heart_rate,
			'blood_pressure': blood_pressure,
			'respiration_rate': respiration_rate,
			'pulse_rate': pulse_rate,
			'sp02': sp02,
			'iv_fluids': iv_fluids,
			'responsiveness': responsiveness,
			'nausea_emesis': nausea_emesis,
			'shifting': shifting,
			'transfer_note': transfer_note,
			'other_notes': other_notes,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PostAnaesthesiaMonitoringRecordsheetTempSerializer(data=data_create)
        serializer_live=PostAnaesthesiaMonitoringRecordsheetLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PostAnaesthesiaMonitoringRecordsheet'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_postanaesthesiamonitoringrecordsheet_temp(code,type,uhid=None, admission_id=None, op_id=None, time=None, diagnosis=None, name_of_procedure=None, name_of_anaesthetist=None, awake_alert_asleep=None, heart_rate=None, blood_pressure=None, respiration_rate=None, pulse_rate=None, sp02=None, iv_fluids=None, responsiveness=None, nausea_emesis=None, shifting=None, transfer_note=None, other_notes=None):
    """
    Updates a PostAnaesthesiaMonitoringRecordsheet instance with the provided data.
    
    Args:
        postanaesthesiamonitoringrecordsheet_id (int): ID of the PostAnaesthesiaMonitoringRecordsheet to update.
        uhid=None, admission_id=None, op_id=None, time=None, diagnosis=None, name_of_procedure=None, name_of_anaesthetist=None, awake_alert_asleep=None, heart_rate=None, blood_pressure=None, respiration_rate=None, pulse_rate=None, sp02=None, iv_fluids=None, responsiveness=None, nausea_emesis=None, shifting=None, transfer_note=None, other_notes=None: Keyword arguments for PostAnaesthesiaMonitoringRecordsheet fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PostAnaesthesiaMonitoringRecordsheet',code):

            existing_instance = PostAnaesthesiaMonitoringRecordsheetTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'time': time,
			'diagnosis': diagnosis,
			'name_of_procedure': name_of_procedure,
			'name_of_anaesthetist': name_of_anaesthetist,
			'awake_alert_asleep': awake_alert_asleep,
			'heart_rate': heart_rate,
			'blood_pressure': blood_pressure,
			'respiration_rate': respiration_rate,
			'pulse_rate': pulse_rate,
			'sp02': sp02,
			'iv_fluids': iv_fluids,
			'responsiveness': responsiveness,
			'nausea_emesis': nausea_emesis,
			'shifting': shifting,
			'transfer_note': transfer_note,
			'other_notes': other_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PostAnaesthesiaMonitoringRecordsheetTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PostAnaesthesiaMonitoringRecordsheet'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'time': time,
			'diagnosis': diagnosis,
			'name_of_procedure': name_of_procedure,
			'name_of_anaesthetist': name_of_anaesthetist,
			'awake_alert_asleep': awake_alert_asleep,
			'heart_rate': heart_rate,
			'blood_pressure': blood_pressure,
			'respiration_rate': respiration_rate,
			'pulse_rate': pulse_rate,
			'sp02': sp02,
			'iv_fluids': iv_fluids,
			'responsiveness': responsiveness,
			'nausea_emesis': nausea_emesis,
			'shifting': shifting,
			'transfer_note': transfer_note,
			'other_notes': other_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PostAnaesthesiaMonitoringRecordsheetTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PostAnaesthesiaMonitoringRecordsheet'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  PostAnaesthesiaMonitoringRecordsheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_postanaesthesiamonitoringrecordsheet(postanaesthesiamonitoringrecordsheet_id=None):
    """
    Retrieves and serializes a PostAnaesthesiaMonitoringRecordsheet instance by its ID or all instances if ID is None.
    
    Args:
        PostAnaesthesiaMonitoringRecordsheet_id (int, optional): ID of the PostAnaesthesiaMonitoringRecordsheet to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if postanaesthesiamonitoringrecordsheet_id is not None:
            record = PostAnaesthesiaMonitoringRecordsheetTemp.objects.get(pk=postanaesthesiamonitoringrecordsheet_id,branch_id=branch_id)
            serializer = PostAnaesthesiaMonitoringRecordsheetTempSerializer(record).data
        else:
            obj = PostAnaesthesiaMonitoringRecordsheetLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PostAnaesthesiaMonitoringRecordsheet')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PostAnaesthesiaMonitoringRecordsheet').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PostAnaesthesiaMonitoringRecordsheet')
            live_data = PostAnaesthesiaMonitoringRecordsheetLiveSerializer(obj, many=True).data
            temp_data = PostAnaesthesiaMonitoringRecordsheetTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_postanaesthesiamonitoringrecordsheet_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostAnaesthesiaMonitoringRecordsheetLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PostAnaesthesiaMonitoringRecordsheetLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_postanaesthesiamonitoringrecordsheet(postanaesthesiamonitoringrecordsheet_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostAnaesthesiaMonitoringRecordsheetTemp.objects.get(pk=postanaesthesiamonitoringrecordsheet_id,branch_id=branch_id)
        serializer = PostAnaesthesiaMonitoringRecordsheetTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'postanaesthesiamonitoringrecordsheet':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_postanaesthesiamonitoringrecordsheet(postanaesthesiamonitoringrecordsheet_id,model_name):
    """
    Deletes a PostAnaesthesiaMonitoringRecordsheet instance with the given ID.
    
    Args:
        postanaesthesiamonitoringrecordsheet_id (int): ID of the PostAnaesthesiaMonitoringRecordsheet to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PostAnaesthesiaMonitoringRecordsheet', postanaesthesiamonitoringrecordsheet_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, postanaesthesiamonitoringrecordsheet_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=postanaesthesiamonitoringrecordsheet_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PostAnaesthesiaMonitoringRecordsheetLive.objects.get(pk=postanaesthesiamonitoringrecordsheet_id,branch_id=branch_id)
            serializer = PostAnaesthesiaMonitoringRecordsheetLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PostAnaesthesiaMonitoringRecordsheet', postanaesthesiamonitoringrecordsheet_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PostAnaesthesiaMonitoringRecordsheet':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PostAnaesthesiaMonitoringRecordsheetLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_postanaesthesiamonitoringrecordsheet_tempdata(postanaesthesiamonitoringrecordsheet_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostAnaesthesiaMonitoringRecordsheetTemp.objects.get(code=postanaesthesiamonitoringrecordsheet_id,branch_id=branch_id)
        serializer = PostAnaesthesiaMonitoringRecordsheetTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_postanaesthesiamonitoringrecordsheet_live(postanaesthesiamonitoringrecordsheet_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostAnaesthesiaMonitoringRecordsheetLive.objects.get(code=postanaesthesiamonitoringrecordsheet_id,branch_id=branch_id)
        serializer = PostAnaesthesiaMonitoringRecordsheetLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PostAnaesthesiaMonitoringRecordsheet(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PostAnaesthesiaMonitoringRecordsheetTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PostAnaesthesiaMonitoringRecordsheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PostAnaesthesiaMonitoringRecordsheet(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PostAnaesthesiaMonitoringRecordsheetLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PostAnaesthesiaMonitoringRecordsheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from ot.models import *


def create_preoperating(uhid, admission_id, op_id, diagnosis, code_of_surgery, name_of_surgery, anaesthesia_planned, pre_op_medications_given, patient_npo_since_date_time, consents, pac_done, isolation_required, vital_signs, bp, hr, consciousness, temp, resp, spo2):
    """
    Creates a PreOperating instance with the provided data.
        Args:
        uhid, admission_id, op_id, diagnosis, code_of_surgery, name_of_surgery, anaesthesia_planned, pre_op_medications_given, patient_npo_since_date_time, consents, pac_done, isolation_required, vital_signs, bp, hr, consciousness, temp, resp, spo2: Keyword arguments for PreOperating fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'diagnosis': diagnosis,
			'code_of_surgery': code_of_surgery,
			'name_of_surgery': name_of_surgery,
			'anaesthesia_planned': anaesthesia_planned,
			'pre_op_medications_given': pre_op_medications_given,
			'patient_npo_since_date_time': patient_npo_since_date_time,
			'consents': consents,
			'pac_done': pac_done,
			'isolation_required': isolation_required,
			'vital_signs': vital_signs,
			'bp': bp,
			'hr': hr,
			'consciousness': consciousness,
			'temp': temp,
			'resp': resp,
			'spo2': spo2,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PreOperatingTempSerializer(data=data_create)
        serializer_live=PreOperatingLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PreOperating'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_preoperating_temp(code,type,uhid=None, admission_id=None, op_id=None, diagnosis=None, code_of_surgery=None, name_of_surgery=None, anaesthesia_planned=None, pre_op_medications_given=None, patient_npo_since_date_time=None, consents=None, pac_done=None, isolation_required=None, vital_signs=None, bp=None, hr=None, consciousness=None, temp=None, resp=None, spo2=None):
    """
    Updates a PreOperating instance with the provided data.
    
    Args:
        preoperating_id (int): ID of the PreOperating to update.
        uhid=None, admission_id=None, op_id=None, diagnosis=None, code_of_surgery=None, name_of_surgery=None, anaesthesia_planned=None, pre_op_medications_given=None, patient_npo_since_date_time=None, consents=None, pac_done=None, isolation_required=None, vital_signs=None, bp=None, hr=None, consciousness=None, temp=None, resp=None, spo2=None: Keyword arguments for PreOperating fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreOperating',code):

            existing_instance = PreOperatingTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'diagnosis': diagnosis,
			'code_of_surgery': code_of_surgery,
			'name_of_surgery': name_of_surgery,
			'anaesthesia_planned': anaesthesia_planned,
			'pre_op_medications_given': pre_op_medications_given,
			'patient_npo_since_date_time': patient_npo_since_date_time,
			'consents': consents,
			'pac_done': pac_done,
			'isolation_required': isolation_required,
			'vital_signs': vital_signs,
			'bp': bp,
			'hr': hr,
			'consciousness': consciousness,
			'temp': temp,
			'resp': resp,
			'spo2': spo2,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreOperatingTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreOperating'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'op_id': op_id,
			'diagnosis': diagnosis,
			'code_of_surgery': code_of_surgery,
			'name_of_surgery': name_of_surgery,
			'anaesthesia_planned': anaesthesia_planned,
			'pre_op_medications_given': pre_op_medications_given,
			'patient_npo_since_date_time': patient_npo_since_date_time,
			'consents': consents,
			'pac_done': pac_done,
			'isolation_required': isolation_required,
			'vital_signs': vital_signs,
			'bp': bp,
			'hr': hr,
			'consciousness': consciousness,
			'temp': temp,
			'resp': resp,
			'spo2': spo2,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreOperatingTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreOperating'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  PreOperatingTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_preoperating(preoperating_id=None):
    """
    Retrieves and serializes a PreOperating instance by its ID or all instances if ID is None.
    
    Args:
        PreOperating_id (int, optional): ID of the PreOperating to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if preoperating_id is not None:
            record = PreOperatingTemp.objects.get(pk=preoperating_id,branch_id=branch_id)
            serializer = PreOperatingTempSerializer(record).data
        else:
            obj = PreOperatingLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PreOperating')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PreOperating').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PreOperating')
            live_data = PreOperatingLiveSerializer(obj, many=True).data
            temp_data = PreOperatingTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_preoperating_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreOperatingLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PreOperatingLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_preoperating(preoperating_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreOperatingTemp.objects.get(pk=preoperating_id,branch_id=branch_id)
        serializer = PreOperatingTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'preoperating':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_preoperating(preoperating_id,model_name):
    """
    Deletes a PreOperating instance with the given ID.
    
    Args:
        preoperating_id (int): ID of the PreOperating to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreOperating', preoperating_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, preoperating_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=preoperating_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PreOperatingLive.objects.get(pk=preoperating_id,branch_id=branch_id)
            serializer = PreOperatingLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PreOperating', preoperating_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PreOperating':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PreOperatingLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_preoperating_tempdata(preoperating_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreOperatingTemp.objects.get(code=preoperating_id,branch_id=branch_id)
        serializer = PreOperatingTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_preoperating_live(preoperating_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreOperatingLive.objects.get(code=preoperating_id,branch_id=branch_id)
        serializer = PreOperatingLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PreOperating(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreOperatingTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PreOperatingTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PreOperating(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreOperatingLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PreOperatingTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_opnurse(op_id, nurse_name):
    """
    Creates a OPNurse instance with the provided data.
        Args:
        op_id, nurse_name: Keyword arguments for OPNurse fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'op_id': op_id,
			'nurse_name': nurse_name,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = OPNurseTempSerializer(data=data_create)
        serializer_live=OPNurseLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='OPNurse'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_opnurse_temp(code,type,op_id=None, nurse_name=None):
    """
    Updates a OPNurse instance with the provided data.
    
    Args:
        opnurse_id (int): ID of the OPNurse to update.
        op_id=None, nurse_name=None: Keyword arguments for OPNurse fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OPNurse',code):

            existing_instance = OPNurseTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'op_id': op_id,
			'nurse_name': nurse_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OPNurseTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OPNurse'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
            else:
                data={'op_id': op_id,
			'nurse_name': nurse_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OPNurseTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OPNurse'
                    record_id=temp_instance.pk
                    # Call auditing and authorization functions if needed
                    is_audit = model_audit(request,APP_NAME,model_name,record_id)
                    # Call auditing and authorization functions if needed
                    is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)

                    user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
    
                    return success(f'Successfully updated {temp_instance} Temp ')
                
                else:
                    errors = {
                        'temp_errors': serializer_temp.errors
                    }
                    return error(f"Error: {errors}")
                #return error('No instance found with the provided code to update')

        else:
            return error('you have no permission to update the record')
     
    except  OPNurseTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_opnurse(opnurse_id=None):
    """
    Retrieves and serializes a OPNurse instance by its ID or all instances if ID is None.
    
    Args:
        OPNurse_id (int, optional): ID of the OPNurse to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if opnurse_id is not None:
            record = OPNurseTemp.objects.get(pk=opnurse_id,branch_id=branch_id)
            serializer = OPNurseTempSerializer(record).data
        else:
            obj = OPNurseLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='OPNurse')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'OPNurse').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'OPNurse')
            live_data = OPNurseLiveSerializer(obj, many=True).data
            temp_data = OPNurseTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':live_data,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        return success(serializer)
    
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opnurse_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPNurseLive.objects.get(pk=code,branch_id=branch_id)
        serializer = OPNurseLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_opnurse(opnurse_id,model_name):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPNurseTemp.objects.get(pk=opnurse_id,branch_id=branch_id)
        serializer = OPNurseTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'opnurse':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_opnurse(opnurse_id,model_name):
    """
    Deletes a OPNurse instance with the given ID.
    
    Args:
        opnurse_id (int): ID of the OPNurse to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OPNurse', opnurse_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, opnurse_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=opnurse_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = OPNurseLive.objects.get(pk=opnurse_id,branch_id=branch_id)
            serializer = OPNurseLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'OPNurse', opnurse_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'OPNurse':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except OPNurseLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opnurse_tempdata(opnurse_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPNurseTemp.objects.get(code=opnurse_id,branch_id=branch_id)
        serializer = OPNurseTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_opnurse_live(opnurse_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPNurseLive.objects.get(code=opnurse_id,branch_id=branch_id)
        serializer = OPNurseLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_OPNurse(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OPNurseTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except OPNurseTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_OPNurse(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OPNurseLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except OPNurseTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




