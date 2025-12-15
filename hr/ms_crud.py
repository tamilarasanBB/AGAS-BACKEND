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


def create_hrshiftmaster(shift_name, start_time, end_time, description):
    """
    Creates a HRShiftMaster instance with the provided data.
        Args:
        shift_name, start_time, end_time, description: Keyword arguments for HRShiftMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'shift_name': shift_name,
			'start_time': start_time,
			'end_time': end_time,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = HRShiftMasterTempSerializer(data=data_create)
        serializer_live=HRShiftMasterLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='HRShiftMaster'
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

def update_hrshiftmaster_temp(code,type,shift_name=None, start_time=None, end_time=None, description=None):
    """
    Updates a HRShiftMaster instance with the provided data.
    
    Args:
        hrshiftmaster_id (int): ID of the HRShiftMaster to update.
        shift_name=None, start_time=None, end_time=None, description=None: Keyword arguments for HRShiftMaster fields to update.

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

        if  is_have_permission(request,APP_NAME, 'HRShiftMaster',code):

            existing_instance = HRShiftMasterTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'shift_name': shift_name,
			'start_time': start_time,
			'end_time': end_time,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = HRShiftMasterTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='HRShiftMaster'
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
                data={'shift_name': shift_name,
			'start_time': start_time,
			'end_time': end_time,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = HRShiftMasterTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='HRShiftMaster'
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
     
    except  HRShiftMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_hrshiftmaster(hrshiftmaster_id=None):
    """
    Retrieves and serializes a HRShiftMaster instance by its ID or all instances if ID is None.
    
    Args:
        HRShiftMaster_id (int, optional): ID of the HRShiftMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if hrshiftmaster_id is not None:
            record = HRShiftMasterTemp.objects.get(pk=hrshiftmaster_id,branch_id=branch_id)
            serializer = HRShiftMasterTempSerializer(record).data
        else:
            obj = HRShiftMasterLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='HRShiftMaster')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'HRShiftMaster').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'HRShiftMaster')
            live_data = HRShiftMasterLiveSerializer(obj, many=True).data
            temp_data = HRShiftMasterTempSerializer(obj_pa, many=True).data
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


def view_hrshiftmaster_single(code):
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

        record = HRShiftMasterLive.objects.get(pk=code,branch_id=branch_id)
        serializer = HRShiftMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_hrshiftmaster(hrshiftmaster_id,model_name):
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

        record = HRShiftMasterTemp.objects.get(pk=hrshiftmaster_id,branch_id=branch_id)
        serializer = HRShiftMasterTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'hrshiftmaster':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_hrshiftmaster(hrshiftmaster_id,model_name):
    """
    Deletes a HRShiftMaster instance with the given ID.
    
    Args:
        hrshiftmaster_id (int): ID of the HRShiftMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'HRShiftMaster', hrshiftmaster_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, hrshiftmaster_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=hrshiftmaster_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = HRShiftMasterLive.objects.get(pk=hrshiftmaster_id,branch_id=branch_id)
            serializer = HRShiftMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'HRShiftMaster', hrshiftmaster_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'HRShiftMaster':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except HRShiftMasterLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_hrshiftmaster_tempdata(hrshiftmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = HRShiftMasterTemp.objects.get(code=hrshiftmaster_id,branch_id=branch_id)
        serializer = HRShiftMasterTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_hrshiftmaster_live(hrshiftmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = HRShiftMasterLive.objects.get(code=hrshiftmaster_id,branch_id=branch_id)
        serializer = HRShiftMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_HRShiftMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=HRShiftMasterTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except HRShiftMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_HRShiftMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=HRShiftMasterLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except HRShiftMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_leavemaster(leave_type, description):
    """
    Creates a LeaveMaster instance with the provided data.
        Args:
        leave_type, description: Keyword arguments for LeaveMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'leave_type': leave_type,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = LeaveMasterTempSerializer(data=data_create)
        serializer_live=LeaveMasterLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='LeaveMaster'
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

def update_leavemaster_temp(code,type,leave_type=None, description=None):
    """
    Updates a LeaveMaster instance with the provided data.
    
    Args:
        leavemaster_id (int): ID of the LeaveMaster to update.
        leave_type=None, description=None: Keyword arguments for LeaveMaster fields to update.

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

        if  is_have_permission(request,APP_NAME, 'LeaveMaster',code):

            existing_instance = LeaveMasterTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'leave_type': leave_type,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = LeaveMasterTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='LeaveMaster'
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
                data={'leave_type': leave_type,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = LeaveMasterTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='LeaveMaster'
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
     
    except  LeaveMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_leavemaster(leavemaster_id=None):
    """
    Retrieves and serializes a LeaveMaster instance by its ID or all instances if ID is None.
    
    Args:
        LeaveMaster_id (int, optional): ID of the LeaveMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if leavemaster_id is not None:
            record = LeaveMasterTemp.objects.get(pk=leavemaster_id,branch_id=branch_id)
            serializer = LeaveMasterTempSerializer(record).data
        else:
            obj = LeaveMasterLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='LeaveMaster')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'LeaveMaster').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'LeaveMaster')
            live_data = LeaveMasterLiveSerializer(obj, many=True).data
            temp_data = LeaveMasterTempSerializer(obj_pa, many=True).data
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


def view_leavemaster_single(code):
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

        record = LeaveMasterLive.objects.get(pk=code,branch_id=branch_id)
        serializer = LeaveMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_leavemaster(leavemaster_id,model_name):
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

        record = LeaveMasterTemp.objects.get(pk=leavemaster_id,branch_id=branch_id)
        serializer = LeaveMasterTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'leavemaster':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_leavemaster(leavemaster_id,model_name):
    """
    Deletes a LeaveMaster instance with the given ID.
    
    Args:
        leavemaster_id (int): ID of the LeaveMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'LeaveMaster', leavemaster_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, leavemaster_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=leavemaster_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = LeaveMasterLive.objects.get(pk=leavemaster_id,branch_id=branch_id)
            serializer = LeaveMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'LeaveMaster', leavemaster_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'LeaveMaster':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except LeaveMasterLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_leavemaster_tempdata(leavemaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = LeaveMasterTemp.objects.get(code=leavemaster_id,branch_id=branch_id)
        serializer = LeaveMasterTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_leavemaster_live(leavemaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = LeaveMasterLive.objects.get(code=leavemaster_id,branch_id=branch_id)
        serializer = LeaveMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_LeaveMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=LeaveMasterTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except LeaveMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_LeaveMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=LeaveMasterLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except LeaveMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_trainingevaluation(training_id, datetime, evaluator_name, dept_id, candidate_name, evaluator_review, remarks):
    """
    Creates a TrainingEvaluation instance with the provided data.
        Args:
        training_id, datetime, evaluator_name, dept_id, candidate_name, evaluator_review, remarks: Keyword arguments for TrainingEvaluation fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'training_id': training_id,
			'datetime': datetime,
			'evaluator_name': evaluator_name,
			'dept_id': dept_id,
			'candidate_name': candidate_name,
			'evaluator_review': evaluator_review,
			'remarks': remarks,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = TrainingEvaluationTempSerializer(data=data_create)
        serializer_live=TrainingEvaluationLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='TrainingEvaluation'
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

def update_trainingevaluation_temp(code,type,training_id=None, datetime=None, evaluator_name=None, dept_id=None, candidate_name=None, evaluator_review=None, remarks=None):
    """
    Updates a TrainingEvaluation instance with the provided data.
    
    Args:
        trainingevaluation_id (int): ID of the TrainingEvaluation to update.
        training_id=None, datetime=None, evaluator_name=None, dept_id=None, candidate_name=None, evaluator_review=None, remarks=None: Keyword arguments for TrainingEvaluation fields to update.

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

        if  is_have_permission(request,APP_NAME, 'TrainingEvaluation',code):

            existing_instance = TrainingEvaluationTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'training_id': training_id,
			'datetime': datetime,
			'evaluator_name': evaluator_name,
			'dept_id': dept_id,
			'candidate_name': candidate_name,
			'evaluator_review': evaluator_review,
			'remarks': remarks,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = TrainingEvaluationTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='TrainingEvaluation'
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
                data={'training_id': training_id,
			'datetime': datetime,
			'evaluator_name': evaluator_name,
			'dept_id': dept_id,
			'candidate_name': candidate_name,
			'evaluator_review': evaluator_review,
			'remarks': remarks,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = TrainingEvaluationTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='TrainingEvaluation'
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
     
    except  TrainingEvaluationTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_trainingevaluation(trainingevaluation_id=None):
    """
    Retrieves and serializes a TrainingEvaluation instance by its ID or all instances if ID is None.
    
    Args:
        TrainingEvaluation_id (int, optional): ID of the TrainingEvaluation to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if trainingevaluation_id is not None:
            record = TrainingEvaluationTemp.objects.get(pk=trainingevaluation_id,branch_id=branch_id)
            serializer = TrainingEvaluationTempSerializer(record).data
        else:
            obj = TrainingEvaluationLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='TrainingEvaluation')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'TrainingEvaluation').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'TrainingEvaluation')
            live_data = TrainingEvaluationLiveSerializer(obj, many=True).data
            temp_data = TrainingEvaluationTempSerializer(obj_pa, many=True).data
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


def view_trainingevaluation_single(code):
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

        record = TrainingEvaluationLive.objects.get(pk=code,branch_id=branch_id)
        serializer = TrainingEvaluationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_trainingevaluation(trainingevaluation_id,model_name):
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

        record = TrainingEvaluationTemp.objects.get(pk=trainingevaluation_id,branch_id=branch_id)
        serializer = TrainingEvaluationTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'trainingevaluation':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_trainingevaluation(trainingevaluation_id,model_name):
    """
    Deletes a TrainingEvaluation instance with the given ID.
    
    Args:
        trainingevaluation_id (int): ID of the TrainingEvaluation to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'TrainingEvaluation', trainingevaluation_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, trainingevaluation_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=trainingevaluation_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = TrainingEvaluationLive.objects.get(pk=trainingevaluation_id,branch_id=branch_id)
            serializer = TrainingEvaluationLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'TrainingEvaluation', trainingevaluation_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'TrainingEvaluation':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except TrainingEvaluationLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_trainingevaluation_tempdata(trainingevaluation_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TrainingEvaluationTemp.objects.get(code=trainingevaluation_id,branch_id=branch_id)
        serializer = TrainingEvaluationTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_trainingevaluation_live(trainingevaluation_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TrainingEvaluationLive.objects.get(code=trainingevaluation_id,branch_id=branch_id)
        serializer = TrainingEvaluationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_TrainingEvaluation(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=TrainingEvaluationTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except TrainingEvaluationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_TrainingEvaluation(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=TrainingEvaluationLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except TrainingEvaluationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *
from hr.models import *


def create_employeedetail(employee_id, date, department_id, shift_id, first_name, last_name, address, email_id, dob, mobile_no, gender, joining_date, attendance_status):
    """
    Creates a EmployeeDetail instance with the provided data.
        Args:
        employee_id, date, department_id, shift_id, first_name, last_name, address, email_id, dob, mobile_no, gender, joining_date, attendance_status: Keyword arguments for EmployeeDetail fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'employee_id': employee_id,
			'date': date,
			'department_id': department_id,
			'shift_id': shift_id,
			'first_name': first_name,
			'last_name': last_name,
			'address': address,
			'email_id': email_id,
			'dob': dob,
			'mobile_no': mobile_no,
			'gender': gender,
			'joining_date': joining_date,
			'attendance_status': attendance_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmployeeDetailTempSerializer(data=data_create)
        serializer_live=EmployeeDetailLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmployeeDetail'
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

def update_employeedetail_temp(code,type,employee_id=None, date=None, department_id=None, shift_id=None, first_name=None, last_name=None, address=None, email_id=None, dob=None, mobile_no=None, gender=None, joining_date=None, attendance_status=None):
    """
    Updates a EmployeeDetail instance with the provided data.
    
    Args:
        employeedetail_id (int): ID of the EmployeeDetail to update.
        employee_id=None, date=None, department_id=None, shift_id=None, first_name=None, last_name=None, address=None, email_id=None, dob=None, mobile_no=None, gender=None, joining_date=None, attendance_status=None: Keyword arguments for EmployeeDetail fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmployeeDetail',code):

            existing_instance = EmployeeDetailTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'employee_id': employee_id,
			'date': date,
			'department_id': department_id,
			'shift_id': shift_id,
			'first_name': first_name,
			'last_name': last_name,
			'address': address,
			'email_id': email_id,
			'dob': dob,
			'mobile_no': mobile_no,
			'gender': gender,
			'joining_date': joining_date,
			'attendance_status': attendance_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeDetailTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeDetail'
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
                data={'employee_id': employee_id,
			'date': date,
			'department_id': department_id,
			'shift_id': shift_id,
			'first_name': first_name,
			'last_name': last_name,
			'address': address,
			'email_id': email_id,
			'dob': dob,
			'mobile_no': mobile_no,
			'gender': gender,
			'joining_date': joining_date,
			'attendance_status': attendance_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeDetailTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeDetail'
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
     
    except  EmployeeDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_employeedetail(employeedetail_id=None):
    """
    Retrieves and serializes a EmployeeDetail instance by its ID or all instances if ID is None.
    
    Args:
        EmployeeDetail_id (int, optional): ID of the EmployeeDetail to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if employeedetail_id is not None:
            record = EmployeeDetailTemp.objects.get(pk=employeedetail_id,branch_id=branch_id)
            serializer = EmployeeDetailTempSerializer(record).data
        else:
            obj = EmployeeDetailLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmployeeDetail')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmployeeDetail').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmployeeDetail')
            live_data = EmployeeDetailLiveSerializer(obj, many=True).data
            temp_data = EmployeeDetailTempSerializer(obj_pa, many=True).data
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


def view_employeedetail_single(code):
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

        record = EmployeeDetailLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmployeeDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_employeedetail(employeedetail_id,model_name):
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

        record = EmployeeDetailTemp.objects.get(pk=employeedetail_id,branch_id=branch_id)
        serializer = EmployeeDetailTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'employeedetail':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_employeedetail(employeedetail_id,model_name):
    """
    Deletes a EmployeeDetail instance with the given ID.
    
    Args:
        employeedetail_id (int): ID of the EmployeeDetail to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmployeeDetail', employeedetail_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, employeedetail_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=employeedetail_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmployeeDetailLive.objects.get(pk=employeedetail_id,branch_id=branch_id)
            serializer = EmployeeDetailLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmployeeDetail', employeedetail_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmployeeDetail':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmployeeDetailLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_employeedetail_tempdata(employeedetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeDetailTemp.objects.get(code=employeedetail_id,branch_id=branch_id)
        serializer = EmployeeDetailTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_employeedetail_live(employeedetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeDetailLive.objects.get(code=employeedetail_id,branch_id=branch_id)
        serializer = EmployeeDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmployeeDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeDetailTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmployeeDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmployeeDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeDetailLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmployeeDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from hr.models import *


def create_employeeattendance(attend_id, attend_date, emp_id, in_time, out_time):
    """
    Creates a EmployeeAttendance instance with the provided data.
        Args:
        attend_id, attend_date, emp_id, in_time, out_time: Keyword arguments for EmployeeAttendance fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'attend_id': attend_id,
			'attend_date': attend_date,
			'emp_id': emp_id,
			'in_time': in_time,
			'out_time': out_time,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmployeeAttendanceTempSerializer(data=data_create)
        serializer_live=EmployeeAttendanceLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmployeeAttendance'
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

def update_employeeattendance_temp(code,type,attend_id=None, attend_date=None, emp_id=None, in_time=None, out_time=None):
    """
    Updates a EmployeeAttendance instance with the provided data.
    
    Args:
        employeeattendance_id (int): ID of the EmployeeAttendance to update.
        attend_id=None, attend_date=None, emp_id=None, in_time=None, out_time=None: Keyword arguments for EmployeeAttendance fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmployeeAttendance',code):

            existing_instance = EmployeeAttendanceTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'attend_id': attend_id,
			'attend_date': attend_date,
			'emp_id': emp_id,
			'in_time': in_time,
			'out_time': out_time,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeAttendanceTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeAttendance'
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
                data={'attend_id': attend_id,
			'attend_date': attend_date,
			'emp_id': emp_id,
			'in_time': in_time,
			'out_time': out_time,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeAttendanceTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeAttendance'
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
     
    except  EmployeeAttendanceTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_employeeattendance(employeeattendance_id=None):
    """
    Retrieves and serializes a EmployeeAttendance instance by its ID or all instances if ID is None.
    
    Args:
        EmployeeAttendance_id (int, optional): ID of the EmployeeAttendance to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if employeeattendance_id is not None:
            record = EmployeeAttendanceTemp.objects.get(pk=employeeattendance_id,branch_id=branch_id)
            serializer = EmployeeAttendanceTempSerializer(record).data
        else:
            obj = EmployeeAttendanceLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmployeeAttendance')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmployeeAttendance').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmployeeAttendance')
            live_data = EmployeeAttendanceLiveSerializer(obj, many=True).data
            temp_data = EmployeeAttendanceTempSerializer(obj_pa, many=True).data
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


def view_employeeattendance_single(code):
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

        record = EmployeeAttendanceLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmployeeAttendanceLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_employeeattendance(employeeattendance_id,model_name):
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

        record = EmployeeAttendanceTemp.objects.get(pk=employeeattendance_id,branch_id=branch_id)
        serializer = EmployeeAttendanceTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'employeeattendance':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_employeeattendance(employeeattendance_id,model_name):
    """
    Deletes a EmployeeAttendance instance with the given ID.
    
    Args:
        employeeattendance_id (int): ID of the EmployeeAttendance to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmployeeAttendance', employeeattendance_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, employeeattendance_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=employeeattendance_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmployeeAttendanceLive.objects.get(pk=employeeattendance_id,branch_id=branch_id)
            serializer = EmployeeAttendanceLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmployeeAttendance', employeeattendance_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmployeeAttendance':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmployeeAttendanceLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_employeeattendance_tempdata(employeeattendance_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeAttendanceTemp.objects.get(code=employeeattendance_id,branch_id=branch_id)
        serializer = EmployeeAttendanceTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_employeeattendance_live(employeeattendance_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeAttendanceLive.objects.get(code=employeeattendance_id,branch_id=branch_id)
        serializer = EmployeeAttendanceLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmployeeAttendance(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeAttendanceTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmployeeAttendanceTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmployeeAttendance(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeAttendanceLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmployeeAttendanceTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from hr.models import *


def create_employeebankdetail(employee_id, datetime, bank_name, bank_branch, account_no):
    """
    Creates a EmployeeBankDetail instance with the provided data.
        Args:
        employee_id, datetime, bank_name, bank_branch, account_no: Keyword arguments for EmployeeBankDetail fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'employee_id': employee_id,
			'datetime': datetime,
			'bank_name': bank_name,
			'bank_branch': bank_branch,
			'account_no': account_no,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmployeeBankDetailTempSerializer(data=data_create)
        serializer_live=EmployeeBankDetailLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmployeeBankDetail'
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

def update_employeebankdetail_temp(code,type,employee_id=None, datetime=None, bank_name=None, bank_branch=None, account_no=None):
    """
    Updates a EmployeeBankDetail instance with the provided data.
    
    Args:
        employeebankdetail_id (int): ID of the EmployeeBankDetail to update.
        employee_id=None, datetime=None, bank_name=None, bank_branch=None, account_no=None: Keyword arguments for EmployeeBankDetail fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmployeeBankDetail',code):

            existing_instance = EmployeeBankDetailTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'employee_id': employee_id,
			'datetime': datetime,
			'bank_name': bank_name,
			'bank_branch': bank_branch,
			'account_no': account_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeBankDetailTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeBankDetail'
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
                data={'employee_id': employee_id,
			'datetime': datetime,
			'bank_name': bank_name,
			'bank_branch': bank_branch,
			'account_no': account_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeBankDetailTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeBankDetail'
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
     
    except  EmployeeBankDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_employeebankdetail(employeebankdetail_id=None):
    """
    Retrieves and serializes a EmployeeBankDetail instance by its ID or all instances if ID is None.
    
    Args:
        EmployeeBankDetail_id (int, optional): ID of the EmployeeBankDetail to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if employeebankdetail_id is not None:
            record = EmployeeBankDetailTemp.objects.get(pk=employeebankdetail_id,branch_id=branch_id)
            serializer = EmployeeBankDetailTempSerializer(record).data
        else:
            obj = EmployeeBankDetailLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmployeeBankDetail')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmployeeBankDetail').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmployeeBankDetail')
            live_data = EmployeeBankDetailLiveSerializer(obj, many=True).data
            temp_data = EmployeeBankDetailTempSerializer(obj_pa, many=True).data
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


def view_employeebankdetail_single(code):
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

        record = EmployeeBankDetailLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmployeeBankDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_employeebankdetail(employeebankdetail_id,model_name):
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

        record = EmployeeBankDetailTemp.objects.get(pk=employeebankdetail_id,branch_id=branch_id)
        serializer = EmployeeBankDetailTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'employeebankdetail':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_employeebankdetail(employeebankdetail_id,model_name):
    """
    Deletes a EmployeeBankDetail instance with the given ID.
    
    Args:
        employeebankdetail_id (int): ID of the EmployeeBankDetail to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmployeeBankDetail', employeebankdetail_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, employeebankdetail_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=employeebankdetail_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmployeeBankDetailLive.objects.get(pk=employeebankdetail_id,branch_id=branch_id)
            serializer = EmployeeBankDetailLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmployeeBankDetail', employeebankdetail_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmployeeBankDetail':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmployeeBankDetailLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_employeebankdetail_tempdata(employeebankdetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeBankDetailTemp.objects.get(code=employeebankdetail_id,branch_id=branch_id)
        serializer = EmployeeBankDetailTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_employeebankdetail_live(employeebankdetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeBankDetailLive.objects.get(code=employeebankdetail_id,branch_id=branch_id)
        serializer = EmployeeBankDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmployeeBankDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeBankDetailTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmployeeBankDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmployeeBankDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeBankDetailLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmployeeBankDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from hr.models import *
from master.models import *


def create_employeeleaves(leave_id, from_date, to_date, leave_type, no_of_days, remaining_leave, emp_id, dept_id, reason, status, payment_status):
    """
    Creates a EmployeeLeaves instance with the provided data.
        Args:
        leave_id, from_date, to_date, leave_type, no_of_days, remaining_leave, emp_id, dept_id, reason, status, payment_status: Keyword arguments for EmployeeLeaves fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'leave_id': leave_id,
			'from_date': from_date,
			'to_date': to_date,
			'leave_type': leave_type,
			'no_of_days': no_of_days,
			'remaining_leave': remaining_leave,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'reason': reason,
			'status': status,
			'payment_status': payment_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmployeeLeavesTempSerializer(data=data_create)
        serializer_live=EmployeeLeavesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmployeeLeaves'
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

def update_employeeleaves_temp(code,type,leave_id=None, from_date=None, to_date=None, leave_type=None, no_of_days=None, remaining_leave=None, emp_id=None, dept_id=None, reason=None, status=None, payment_status=None):
    """
    Updates a EmployeeLeaves instance with the provided data.
    
    Args:
        employeeleaves_id (int): ID of the EmployeeLeaves to update.
        leave_id=None, from_date=None, to_date=None, leave_type=None, no_of_days=None, remaining_leave=None, emp_id=None, dept_id=None, reason=None, status=None, payment_status=None: Keyword arguments for EmployeeLeaves fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmployeeLeaves',code):

            existing_instance = EmployeeLeavesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'leave_id': leave_id,
			'from_date': from_date,
			'to_date': to_date,
			'leave_type': leave_type,
			'no_of_days': no_of_days,
			'remaining_leave': remaining_leave,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'reason': reason,
			'status': status,
			'payment_status': payment_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeLeavesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeLeaves'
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
                data={'leave_id': leave_id,
			'from_date': from_date,
			'to_date': to_date,
			'leave_type': leave_type,
			'no_of_days': no_of_days,
			'remaining_leave': remaining_leave,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'reason': reason,
			'status': status,
			'payment_status': payment_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeLeavesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeLeaves'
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
     
    except  EmployeeLeavesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_employeeleaves(employeeleaves_id=None):
    """
    Retrieves and serializes a EmployeeLeaves instance by its ID or all instances if ID is None.
    
    Args:
        EmployeeLeaves_id (int, optional): ID of the EmployeeLeaves to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if employeeleaves_id is not None:
            record = EmployeeLeavesTemp.objects.get(pk=employeeleaves_id,branch_id=branch_id)
            serializer = EmployeeLeavesTempSerializer(record).data
        else:
            obj = EmployeeLeavesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmployeeLeaves')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmployeeLeaves').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmployeeLeaves')
            live_data = EmployeeLeavesLiveSerializer(obj, many=True).data
            temp_data = EmployeeLeavesTempSerializer(obj_pa, many=True).data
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


def view_employeeleaves_single(code):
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

        record = EmployeeLeavesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmployeeLeavesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_employeeleaves(employeeleaves_id,model_name):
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

        record = EmployeeLeavesTemp.objects.get(pk=employeeleaves_id,branch_id=branch_id)
        serializer = EmployeeLeavesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'employeeleaves':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_employeeleaves(employeeleaves_id,model_name):
    """
    Deletes a EmployeeLeaves instance with the given ID.
    
    Args:
        employeeleaves_id (int): ID of the EmployeeLeaves to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmployeeLeaves', employeeleaves_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, employeeleaves_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=employeeleaves_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmployeeLeavesLive.objects.get(pk=employeeleaves_id,branch_id=branch_id)
            serializer = EmployeeLeavesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmployeeLeaves', employeeleaves_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmployeeLeaves':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmployeeLeavesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_employeeleaves_tempdata(employeeleaves_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeLeavesTemp.objects.get(code=employeeleaves_id,branch_id=branch_id)
        serializer = EmployeeLeavesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_employeeleaves_live(employeeleaves_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeLeavesLive.objects.get(code=employeeleaves_id,branch_id=branch_id)
        serializer = EmployeeLeavesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmployeeLeaves(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeLeavesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmployeeLeavesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmployeeLeaves(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeLeavesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmployeeLeavesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from hr.models import *
from master.models import *


def create_employeepaymentdetail(payslip_id, payment_date, emp_id, dept_id, leave_amt, total_earning, total_deduction, net_salary):
    """
    Creates a EmployeePaymentDetail instance with the provided data.
        Args:
        payslip_id, payment_date, emp_id, dept_id, leave_amt, total_earning, total_deduction, net_salary: Keyword arguments for EmployeePaymentDetail fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'payslip_id': payslip_id,
			'payment_date': payment_date,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'leave_amt': leave_amt,
			'total_earning': total_earning,
			'total_deduction': total_deduction,
			'net_salary': net_salary,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmployeePaymentDetailTempSerializer(data=data_create)
        serializer_live=EmployeePaymentDetailLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmployeePaymentDetail'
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

def update_employeepaymentdetail_temp(code,type,payslip_id=None, payment_date=None, emp_id=None, dept_id=None, leave_amt=None, total_earning=None, total_deduction=None, net_salary=None):
    """
    Updates a EmployeePaymentDetail instance with the provided data.
    
    Args:
        employeepaymentdetail_id (int): ID of the EmployeePaymentDetail to update.
        payslip_id=None, payment_date=None, emp_id=None, dept_id=None, leave_amt=None, total_earning=None, total_deduction=None, net_salary=None: Keyword arguments for EmployeePaymentDetail fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmployeePaymentDetail',code):

            existing_instance = EmployeePaymentDetailTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'payslip_id': payslip_id,
			'payment_date': payment_date,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'leave_amt': leave_amt,
			'total_earning': total_earning,
			'total_deduction': total_deduction,
			'net_salary': net_salary,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeePaymentDetailTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeePaymentDetail'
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
                data={'payslip_id': payslip_id,
			'payment_date': payment_date,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'leave_amt': leave_amt,
			'total_earning': total_earning,
			'total_deduction': total_deduction,
			'net_salary': net_salary,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeePaymentDetailTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeePaymentDetail'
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
     
    except  EmployeePaymentDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_employeepaymentdetail(employeepaymentdetail_id=None):
    """
    Retrieves and serializes a EmployeePaymentDetail instance by its ID or all instances if ID is None.
    
    Args:
        EmployeePaymentDetail_id (int, optional): ID of the EmployeePaymentDetail to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if employeepaymentdetail_id is not None:
            record = EmployeePaymentDetailTemp.objects.get(pk=employeepaymentdetail_id,branch_id=branch_id)
            serializer = EmployeePaymentDetailTempSerializer(record).data
        else:
            obj = EmployeePaymentDetailLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmployeePaymentDetail')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmployeePaymentDetail').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmployeePaymentDetail')
            live_data = EmployeePaymentDetailLiveSerializer(obj, many=True).data
            temp_data = EmployeePaymentDetailTempSerializer(obj_pa, many=True).data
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


def view_employeepaymentdetail_single(code):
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

        record = EmployeePaymentDetailLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmployeePaymentDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_employeepaymentdetail(employeepaymentdetail_id,model_name):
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

        record = EmployeePaymentDetailTemp.objects.get(pk=employeepaymentdetail_id,branch_id=branch_id)
        serializer = EmployeePaymentDetailTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'employeepaymentdetail':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_employeepaymentdetail(employeepaymentdetail_id,model_name):
    """
    Deletes a EmployeePaymentDetail instance with the given ID.
    
    Args:
        employeepaymentdetail_id (int): ID of the EmployeePaymentDetail to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmployeePaymentDetail', employeepaymentdetail_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, employeepaymentdetail_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=employeepaymentdetail_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmployeePaymentDetailLive.objects.get(pk=employeepaymentdetail_id,branch_id=branch_id)
            serializer = EmployeePaymentDetailLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmployeePaymentDetail', employeepaymentdetail_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmployeePaymentDetail':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmployeePaymentDetailLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_employeepaymentdetail_tempdata(employeepaymentdetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeePaymentDetailTemp.objects.get(code=employeepaymentdetail_id,branch_id=branch_id)
        serializer = EmployeePaymentDetailTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_employeepaymentdetail_live(employeepaymentdetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeePaymentDetailLive.objects.get(code=employeepaymentdetail_id,branch_id=branch_id)
        serializer = EmployeePaymentDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmployeePaymentDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeePaymentDetailTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmployeePaymentDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmployeePaymentDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeePaymentDetailLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmployeePaymentDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from hr.models import *


def create_employeepermission(permission_id, date, emp_id, in_time, out_time, reason):
    """
    Creates a EmployeePermission instance with the provided data.
        Args:
        permission_id, date, emp_id, in_time, out_time, reason: Keyword arguments for EmployeePermission fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'permission_id': permission_id,
			'date': date,
			'emp_id': emp_id,
			'in_time': in_time,
			'out_time': out_time,
			'reason': reason,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmployeePermissionTempSerializer(data=data_create)
        serializer_live=EmployeePermissionLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmployeePermission'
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

def update_employeepermission_temp(code,type,permission_id=None, date=None, emp_id=None, in_time=None, out_time=None, reason=None):
    """
    Updates a EmployeePermission instance with the provided data.
    
    Args:
        employeepermission_id (int): ID of the EmployeePermission to update.
        permission_id=None, date=None, emp_id=None, in_time=None, out_time=None, reason=None: Keyword arguments for EmployeePermission fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmployeePermission',code):

            existing_instance = EmployeePermissionTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'permission_id': permission_id,
			'date': date,
			'emp_id': emp_id,
			'in_time': in_time,
			'out_time': out_time,
			'reason': reason,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeePermissionTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeePermission'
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
                data={'permission_id': permission_id,
			'date': date,
			'emp_id': emp_id,
			'in_time': in_time,
			'out_time': out_time,
			'reason': reason,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeePermissionTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeePermission'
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
     
    except  EmployeePermissionTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_employeepermission(employeepermission_id=None):
    """
    Retrieves and serializes a EmployeePermission instance by its ID or all instances if ID is None.
    
    Args:
        EmployeePermission_id (int, optional): ID of the EmployeePermission to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if employeepermission_id is not None:
            record = EmployeePermissionTemp.objects.get(pk=employeepermission_id,branch_id=branch_id)
            serializer = EmployeePermissionTempSerializer(record).data
        else:
            obj = EmployeePermissionLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmployeePermission')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmployeePermission').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmployeePermission')
            live_data = EmployeePermissionLiveSerializer(obj, many=True).data
            temp_data = EmployeePermissionTempSerializer(obj_pa, many=True).data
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


def view_employeepermission_single(code):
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

        record = EmployeePermissionLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmployeePermissionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_employeepermission(employeepermission_id,model_name):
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

        record = EmployeePermissionTemp.objects.get(pk=employeepermission_id,branch_id=branch_id)
        serializer = EmployeePermissionTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'employeepermission':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_employeepermission(employeepermission_id,model_name):
    """
    Deletes a EmployeePermission instance with the given ID.
    
    Args:
        employeepermission_id (int): ID of the EmployeePermission to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmployeePermission', employeepermission_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, employeepermission_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=employeepermission_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmployeePermissionLive.objects.get(pk=employeepermission_id,branch_id=branch_id)
            serializer = EmployeePermissionLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmployeePermission', employeepermission_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmployeePermission':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmployeePermissionLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_employeepermission_tempdata(employeepermission_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeePermissionTemp.objects.get(code=employeepermission_id,branch_id=branch_id)
        serializer = EmployeePermissionTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_employeepermission_live(employeepermission_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeePermissionLive.objects.get(code=employeepermission_id,branch_id=branch_id)
        serializer = EmployeePermissionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmployeePermission(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeePermissionTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmployeePermissionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmployeePermission(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeePermissionLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmployeePermissionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *
from hr.models import *


def create_employeesalarystructure(salary_id, dept_id, emp_id, date, net_salary, basic, da, hra, conveyance, allowance, medical_allowance, earning_other, tds, esi, pf, leave, prof_tax, labour_welfare, fund, deduct_other, status):
    """
    Creates a EmployeeSalaryStructure instance with the provided data.
        Args:
        salary_id, dept_id, emp_id, date, net_salary, basic, da, hra, conveyance, allowance, medical_allowance, earning_other, tds, esi, pf, leave, prof_tax, labour_welfare, fund, deduct_other, status: Keyword arguments for EmployeeSalaryStructure fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'salary_id': salary_id,
			'dept_id': dept_id,
			'emp_id': emp_id,
			'date': date,
			'net_salary': net_salary,
			'basic': basic,
			'da': da,
			'hra': hra,
			'conveyance': conveyance,
			'allowance': allowance,
			'medical_allowance': medical_allowance,
			'earning_other': earning_other,
			'tds': tds,
			'esi': esi,
			'pf': pf,
			'leave': leave,
			'prof_tax': prof_tax,
			'labour_welfare': labour_welfare,
			'fund': fund,
			'deduct_other': deduct_other,
			'status': status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmployeeSalaryStructureTempSerializer(data=data_create)
        serializer_live=EmployeeSalaryStructureLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmployeeSalaryStructure'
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

def update_employeesalarystructure_temp(code,type,salary_id=None, dept_id=None, emp_id=None, date=None, net_salary=None, basic=None, da=None, hra=None, conveyance=None, allowance=None, medical_allowance=None, earning_other=None, tds=None, esi=None, pf=None, leave=None, prof_tax=None, labour_welfare=None, fund=None, deduct_other=None, status=None):
    """
    Updates a EmployeeSalaryStructure instance with the provided data.
    
    Args:
        employeesalarystructure_id (int): ID of the EmployeeSalaryStructure to update.
        salary_id=None, dept_id=None, emp_id=None, date=None, net_salary=None, basic=None, da=None, hra=None, conveyance=None, allowance=None, medical_allowance=None, earning_other=None, tds=None, esi=None, pf=None, leave=None, prof_tax=None, labour_welfare=None, fund=None, deduct_other=None, status=None: Keyword arguments for EmployeeSalaryStructure fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmployeeSalaryStructure',code):

            existing_instance = EmployeeSalaryStructureTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'salary_id': salary_id,
			'dept_id': dept_id,
			'emp_id': emp_id,
			'date': date,
			'net_salary': net_salary,
			'basic': basic,
			'da': da,
			'hra': hra,
			'conveyance': conveyance,
			'allowance': allowance,
			'medical_allowance': medical_allowance,
			'earning_other': earning_other,
			'tds': tds,
			'esi': esi,
			'pf': pf,
			'leave': leave,
			'prof_tax': prof_tax,
			'labour_welfare': labour_welfare,
			'fund': fund,
			'deduct_other': deduct_other,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeSalaryStructureTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeSalaryStructure'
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
                data={'salary_id': salary_id,
			'dept_id': dept_id,
			'emp_id': emp_id,
			'date': date,
			'net_salary': net_salary,
			'basic': basic,
			'da': da,
			'hra': hra,
			'conveyance': conveyance,
			'allowance': allowance,
			'medical_allowance': medical_allowance,
			'earning_other': earning_other,
			'tds': tds,
			'esi': esi,
			'pf': pf,
			'leave': leave,
			'prof_tax': prof_tax,
			'labour_welfare': labour_welfare,
			'fund': fund,
			'deduct_other': deduct_other,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmployeeSalaryStructureTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmployeeSalaryStructure'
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
     
    except  EmployeeSalaryStructureTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_employeesalarystructure(employeesalarystructure_id=None):
    """
    Retrieves and serializes a EmployeeSalaryStructure instance by its ID or all instances if ID is None.
    
    Args:
        EmployeeSalaryStructure_id (int, optional): ID of the EmployeeSalaryStructure to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if employeesalarystructure_id is not None:
            record = EmployeeSalaryStructureTemp.objects.get(pk=employeesalarystructure_id,branch_id=branch_id)
            serializer = EmployeeSalaryStructureTempSerializer(record).data
        else:
            obj = EmployeeSalaryStructureLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmployeeSalaryStructure')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmployeeSalaryStructure').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmployeeSalaryStructure')
            live_data = EmployeeSalaryStructureLiveSerializer(obj, many=True).data
            temp_data = EmployeeSalaryStructureTempSerializer(obj_pa, many=True).data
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


def view_employeesalarystructure_single(code):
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

        record = EmployeeSalaryStructureLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmployeeSalaryStructureLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_employeesalarystructure(employeesalarystructure_id,model_name):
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

        record = EmployeeSalaryStructureTemp.objects.get(pk=employeesalarystructure_id,branch_id=branch_id)
        serializer = EmployeeSalaryStructureTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'employeesalarystructure':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_employeesalarystructure(employeesalarystructure_id,model_name):
    """
    Deletes a EmployeeSalaryStructure instance with the given ID.
    
    Args:
        employeesalarystructure_id (int): ID of the EmployeeSalaryStructure to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmployeeSalaryStructure', employeesalarystructure_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, employeesalarystructure_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=employeesalarystructure_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmployeeSalaryStructureLive.objects.get(pk=employeesalarystructure_id,branch_id=branch_id)
            serializer = EmployeeSalaryStructureLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmployeeSalaryStructure', employeesalarystructure_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmployeeSalaryStructure':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmployeeSalaryStructureLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_employeesalarystructure_tempdata(employeesalarystructure_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeSalaryStructureTemp.objects.get(code=employeesalarystructure_id,branch_id=branch_id)
        serializer = EmployeeSalaryStructureTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_employeesalarystructure_live(employeesalarystructure_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmployeeSalaryStructureLive.objects.get(code=employeesalarystructure_id,branch_id=branch_id)
        serializer = EmployeeSalaryStructureLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmployeeSalaryStructure(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeSalaryStructureTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmployeeSalaryStructureTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmployeeSalaryStructure(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmployeeSalaryStructureLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmployeeSalaryStructureTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from hr.models import *
from master.models import *


def create_shiftassign(assign_id, from_date, to_date, emp_id, dept_id, shift_id, status):
    """
    Creates a ShiftAssign instance with the provided data.
        Args:
        assign_id, from_date, to_date, emp_id, dept_id, shift_id, status: Keyword arguments for ShiftAssign fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'assign_id': assign_id,
			'from_date': from_date,
			'to_date': to_date,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'shift_id': shift_id,
			'status': status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ShiftAssignTempSerializer(data=data_create)
        serializer_live=ShiftAssignLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ShiftAssign'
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

def update_shiftassign_temp(code,type,assign_id=None, from_date=None, to_date=None, emp_id=None, dept_id=None, shift_id=None, status=None):
    """
    Updates a ShiftAssign instance with the provided data.
    
    Args:
        shiftassign_id (int): ID of the ShiftAssign to update.
        assign_id=None, from_date=None, to_date=None, emp_id=None, dept_id=None, shift_id=None, status=None: Keyword arguments for ShiftAssign fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ShiftAssign',code):

            existing_instance = ShiftAssignTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'assign_id': assign_id,
			'from_date': from_date,
			'to_date': to_date,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'shift_id': shift_id,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ShiftAssignTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ShiftAssign'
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
                data={'assign_id': assign_id,
			'from_date': from_date,
			'to_date': to_date,
			'emp_id': emp_id,
			'dept_id': dept_id,
			'shift_id': shift_id,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ShiftAssignTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ShiftAssign'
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
     
    except  ShiftAssignTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_shiftassign(shiftassign_id=None):
    """
    Retrieves and serializes a ShiftAssign instance by its ID or all instances if ID is None.
    
    Args:
        ShiftAssign_id (int, optional): ID of the ShiftAssign to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if shiftassign_id is not None:
            record = ShiftAssignTemp.objects.get(pk=shiftassign_id,branch_id=branch_id)
            serializer = ShiftAssignTempSerializer(record).data
        else:
            obj = ShiftAssignLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ShiftAssign')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ShiftAssign').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ShiftAssign')
            live_data = ShiftAssignLiveSerializer(obj, many=True).data
            temp_data = ShiftAssignTempSerializer(obj_pa, many=True).data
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


def view_shiftassign_single(code):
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

        record = ShiftAssignLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ShiftAssignLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_shiftassign(shiftassign_id,model_name):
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

        record = ShiftAssignTemp.objects.get(pk=shiftassign_id,branch_id=branch_id)
        serializer = ShiftAssignTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'shiftassign':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_shiftassign(shiftassign_id,model_name):
    """
    Deletes a ShiftAssign instance with the given ID.
    
    Args:
        shiftassign_id (int): ID of the ShiftAssign to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ShiftAssign', shiftassign_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, shiftassign_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=shiftassign_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ShiftAssignLive.objects.get(pk=shiftassign_id,branch_id=branch_id)
            serializer = ShiftAssignLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ShiftAssign', shiftassign_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ShiftAssign':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ShiftAssignLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_shiftassign_tempdata(shiftassign_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ShiftAssignTemp.objects.get(code=shiftassign_id,branch_id=branch_id)
        serializer = ShiftAssignTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_shiftassign_live(shiftassign_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ShiftAssignLive.objects.get(code=shiftassign_id,branch_id=branch_id)
        serializer = ShiftAssignLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ShiftAssign(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ShiftAssignTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ShiftAssignTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ShiftAssign(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ShiftAssignLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ShiftAssignTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from hr.models import *


def create_uploaddocument(file_id, employee_id, title, file):
    """
    Creates a UploadDocument instance with the provided data.
        Args:
        file_id, employee_id, title, file: Keyword arguments for UploadDocument fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'file_id': file_id,
			'employee_id': employee_id,
			'title': title,
			'file': file,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = UploadDocumentTempSerializer(data=data_create)
        serializer_live=UploadDocumentLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='UploadDocument'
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

def update_uploaddocument_temp(code,type,file_id=None, employee_id=None, title=None, file=None):
    """
    Updates a UploadDocument instance with the provided data.
    
    Args:
        uploaddocument_id (int): ID of the UploadDocument to update.
        file_id=None, employee_id=None, title=None, file=None: Keyword arguments for UploadDocument fields to update.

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

        if  is_have_permission(request,APP_NAME, 'UploadDocument',code):

            existing_instance = UploadDocumentTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'file_id': file_id,
			'employee_id': employee_id,
			'title': title,
			'file': file,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = UploadDocumentTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='UploadDocument'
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
                data={'file_id': file_id,
			'employee_id': employee_id,
			'title': title,
			'file': file,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = UploadDocumentTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='UploadDocument'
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
     
    except  UploadDocumentTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_uploaddocument(uploaddocument_id=None):
    """
    Retrieves and serializes a UploadDocument instance by its ID or all instances if ID is None.
    
    Args:
        UploadDocument_id (int, optional): ID of the UploadDocument to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if uploaddocument_id is not None:
            record = UploadDocumentTemp.objects.get(pk=uploaddocument_id,branch_id=branch_id)
            serializer = UploadDocumentTempSerializer(record).data
        else:
            obj = UploadDocumentLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='UploadDocument')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'UploadDocument').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'UploadDocument')
            live_data = UploadDocumentLiveSerializer(obj, many=True).data
            temp_data = UploadDocumentTempSerializer(obj_pa, many=True).data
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


def view_uploaddocument_single(code):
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

        record = UploadDocumentLive.objects.get(pk=code,branch_id=branch_id)
        serializer = UploadDocumentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_uploaddocument(uploaddocument_id,model_name):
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

        record = UploadDocumentTemp.objects.get(pk=uploaddocument_id,branch_id=branch_id)
        serializer = UploadDocumentTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'uploaddocument':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_uploaddocument(uploaddocument_id,model_name):
    """
    Deletes a UploadDocument instance with the given ID.
    
    Args:
        uploaddocument_id (int): ID of the UploadDocument to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'UploadDocument', uploaddocument_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, uploaddocument_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=uploaddocument_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = UploadDocumentLive.objects.get(pk=uploaddocument_id,branch_id=branch_id)
            serializer = UploadDocumentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'UploadDocument', uploaddocument_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'UploadDocument':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except UploadDocumentLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_uploaddocument_tempdata(uploaddocument_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = UploadDocumentTemp.objects.get(code=uploaddocument_id,branch_id=branch_id)
        serializer = UploadDocumentTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_uploaddocument_live(uploaddocument_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = UploadDocumentLive.objects.get(code=uploaddocument_id,branch_id=branch_id)
        serializer = UploadDocumentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_UploadDocument(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=UploadDocumentTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except UploadDocumentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_UploadDocument(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=UploadDocumentLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except UploadDocumentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_filetitlemaster(title, description):
    """
    Creates a FileTitleMaster instance with the provided data.
        Args:
        title, description: Keyword arguments for FileTitleMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'title': title,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = FileTitleMasterTempSerializer(data=data_create)
        serializer_live=FileTitleMasterLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='FileTitleMaster'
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

def update_filetitlemaster_temp(code,type,title=None, description=None):
    """
    Updates a FileTitleMaster instance with the provided data.
    
    Args:
        filetitlemaster_id (int): ID of the FileTitleMaster to update.
        title=None, description=None: Keyword arguments for FileTitleMaster fields to update.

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

        if  is_have_permission(request,APP_NAME, 'FileTitleMaster',code):

            existing_instance = FileTitleMasterTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'title': title,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileTitleMasterTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileTitleMaster'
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
                data={'title': title,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileTitleMasterTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileTitleMaster'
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
     
    except  FileTitleMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_filetitlemaster(filetitlemaster_id=None):
    """
    Retrieves and serializes a FileTitleMaster instance by its ID or all instances if ID is None.
    
    Args:
        FileTitleMaster_id (int, optional): ID of the FileTitleMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if filetitlemaster_id is not None:
            record = FileTitleMasterTemp.objects.get(pk=filetitlemaster_id,branch_id=branch_id)
            serializer = FileTitleMasterTempSerializer(record).data
        else:
            obj = FileTitleMasterLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='FileTitleMaster')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'FileTitleMaster').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'FileTitleMaster')
            live_data = FileTitleMasterLiveSerializer(obj, many=True).data
            temp_data = FileTitleMasterTempSerializer(obj_pa, many=True).data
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


def view_filetitlemaster_single(code):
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

        record = FileTitleMasterLive.objects.get(pk=code,branch_id=branch_id)
        serializer = FileTitleMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_filetitlemaster(filetitlemaster_id,model_name):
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

        record = FileTitleMasterTemp.objects.get(pk=filetitlemaster_id,branch_id=branch_id)
        serializer = FileTitleMasterTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'filetitlemaster':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_filetitlemaster(filetitlemaster_id,model_name):
    """
    Deletes a FileTitleMaster instance with the given ID.
    
    Args:
        filetitlemaster_id (int): ID of the FileTitleMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'FileTitleMaster', filetitlemaster_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, filetitlemaster_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=filetitlemaster_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = FileTitleMasterLive.objects.get(pk=filetitlemaster_id,branch_id=branch_id)
            serializer = FileTitleMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'FileTitleMaster', filetitlemaster_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'FileTitleMaster':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except FileTitleMasterLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_filetitlemaster_tempdata(filetitlemaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileTitleMasterTemp.objects.get(code=filetitlemaster_id,branch_id=branch_id)
        serializer = FileTitleMasterTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_filetitlemaster_live(filetitlemaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileTitleMasterLive.objects.get(code=filetitlemaster_id,branch_id=branch_id)
        serializer = FileTitleMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_FileTitleMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileTitleMasterTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except FileTitleMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_FileTitleMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileTitleMasterLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except FileTitleMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




