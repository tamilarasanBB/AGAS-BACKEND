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


def create_checklistcomplaintsmaster(complaints, status, description):
    """
    Creates a ChecklistComplaintsMaster instance with the provided data.
        Args:
        complaints, status, description: Keyword arguments for ChecklistComplaintsMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'complaints': complaints,
			'status': status,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ChecklistComplaintsMasterTempSerializer(data=data_create)
        serializer_live=ChecklistComplaintsMasterLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ChecklistComplaintsMaster'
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

def update_checklistcomplaintsmaster_temp(code,type,complaints=None, status=None, description=None):
    """
    Updates a ChecklistComplaintsMaster instance with the provided data.
    
    Args:
        checklistcomplaintsmaster_id (int): ID of the ChecklistComplaintsMaster to update.
        complaints=None, status=None, description=None: Keyword arguments for ChecklistComplaintsMaster fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ChecklistComplaintsMaster',code):

            existing_instance = ChecklistComplaintsMasterTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'complaints': complaints,
			'status': status,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChecklistComplaintsMasterTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChecklistComplaintsMaster'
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
                data={'complaints': complaints,
			'status': status,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChecklistComplaintsMasterTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChecklistComplaintsMaster'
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
     
    except  ChecklistComplaintsMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_checklistcomplaintsmaster(checklistcomplaintsmaster_id=None):
    """
    Retrieves and serializes a ChecklistComplaintsMaster instance by its ID or all instances if ID is None.
    
    Args:
        ChecklistComplaintsMaster_id (int, optional): ID of the ChecklistComplaintsMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if checklistcomplaintsmaster_id is not None:
            record = ChecklistComplaintsMasterTemp.objects.get(pk=checklistcomplaintsmaster_id,branch_id=branch_id)
            serializer = ChecklistComplaintsMasterTempSerializer(record).data
        else:
            obj = ChecklistComplaintsMasterLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ChecklistComplaintsMaster')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ChecklistComplaintsMaster').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ChecklistComplaintsMaster')
            live_data = ChecklistComplaintsMasterLiveSerializer(obj, many=True).data
            temp_data = ChecklistComplaintsMasterTempSerializer(obj_pa, many=True).data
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


def view_checklistcomplaintsmaster_single(code):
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

        record = ChecklistComplaintsMasterLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ChecklistComplaintsMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_checklistcomplaintsmaster(checklistcomplaintsmaster_id,model_name):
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

        record = ChecklistComplaintsMasterTemp.objects.get(pk=checklistcomplaintsmaster_id,branch_id=branch_id)
        serializer = ChecklistComplaintsMasterTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'checklistcomplaintsmaster':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_checklistcomplaintsmaster(checklistcomplaintsmaster_id,model_name):
    """
    Deletes a ChecklistComplaintsMaster instance with the given ID.
    
    Args:
        checklistcomplaintsmaster_id (int): ID of the ChecklistComplaintsMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ChecklistComplaintsMaster', checklistcomplaintsmaster_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, checklistcomplaintsmaster_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=checklistcomplaintsmaster_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ChecklistComplaintsMasterLive.objects.get(pk=checklistcomplaintsmaster_id,branch_id=branch_id)
            serializer = ChecklistComplaintsMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ChecklistComplaintsMaster', checklistcomplaintsmaster_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ChecklistComplaintsMaster':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ChecklistComplaintsMasterLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_checklistcomplaintsmaster_tempdata(checklistcomplaintsmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChecklistComplaintsMasterTemp.objects.get(code=checklistcomplaintsmaster_id,branch_id=branch_id)
        serializer = ChecklistComplaintsMasterTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_checklistcomplaintsmaster_live(checklistcomplaintsmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChecklistComplaintsMasterLive.objects.get(code=checklistcomplaintsmaster_id,branch_id=branch_id)
        serializer = ChecklistComplaintsMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ChecklistComplaintsMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChecklistComplaintsMasterTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ChecklistComplaintsMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ChecklistComplaintsMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChecklistComplaintsMasterLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ChecklistComplaintsMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_mrdrackmaster(wing_name, floor_name, room_number, rack_no):
    """
    Creates a MRDRackMaster instance with the provided data.
        Args:
        wing_name, floor_name, room_number, rack_no: Keyword arguments for MRDRackMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'wing_name': wing_name,
			'floor_name': floor_name,
			'room_number': room_number,
			'rack_no': rack_no,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = MRDRackMasterTempSerializer(data=data_create)
        serializer_live=MRDRackMasterLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='MRDRackMaster'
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

def update_mrdrackmaster_temp(code,type,wing_name=None, floor_name=None, room_number=None, rack_no=None):
    """
    Updates a MRDRackMaster instance with the provided data.
    
    Args:
        mrdrackmaster_id (int): ID of the MRDRackMaster to update.
        wing_name=None, floor_name=None, room_number=None, rack_no=None: Keyword arguments for MRDRackMaster fields to update.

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

        if  is_have_permission(request,APP_NAME, 'MRDRackMaster',code):

            existing_instance = MRDRackMasterTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'wing_name': wing_name,
			'floor_name': floor_name,
			'room_number': room_number,
			'rack_no': rack_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MRDRackMasterTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MRDRackMaster'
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
                data={'wing_name': wing_name,
			'floor_name': floor_name,
			'room_number': room_number,
			'rack_no': rack_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MRDRackMasterTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MRDRackMaster'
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
     
    except  MRDRackMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_mrdrackmaster(mrdrackmaster_id=None):
    """
    Retrieves and serializes a MRDRackMaster instance by its ID or all instances if ID is None.
    
    Args:
        MRDRackMaster_id (int, optional): ID of the MRDRackMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if mrdrackmaster_id is not None:
            record = MRDRackMasterTemp.objects.get(pk=mrdrackmaster_id,branch_id=branch_id)
            serializer = MRDRackMasterTempSerializer(record).data
        else:
            obj = MRDRackMasterLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='MRDRackMaster')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'MRDRackMaster').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'MRDRackMaster')
            live_data = MRDRackMasterLiveSerializer(obj, many=True).data
            temp_data = MRDRackMasterTempSerializer(obj_pa, many=True).data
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


def view_mrdrackmaster_single(code):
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

        record = MRDRackMasterLive.objects.get(pk=code,branch_id=branch_id)
        serializer = MRDRackMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_mrdrackmaster(mrdrackmaster_id,model_name):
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

        record = MRDRackMasterTemp.objects.get(pk=mrdrackmaster_id,branch_id=branch_id)
        serializer = MRDRackMasterTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'mrdrackmaster':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_mrdrackmaster(mrdrackmaster_id,model_name):
    """
    Deletes a MRDRackMaster instance with the given ID.
    
    Args:
        mrdrackmaster_id (int): ID of the MRDRackMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'MRDRackMaster', mrdrackmaster_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, mrdrackmaster_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=mrdrackmaster_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = MRDRackMasterLive.objects.get(pk=mrdrackmaster_id,branch_id=branch_id)
            serializer = MRDRackMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'MRDRackMaster', mrdrackmaster_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'MRDRackMaster':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except MRDRackMasterLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_mrdrackmaster_tempdata(mrdrackmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MRDRackMasterTemp.objects.get(code=mrdrackmaster_id,branch_id=branch_id)
        serializer = MRDRackMasterTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_mrdrackmaster_live(mrdrackmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MRDRackMasterLive.objects.get(code=mrdrackmaster_id,branch_id=branch_id)
        serializer = MRDRackMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_MRDRackMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MRDRackMasterTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except MRDRackMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_MRDRackMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MRDRackMasterLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except MRDRackMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_birthregistrations(birth_id, first_name, middle_name, last_name, suffix, gender, birthdate, birth_time, place_of_birth, address, city, state, zip_code, type_of_birth, birth_order, body_weight, mother_name, mother_dob, father_name, father_dob, mobile_number, parents_address):
    """
    Creates a BirthRegistrations instance with the provided data.
        Args:
        birth_id, first_name, middle_name, last_name, suffix, gender, birthdate, birth_time, place_of_birth, address, city, state, zip_code, type_of_birth, birth_order, body_weight, mother_name, mother_dob, father_name, father_dob, mobile_number, parents_address: Keyword arguments for BirthRegistrations fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'birth_id': birth_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'suffix': suffix,
			'gender': gender,
			'birthdate': birthdate,
			'birth_time': birth_time,
			'place_of_birth': place_of_birth,
			'address': address,
			'city': city,
			'state': state,
			'zip_code': zip_code,
			'type_of_birth': type_of_birth,
			'birth_order': birth_order,
			'body_weight': body_weight,
			'mother_name': mother_name,
			'mother_dob': mother_dob,
			'father_name': father_name,
			'father_dob': father_dob,
			'mobile_number': mobile_number,
			'parents_address': parents_address,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = BirthRegistrationsTempSerializer(data=data_create)
        serializer_live=BirthRegistrationsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='BirthRegistrations'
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

def update_birthregistrations_temp(code,type,birth_id=None, first_name=None, middle_name=None, last_name=None, suffix=None, gender=None, birthdate=None, birth_time=None, place_of_birth=None, address=None, city=None, state=None, zip_code=None, type_of_birth=None, birth_order=None, body_weight=None, mother_name=None, mother_dob=None, father_name=None, father_dob=None, mobile_number=None, parents_address=None):
    """
    Updates a BirthRegistrations instance with the provided data.
    
    Args:
        birthregistrations_id (int): ID of the BirthRegistrations to update.
        birth_id=None, first_name=None, middle_name=None, last_name=None, suffix=None, gender=None, birthdate=None, birth_time=None, place_of_birth=None, address=None, city=None, state=None, zip_code=None, type_of_birth=None, birth_order=None, body_weight=None, mother_name=None, mother_dob=None, father_name=None, father_dob=None, mobile_number=None, parents_address=None: Keyword arguments for BirthRegistrations fields to update.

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

        if  is_have_permission(request,APP_NAME, 'BirthRegistrations',code):

            existing_instance = BirthRegistrationsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'birth_id': birth_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'suffix': suffix,
			'gender': gender,
			'birthdate': birthdate,
			'birth_time': birth_time,
			'place_of_birth': place_of_birth,
			'address': address,
			'city': city,
			'state': state,
			'zip_code': zip_code,
			'type_of_birth': type_of_birth,
			'birth_order': birth_order,
			'body_weight': body_weight,
			'mother_name': mother_name,
			'mother_dob': mother_dob,
			'father_name': father_name,
			'father_dob': father_dob,
			'mobile_number': mobile_number,
			'parents_address': parents_address,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BirthRegistrationsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BirthRegistrations'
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
                data={'birth_id': birth_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'suffix': suffix,
			'gender': gender,
			'birthdate': birthdate,
			'birth_time': birth_time,
			'place_of_birth': place_of_birth,
			'address': address,
			'city': city,
			'state': state,
			'zip_code': zip_code,
			'type_of_birth': type_of_birth,
			'birth_order': birth_order,
			'body_weight': body_weight,
			'mother_name': mother_name,
			'mother_dob': mother_dob,
			'father_name': father_name,
			'father_dob': father_dob,
			'mobile_number': mobile_number,
			'parents_address': parents_address,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BirthRegistrationsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BirthRegistrations'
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
     
    except  BirthRegistrationsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_birthregistrations(birthregistrations_id=None):
    """
    Retrieves and serializes a BirthRegistrations instance by its ID or all instances if ID is None.
    
    Args:
        BirthRegistrations_id (int, optional): ID of the BirthRegistrations to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if birthregistrations_id is not None:
            record = BirthRegistrationsTemp.objects.get(pk=birthregistrations_id,branch_id=branch_id)
            serializer = BirthRegistrationsTempSerializer(record).data
        else:
            obj = BirthRegistrationsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='BirthRegistrations')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'BirthRegistrations').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'BirthRegistrations')
            live_data = BirthRegistrationsLiveSerializer(obj, many=True).data
            temp_data = BirthRegistrationsTempSerializer(obj_pa, many=True).data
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


def view_birthregistrations_single(code):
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

        record = BirthRegistrationsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = BirthRegistrationsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_birthregistrations(birthregistrations_id,model_name):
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

        record = BirthRegistrationsTemp.objects.get(pk=birthregistrations_id,branch_id=branch_id)
        serializer = BirthRegistrationsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'birthregistrations':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_birthregistrations(birthregistrations_id,model_name):
    """
    Deletes a BirthRegistrations instance with the given ID.
    
    Args:
        birthregistrations_id (int): ID of the BirthRegistrations to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'BirthRegistrations', birthregistrations_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, birthregistrations_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=birthregistrations_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = BirthRegistrationsLive.objects.get(pk=birthregistrations_id,branch_id=branch_id)
            serializer = BirthRegistrationsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'BirthRegistrations', birthregistrations_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'BirthRegistrations':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except BirthRegistrationsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_birthregistrations_tempdata(birthregistrations_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BirthRegistrationsTemp.objects.get(code=birthregistrations_id,branch_id=branch_id)
        serializer = BirthRegistrationsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_birthregistrations_live(birthregistrations_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BirthRegistrationsLive.objects.get(code=birthregistrations_id,branch_id=branch_id)
        serializer = BirthRegistrationsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_BirthRegistrations(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BirthRegistrationsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except BirthRegistrationsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BirthRegistrations(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BirthRegistrationsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except BirthRegistrationsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_deathregistrations(death_id, first_name, middle_name, last_name, gender, date_of_death, death_time, age, address, city, state, zip_code, material_status, mother_name, father_name, surviving_spouse, place_of_death, type_of_place_of_death, death_occupied_hospital, method_deposition, death_address, disposition_address, disposition_zipcode, name_funeral, name_funeral_service_agent, license_no, funeral_facility_address, funeral_facility_zipcode, case_death, autopsy, autopsy_find_reason, manner_of_death, name_of_certifier, license_number, date_signed):
    """
    Creates a DeathRegistrations instance with the provided data.
        Args:
        death_id, first_name, middle_name, last_name, gender, date_of_death, death_time, age, address, city, state, zip_code, material_status, mother_name, father_name, surviving_spouse, place_of_death, type_of_place_of_death, death_occupied_hospital, method_deposition, death_address, disposition_address, disposition_zipcode, name_funeral, name_funeral_service_agent, license_no, funeral_facility_address, funeral_facility_zipcode, case_death, autopsy, autopsy_find_reason, manner_of_death, name_of_certifier, license_number, date_signed: Keyword arguments for DeathRegistrations fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'death_id': death_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'gender': gender,
			'date_of_death': date_of_death,
			'death_time': death_time,
			'age': age,
			'address': address,
			'city': city,
			'state': state,
			'zip_code': zip_code,
			'material_status': material_status,
			'mother_name': mother_name,
			'father_name': father_name,
			'surviving_spouse': surviving_spouse,
			'place_of_death': place_of_death,
			'type_of_place_of_death': type_of_place_of_death,
			'death_occupied_hospital': death_occupied_hospital,
			'method_deposition': method_deposition,
			'death_address': death_address,
			'disposition_address': disposition_address,
			'disposition_zipcode': disposition_zipcode,
			'name_funeral': name_funeral,
			'name_funeral_service_agent': name_funeral_service_agent,
			'license_no': license_no,
			'funeral_facility_address': funeral_facility_address,
			'funeral_facility_zipcode': funeral_facility_zipcode,
			'case_death': case_death,
			'autopsy': autopsy,
			'autopsy_find_reason': autopsy_find_reason,
			'manner_of_death': manner_of_death,
			'name_of_certifier': name_of_certifier,
			'license_number': license_number,
			'date_signed': date_signed,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DeathRegistrationsTempSerializer(data=data_create)
        serializer_live=DeathRegistrationsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DeathRegistrations'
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

def update_deathregistrations_temp(code,type,death_id=None, first_name=None, middle_name=None, last_name=None, gender=None, date_of_death=None, death_time=None, age=None, address=None, city=None, state=None, zip_code=None, material_status=None, mother_name=None, father_name=None, surviving_spouse=None, place_of_death=None, type_of_place_of_death=None, death_occupied_hospital=None, method_deposition=None, death_address=None, disposition_address=None, disposition_zipcode=None, name_funeral=None, name_funeral_service_agent=None, license_no=None, funeral_facility_address=None, funeral_facility_zipcode=None, case_death=None, autopsy=None, autopsy_find_reason=None, manner_of_death=None, name_of_certifier=None, license_number=None, date_signed=None):
    """
    Updates a DeathRegistrations instance with the provided data.
    
    Args:
        deathregistrations_id (int): ID of the DeathRegistrations to update.
        death_id=None, first_name=None, middle_name=None, last_name=None, gender=None, date_of_death=None, death_time=None, age=None, address=None, city=None, state=None, zip_code=None, material_status=None, mother_name=None, father_name=None, surviving_spouse=None, place_of_death=None, type_of_place_of_death=None, death_occupied_hospital=None, method_deposition=None, death_address=None, disposition_address=None, disposition_zipcode=None, name_funeral=None, name_funeral_service_agent=None, license_no=None, funeral_facility_address=None, funeral_facility_zipcode=None, case_death=None, autopsy=None, autopsy_find_reason=None, manner_of_death=None, name_of_certifier=None, license_number=None, date_signed=None: Keyword arguments for DeathRegistrations fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DeathRegistrations',code):

            existing_instance = DeathRegistrationsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'death_id': death_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'gender': gender,
			'date_of_death': date_of_death,
			'death_time': death_time,
			'age': age,
			'address': address,
			'city': city,
			'state': state,
			'zip_code': zip_code,
			'material_status': material_status,
			'mother_name': mother_name,
			'father_name': father_name,
			'surviving_spouse': surviving_spouse,
			'place_of_death': place_of_death,
			'type_of_place_of_death': type_of_place_of_death,
			'death_occupied_hospital': death_occupied_hospital,
			'method_deposition': method_deposition,
			'death_address': death_address,
			'disposition_address': disposition_address,
			'disposition_zipcode': disposition_zipcode,
			'name_funeral': name_funeral,
			'name_funeral_service_agent': name_funeral_service_agent,
			'license_no': license_no,
			'funeral_facility_address': funeral_facility_address,
			'funeral_facility_zipcode': funeral_facility_zipcode,
			'case_death': case_death,
			'autopsy': autopsy,
			'autopsy_find_reason': autopsy_find_reason,
			'manner_of_death': manner_of_death,
			'name_of_certifier': name_of_certifier,
			'license_number': license_number,
			'date_signed': date_signed,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DeathRegistrationsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DeathRegistrations'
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
                data={'death_id': death_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'gender': gender,
			'date_of_death': date_of_death,
			'death_time': death_time,
			'age': age,
			'address': address,
			'city': city,
			'state': state,
			'zip_code': zip_code,
			'material_status': material_status,
			'mother_name': mother_name,
			'father_name': father_name,
			'surviving_spouse': surviving_spouse,
			'place_of_death': place_of_death,
			'type_of_place_of_death': type_of_place_of_death,
			'death_occupied_hospital': death_occupied_hospital,
			'method_deposition': method_deposition,
			'death_address': death_address,
			'disposition_address': disposition_address,
			'disposition_zipcode': disposition_zipcode,
			'name_funeral': name_funeral,
			'name_funeral_service_agent': name_funeral_service_agent,
			'license_no': license_no,
			'funeral_facility_address': funeral_facility_address,
			'funeral_facility_zipcode': funeral_facility_zipcode,
			'case_death': case_death,
			'autopsy': autopsy,
			'autopsy_find_reason': autopsy_find_reason,
			'manner_of_death': manner_of_death,
			'name_of_certifier': name_of_certifier,
			'license_number': license_number,
			'date_signed': date_signed,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DeathRegistrationsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DeathRegistrations'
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
     
    except  DeathRegistrationsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_deathregistrations(deathregistrations_id=None):
    """
    Retrieves and serializes a DeathRegistrations instance by its ID or all instances if ID is None.
    
    Args:
        DeathRegistrations_id (int, optional): ID of the DeathRegistrations to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if deathregistrations_id is not None:
            record = DeathRegistrationsTemp.objects.get(pk=deathregistrations_id,branch_id=branch_id)
            serializer = DeathRegistrationsTempSerializer(record).data
        else:
            obj = DeathRegistrationsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DeathRegistrations')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DeathRegistrations').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DeathRegistrations')
            live_data = DeathRegistrationsLiveSerializer(obj, many=True).data
            temp_data = DeathRegistrationsTempSerializer(obj_pa, many=True).data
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


def view_deathregistrations_single(code):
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

        record = DeathRegistrationsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DeathRegistrationsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_deathregistrations(deathregistrations_id,model_name):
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

        record = DeathRegistrationsTemp.objects.get(pk=deathregistrations_id,branch_id=branch_id)
        serializer = DeathRegistrationsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'deathregistrations':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_deathregistrations(deathregistrations_id,model_name):
    """
    Deletes a DeathRegistrations instance with the given ID.
    
    Args:
        deathregistrations_id (int): ID of the DeathRegistrations to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DeathRegistrations', deathregistrations_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, deathregistrations_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=deathregistrations_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DeathRegistrationsLive.objects.get(pk=deathregistrations_id,branch_id=branch_id)
            serializer = DeathRegistrationsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DeathRegistrations', deathregistrations_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DeathRegistrations':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DeathRegistrationsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_deathregistrations_tempdata(deathregistrations_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DeathRegistrationsTemp.objects.get(code=deathregistrations_id,branch_id=branch_id)
        serializer = DeathRegistrationsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_deathregistrations_live(deathregistrations_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DeathRegistrationsLive.objects.get(code=deathregistrations_id,branch_id=branch_id)
        serializer = DeathRegistrationsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DeathRegistrations(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DeathRegistrationsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DeathRegistrationsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DeathRegistrations(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DeathRegistrationsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DeathRegistrationsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from mrd.models import *
from in_patient.models import *
from registration.models import *
from master.models import *


def create_filerequest(file_request_id, complaint_name, admission_id, uhid, doctor, sended_date, received_date, requester_name, request_reason, reason_canceled):
    """
    Creates a FileRequest instance with the provided data.
        Args:
        file_request_id, complaint_name, admission_id, uhid, doctor, sended_date, received_date, requester_name, request_reason, reason_canceled: Keyword arguments for FileRequest fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'file_request_id': file_request_id,
			'complaint_name': complaint_name,
			'admission_id': admission_id,
			'uhid': uhid,
			'doctor': doctor,
			'sended_date': sended_date,
			'received_date': received_date,
			'requester_name': requester_name,
			'request_reason': request_reason,
			'reason_canceled': reason_canceled,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = FileRequestTempSerializer(data=data_create)
        serializer_live=FileRequestLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='FileRequest'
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

def update_filerequest_temp(code,type,file_request_id=None, complaint_name=None, admission_id=None, uhid=None, doctor=None, sended_date=None, received_date=None, requester_name=None, request_reason=None, reason_canceled=None):
    """
    Updates a FileRequest instance with the provided data.
    
    Args:
        filerequest_id (int): ID of the FileRequest to update.
        file_request_id=None, complaint_name=None, admission_id=None, uhid=None, doctor=None, sended_date=None, received_date=None, requester_name=None, request_reason=None, reason_canceled=None: Keyword arguments for FileRequest fields to update.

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

        if  is_have_permission(request,APP_NAME, 'FileRequest',code):

            existing_instance = FileRequestTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'file_request_id': file_request_id,
			'complaint_name': complaint_name,
			'admission_id': admission_id,
			'uhid': uhid,
			'doctor': doctor,
			'sended_date': sended_date,
			'received_date': received_date,
			'requester_name': requester_name,
			'request_reason': request_reason,
			'reason_canceled': reason_canceled,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileRequestTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileRequest'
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
                data={'file_request_id': file_request_id,
			'complaint_name': complaint_name,
			'admission_id': admission_id,
			'uhid': uhid,
			'doctor': doctor,
			'sended_date': sended_date,
			'received_date': received_date,
			'requester_name': requester_name,
			'request_reason': request_reason,
			'reason_canceled': reason_canceled,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileRequestTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileRequest'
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
     
    except  FileRequestTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_filerequest(filerequest_id=None):
    """
    Retrieves and serializes a FileRequest instance by its ID or all instances if ID is None.
    
    Args:
        FileRequest_id (int, optional): ID of the FileRequest to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if filerequest_id is not None:
            record = FileRequestTemp.objects.get(pk=filerequest_id,branch_id=branch_id)
            serializer = FileRequestTempSerializer(record).data
        else:
            obj = FileRequestLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='FileRequest')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'FileRequest').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'FileRequest')
            live_data = FileRequestLiveSerializer(obj, many=True).data
            temp_data = FileRequestTempSerializer(obj_pa, many=True).data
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


def view_filerequest_single(code):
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

        record = FileRequestLive.objects.get(pk=code,branch_id=branch_id)
        serializer = FileRequestLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_filerequest(filerequest_id,model_name):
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

        record = FileRequestTemp.objects.get(pk=filerequest_id,branch_id=branch_id)
        serializer = FileRequestTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'filerequest':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_filerequest(filerequest_id,model_name):
    """
    Deletes a FileRequest instance with the given ID.
    
    Args:
        filerequest_id (int): ID of the FileRequest to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'FileRequest', filerequest_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, filerequest_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=filerequest_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = FileRequestLive.objects.get(pk=filerequest_id,branch_id=branch_id)
            serializer = FileRequestLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'FileRequest', filerequest_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'FileRequest':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except FileRequestLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_filerequest_tempdata(filerequest_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileRequestTemp.objects.get(code=filerequest_id,branch_id=branch_id)
        serializer = FileRequestTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_filerequest_live(filerequest_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileRequestLive.objects.get(code=filerequest_id,branch_id=branch_id)
        serializer = FileRequestLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_FileRequest(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileRequestTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except FileRequestTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_FileRequest(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileRequestLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except FileRequestTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from in_patient.models import *
from mrd.models import *


def create_filerequestmrdcomplaints(file_request_id, admission_id, complaint_name, sending_date, received_date):
    """
    Creates a FileRequestMRDComplaints instance with the provided data.
        Args:
        file_request_id, admission_id, complaint_name, sending_date, received_date: Keyword arguments for FileRequestMRDComplaints fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'file_request_id': file_request_id,
			'admission_id': admission_id,
			'complaint_name': complaint_name,
			'sending_date': sending_date,
			'received_date': received_date,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = FileRequestMRDComplaintsTempSerializer(data=data_create)
        serializer_live=FileRequestMRDComplaintsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='FileRequestMRDComplaints'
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

def update_filerequestmrdcomplaints_temp(code,type,file_request_id=None, admission_id=None, complaint_name=None, sending_date=None, received_date=None):
    """
    Updates a FileRequestMRDComplaints instance with the provided data.
    
    Args:
        filerequestmrdcomplaints_id (int): ID of the FileRequestMRDComplaints to update.
        file_request_id=None, admission_id=None, complaint_name=None, sending_date=None, received_date=None: Keyword arguments for FileRequestMRDComplaints fields to update.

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

        if  is_have_permission(request,APP_NAME, 'FileRequestMRDComplaints',code):

            existing_instance = FileRequestMRDComplaintsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'file_request_id': file_request_id,
			'admission_id': admission_id,
			'complaint_name': complaint_name,
			'sending_date': sending_date,
			'received_date': received_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileRequestMRDComplaintsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileRequestMRDComplaints'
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
                data={'file_request_id': file_request_id,
			'admission_id': admission_id,
			'complaint_name': complaint_name,
			'sending_date': sending_date,
			'received_date': received_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileRequestMRDComplaintsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileRequestMRDComplaints'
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
     
    except  FileRequestMRDComplaintsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_filerequestmrdcomplaints(filerequestmrdcomplaints_id=None):
    """
    Retrieves and serializes a FileRequestMRDComplaints instance by its ID or all instances if ID is None.
    
    Args:
        FileRequestMRDComplaints_id (int, optional): ID of the FileRequestMRDComplaints to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if filerequestmrdcomplaints_id is not None:
            record = FileRequestMRDComplaintsTemp.objects.get(pk=filerequestmrdcomplaints_id,branch_id=branch_id)
            serializer = FileRequestMRDComplaintsTempSerializer(record).data
        else:
            obj = FileRequestMRDComplaintsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='FileRequestMRDComplaints')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'FileRequestMRDComplaints').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'FileRequestMRDComplaints')
            live_data = FileRequestMRDComplaintsLiveSerializer(obj, many=True).data
            temp_data = FileRequestMRDComplaintsTempSerializer(obj_pa, many=True).data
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


def view_filerequestmrdcomplaints_single(code):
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

        record = FileRequestMRDComplaintsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = FileRequestMRDComplaintsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_filerequestmrdcomplaints(filerequestmrdcomplaints_id,model_name):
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

        record = FileRequestMRDComplaintsTemp.objects.get(pk=filerequestmrdcomplaints_id,branch_id=branch_id)
        serializer = FileRequestMRDComplaintsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'filerequestmrdcomplaints':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_filerequestmrdcomplaints(filerequestmrdcomplaints_id,model_name):
    """
    Deletes a FileRequestMRDComplaints instance with the given ID.
    
    Args:
        filerequestmrdcomplaints_id (int): ID of the FileRequestMRDComplaints to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'FileRequestMRDComplaints', filerequestmrdcomplaints_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, filerequestmrdcomplaints_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=filerequestmrdcomplaints_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = FileRequestMRDComplaintsLive.objects.get(pk=filerequestmrdcomplaints_id,branch_id=branch_id)
            serializer = FileRequestMRDComplaintsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'FileRequestMRDComplaints', filerequestmrdcomplaints_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'FileRequestMRDComplaints':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except FileRequestMRDComplaintsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_filerequestmrdcomplaints_tempdata(filerequestmrdcomplaints_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileRequestMRDComplaintsTemp.objects.get(code=filerequestmrdcomplaints_id,branch_id=branch_id)
        serializer = FileRequestMRDComplaintsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_filerequestmrdcomplaints_live(filerequestmrdcomplaints_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileRequestMRDComplaintsLive.objects.get(code=filerequestmrdcomplaints_id,branch_id=branch_id)
        serializer = FileRequestMRDComplaintsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_FileRequestMRDComplaints(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileRequestMRDComplaintsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except FileRequestMRDComplaintsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_FileRequestMRDComplaints(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileRequestMRDComplaintsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except FileRequestMRDComplaintsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *
from appointment.models import *


def create_checklistparent(file_no, uhid, admission_id, doctor, requested_id):
    """
    Creates a ChecklistParent instance with the provided data.
        Args:
        file_no, uhid, admission_id, doctor, requested_id: Keyword arguments for ChecklistParent fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'file_no': file_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'doctor': doctor,
			'requested_id': requested_id,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ChecklistParentTempSerializer(data=data_create)
        serializer_live=ChecklistParentLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ChecklistParent'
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

def update_checklistparent_temp(code,type,file_no=None, uhid=None, admission_id=None, doctor=None, requested_id=None):
    """
    Updates a ChecklistParent instance with the provided data.
    
    Args:
        checklistparent_id (int): ID of the ChecklistParent to update.
        file_no=None, uhid=None, admission_id=None, doctor=None, requested_id=None: Keyword arguments for ChecklistParent fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ChecklistParent',code):

            existing_instance = ChecklistParentTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'file_no': file_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'doctor': doctor,
			'requested_id': requested_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChecklistParentTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChecklistParent'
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
                data={'file_no': file_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'doctor': doctor,
			'requested_id': requested_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChecklistParentTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChecklistParent'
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
     
    except  ChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_checklistparent(checklistparent_id=None):
    """
    Retrieves and serializes a ChecklistParent instance by its ID or all instances if ID is None.
    
    Args:
        ChecklistParent_id (int, optional): ID of the ChecklistParent to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if checklistparent_id is not None:
            record = ChecklistParentTemp.objects.get(pk=checklistparent_id,branch_id=branch_id)
            serializer = ChecklistParentTempSerializer(record).data
        else:
            obj = ChecklistParentLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ChecklistParent')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ChecklistParent').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ChecklistParent')
            live_data = ChecklistParentLiveSerializer(obj, many=True).data
            temp_data = ChecklistParentTempSerializer(obj_pa, many=True).data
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


def view_checklistparent_single(code):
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

        record = ChecklistParentLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ChecklistParentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_checklistparent(checklistparent_id,model_name):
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

        record = ChecklistParentTemp.objects.get(pk=checklistparent_id,branch_id=branch_id)
        serializer = ChecklistParentTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'checklistparent':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_checklistparent(checklistparent_id,model_name):
    """
    Deletes a ChecklistParent instance with the given ID.
    
    Args:
        checklistparent_id (int): ID of the ChecklistParent to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ChecklistParent', checklistparent_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, checklistparent_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=checklistparent_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ChecklistParentLive.objects.get(pk=checklistparent_id,branch_id=branch_id)
            serializer = ChecklistParentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ChecklistParent', checklistparent_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ChecklistParent':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ChecklistParentLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_checklistparent_tempdata(checklistparent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChecklistParentTemp.objects.get(code=checklistparent_id,branch_id=branch_id)
        serializer = ChecklistParentTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_checklistparent_live(checklistparent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChecklistParentLive.objects.get(code=checklistparent_id,branch_id=branch_id)
        serializer = ChecklistParentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ChecklistParent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChecklistParentTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ChecklistParent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChecklistParentLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from mrd.models import *
from in_patient.models import *
from appointment.models import *


def create_checklistchild(file_no, admission_id, complaints, requested_id):
    """
    Creates a ChecklistChild instance with the provided data.
        Args:
        file_no, admission_id, complaints, requested_id: Keyword arguments for ChecklistChild fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'file_no': file_no,
			'admission_id': admission_id,
			'complaints': complaints,
			'requested_id': requested_id,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ChecklistChildTempSerializer(data=data_create)
        serializer_live=ChecklistChildLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ChecklistChild'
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

def update_checklistchild_temp(code,type,file_no=None, admission_id=None, complaints=None, requested_id=None):
    """
    Updates a ChecklistChild instance with the provided data.
    
    Args:
        checklistchild_id (int): ID of the ChecklistChild to update.
        file_no=None, admission_id=None, complaints=None, requested_id=None: Keyword arguments for ChecklistChild fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ChecklistChild',code):

            existing_instance = ChecklistChildTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'file_no': file_no,
			'admission_id': admission_id,
			'complaints': complaints,
			'requested_id': requested_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChecklistChildTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChecklistChild'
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
                data={'file_no': file_no,
			'admission_id': admission_id,
			'complaints': complaints,
			'requested_id': requested_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChecklistChildTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChecklistChild'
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
     
    except  ChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_checklistchild(checklistchild_id=None):
    """
    Retrieves and serializes a ChecklistChild instance by its ID or all instances if ID is None.
    
    Args:
        ChecklistChild_id (int, optional): ID of the ChecklistChild to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if checklistchild_id is not None:
            record = ChecklistChildTemp.objects.get(pk=checklistchild_id,branch_id=branch_id)
            serializer = ChecklistChildTempSerializer(record).data
        else:
            obj = ChecklistChildLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ChecklistChild')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ChecklistChild').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ChecklistChild')
            live_data = ChecklistChildLiveSerializer(obj, many=True).data
            temp_data = ChecklistChildTempSerializer(obj_pa, many=True).data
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


def view_checklistchild_single(code):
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

        record = ChecklistChildLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ChecklistChildLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_checklistchild(checklistchild_id,model_name):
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

        record = ChecklistChildTemp.objects.get(pk=checklistchild_id,branch_id=branch_id)
        serializer = ChecklistChildTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'checklistchild':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_checklistchild(checklistchild_id,model_name):
    """
    Deletes a ChecklistChild instance with the given ID.
    
    Args:
        checklistchild_id (int): ID of the ChecklistChild to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ChecklistChild', checklistchild_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, checklistchild_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=checklistchild_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ChecklistChildLive.objects.get(pk=checklistchild_id,branch_id=branch_id)
            serializer = ChecklistChildLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ChecklistChild', checklistchild_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ChecklistChild':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ChecklistChildLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_checklistchild_tempdata(checklistchild_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChecklistChildTemp.objects.get(code=checklistchild_id,branch_id=branch_id)
        serializer = ChecklistChildTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_checklistchild_live(checklistchild_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChecklistChildLive.objects.get(code=checklistchild_id,branch_id=branch_id)
        serializer = ChecklistChildLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ChecklistChild(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChecklistChildTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ChecklistChild(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChecklistChildLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from mrd.models import *
from master.models import *


def create_filelocation(file, wing_name, floor_name, room_number, rack_no, description):
    """
    Creates a FileLocation instance with the provided data.
        Args:
        file, wing_name, floor_name, room_number, rack_no, description: Keyword arguments for FileLocation fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'file': file,
			'wing_name': wing_name,
			'floor_name': floor_name,
			'room_number': room_number,
			'rack_no': rack_no,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = FileLocationTempSerializer(data=data_create)
        serializer_live=FileLocationLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='FileLocation'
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

def update_filelocation_temp(code,type,file=None, wing_name=None, floor_name=None, room_number=None, rack_no=None, description=None):
    """
    Updates a FileLocation instance with the provided data.
    
    Args:
        filelocation_id (int): ID of the FileLocation to update.
        file=None, wing_name=None, floor_name=None, room_number=None, rack_no=None, description=None: Keyword arguments for FileLocation fields to update.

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

        if  is_have_permission(request,APP_NAME, 'FileLocation',code):

            existing_instance = FileLocationTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'file': file,
			'wing_name': wing_name,
			'floor_name': floor_name,
			'room_number': room_number,
			'rack_no': rack_no,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileLocationTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileLocation'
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
                data={'file': file,
			'wing_name': wing_name,
			'floor_name': floor_name,
			'room_number': room_number,
			'rack_no': rack_no,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileLocationTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileLocation'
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
     
    except  FileLocationTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_filelocation(filelocation_id=None):
    """
    Retrieves and serializes a FileLocation instance by its ID or all instances if ID is None.
    
    Args:
        FileLocation_id (int, optional): ID of the FileLocation to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if filelocation_id is not None:
            record = FileLocationTemp.objects.get(pk=filelocation_id,branch_id=branch_id)
            serializer = FileLocationTempSerializer(record).data
        else:
            obj = FileLocationLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='FileLocation')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'FileLocation').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'FileLocation')
            live_data = FileLocationLiveSerializer(obj, many=True).data
            temp_data = FileLocationTempSerializer(obj_pa, many=True).data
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


def view_filelocation_single(code):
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

        record = FileLocationLive.objects.get(pk=code,branch_id=branch_id)
        serializer = FileLocationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_filelocation(filelocation_id,model_name):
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

        record = FileLocationTemp.objects.get(pk=filelocation_id,branch_id=branch_id)
        serializer = FileLocationTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'filelocation':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_filelocation(filelocation_id,model_name):
    """
    Deletes a FileLocation instance with the given ID.
    
    Args:
        filelocation_id (int): ID of the FileLocation to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'FileLocation', filelocation_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, filelocation_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=filelocation_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = FileLocationLive.objects.get(pk=filelocation_id,branch_id=branch_id)
            serializer = FileLocationLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'FileLocation', filelocation_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'FileLocation':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except FileLocationLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_filelocation_tempdata(filelocation_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileLocationTemp.objects.get(code=filelocation_id,branch_id=branch_id)
        serializer = FileLocationTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_filelocation_live(filelocation_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileLocationLive.objects.get(code=filelocation_id,branch_id=branch_id)
        serializer = FileLocationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_FileLocation(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileLocationTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except FileLocationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_FileLocation(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileLocationLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except FileLocationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




