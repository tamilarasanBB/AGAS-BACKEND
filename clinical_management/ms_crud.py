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



from registration.models import *


def create_nursingnotessub(uhid, date_time, nursing_notes, name_sign):
    """
    Creates a NursingNotesSub instance with the provided data.
        Args:
        uhid, date_time, nursing_notes, name_sign: Keyword arguments for NursingNotesSub fields.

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
			'date_time': date_time,
			'nursing_notes': nursing_notes,
			'name_sign': name_sign,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = NursingNotesSubTempSerializer(data=data_create)
        serializer_live=NursingNotesSubLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='NursingNotesSub'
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

def update_nursingnotessub_temp(code,type,uhid=None, date_time=None, nursing_notes=None, name_sign=None):
    """
    Updates a NursingNotesSub instance with the provided data.
    
    Args:
        nursingnotessub_id (int): ID of the NursingNotesSub to update.
        uhid=None, date_time=None, nursing_notes=None, name_sign=None: Keyword arguments for NursingNotesSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'NursingNotesSub',code):

            existing_instance = NursingNotesSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'date_time': date_time,
			'nursing_notes': nursing_notes,
			'name_sign': name_sign,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = NursingNotesSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='NursingNotesSub'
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
			'date_time': date_time,
			'nursing_notes': nursing_notes,
			'name_sign': name_sign,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = NursingNotesSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='NursingNotesSub'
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
     
    except  NursingNotesSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_nursingnotessub(nursingnotessub_id=None):
    """
    Retrieves and serializes a NursingNotesSub instance by its ID or all instances if ID is None.
    
    Args:
        NursingNotesSub_id (int, optional): ID of the NursingNotesSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if nursingnotessub_id is not None:
            record = NursingNotesSubTemp.objects.get(pk=nursingnotessub_id,branch_id=branch_id)
            serializer = NursingNotesSubTempSerializer(record).data
        else:
            obj = NursingNotesSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='NursingNotesSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'NursingNotesSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'NursingNotesSub')
            live_data = NursingNotesSubLiveSerializer(obj, many=True).data
            temp_data = NursingNotesSubTempSerializer(obj_pa, many=True).data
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


def view_nursingnotessub_single(code):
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

        record = NursingNotesSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = NursingNotesSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_nursingnotessub(nursingnotessub_id,model_name):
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

        record = NursingNotesSubTemp.objects.get(pk=nursingnotessub_id,branch_id=branch_id)
        serializer = NursingNotesSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'nursingnotessub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_nursingnotessub(nursingnotessub_id,model_name):
    """
    Deletes a NursingNotesSub instance with the given ID.
    
    Args:
        nursingnotessub_id (int): ID of the NursingNotesSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'NursingNotesSub', nursingnotessub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, nursingnotessub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=nursingnotessub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = NursingNotesSubLive.objects.get(pk=nursingnotessub_id,branch_id=branch_id)
            serializer = NursingNotesSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'NursingNotesSub', nursingnotessub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'NursingNotesSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except NursingNotesSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_nursingnotessub_tempdata(nursingnotessub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NursingNotesSubTemp.objects.get(code=nursingnotessub_id,branch_id=branch_id)
        serializer = NursingNotesSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_nursingnotessub_live(nursingnotessub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NursingNotesSubLive.objects.get(code=nursingnotessub_id,branch_id=branch_id)
        serializer = NursingNotesSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_NursingNotesSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=NursingNotesSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except NursingNotesSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_NursingNotesSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=NursingNotesSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except NursingNotesSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_advice(uhid, visit_id, bill_id, advice, follow_up_date, advice_status):
    """
    Creates a Advice instance with the provided data.
        Args:
        uhid, visit_id, bill_id, advice, follow_up_date, advice_status: Keyword arguments for Advice fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'advice': advice,
			'follow_up_date': follow_up_date,
			'advice_status': advice_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AdviceTempSerializer(data=data_create)
        serializer_live=AdviceLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='Advice'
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

def update_advice_temp(code,type,uhid=None, visit_id=None, bill_id=None, advice=None, follow_up_date=None, advice_status=None):
    """
    Updates a Advice instance with the provided data.
    
    Args:
        advice_id (int): ID of the Advice to update.
        uhid=None, visit_id=None, bill_id=None, advice=None, follow_up_date=None, advice_status=None: Keyword arguments for Advice fields to update.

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

        if  is_have_permission(request,APP_NAME, 'Advice',code):

            existing_instance = AdviceTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'advice': advice,
			'follow_up_date': follow_up_date,
			'advice_status': advice_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdviceTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='Advice'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'advice': advice,
			'follow_up_date': follow_up_date,
			'advice_status': advice_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdviceTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='Advice'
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
     
    except  AdviceTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_advice(advice_id=None):
    """
    Retrieves and serializes a Advice instance by its ID or all instances if ID is None.
    
    Args:
        Advice_id (int, optional): ID of the Advice to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if advice_id is not None:
            record = AdviceTemp.objects.get(pk=advice_id,branch_id=branch_id)
            serializer = AdviceTempSerializer(record).data
        else:
            obj = AdviceLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='Advice')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'Advice').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'Advice')
            live_data = AdviceLiveSerializer(obj, many=True).data
            temp_data = AdviceTempSerializer(obj_pa, many=True).data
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


def view_advice_single(code):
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

        record = AdviceLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AdviceLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_advice(advice_id,model_name):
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

        record = AdviceTemp.objects.get(pk=advice_id,branch_id=branch_id)
        serializer = AdviceTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'advice':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_advice(advice_id,model_name):
    """
    Deletes a Advice instance with the given ID.
    
    Args:
        advice_id (int): ID of the Advice to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'Advice', advice_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, advice_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=advice_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AdviceLive.objects.get(pk=advice_id,branch_id=branch_id)
            serializer = AdviceLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'Advice', advice_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'Advice':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AdviceLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_advice_tempdata(advice_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdviceTemp.objects.get(code=advice_id,branch_id=branch_id)
        serializer = AdviceTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_advice_live(advice_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdviceLive.objects.get(code=advice_id,branch_id=branch_id)
        serializer = AdviceLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_Advice(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdviceTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AdviceTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_Advice(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdviceLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AdviceTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_casesummery(uhid, visit_id, hospital_number, dead_on_arrival, date_of_death, consultant, department, medical_history, physical_findings, investigation, management, treatment_after_discharge, recommendation, follow_up, day, date, time, name_sign, doctor_notes):
    """
    Creates a CaseSummery instance with the provided data.
        Args:
        uhid, visit_id, hospital_number, dead_on_arrival, date_of_death, consultant, department, medical_history, physical_findings, investigation, management, treatment_after_discharge, recommendation, follow_up, day, date, time, name_sign, doctor_notes: Keyword arguments for CaseSummery fields.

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
			'visit_id': visit_id,
			'hospital_number': hospital_number,
			'dead_on_arrival': dead_on_arrival,
			'date_of_death': date_of_death,
			'consultant': consultant,
			'department': department,
			'medical_history': medical_history,
			'physical_findings': physical_findings,
			'investigation': investigation,
			'management': management,
			'treatment_after_discharge': treatment_after_discharge,
			'recommendation': recommendation,
			'follow_up': follow_up,
			'day': day,
			'date': date,
			'time': time,
			'name_sign': name_sign,
			'doctor_notes': doctor_notes,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = CaseSummeryTempSerializer(data=data_create)
        serializer_live=CaseSummeryLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='CaseSummery'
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

def update_casesummery_temp(code,type,uhid=None, visit_id=None, hospital_number=None, dead_on_arrival=None, date_of_death=None, consultant=None, department=None, medical_history=None, physical_findings=None, investigation=None, management=None, treatment_after_discharge=None, recommendation=None, follow_up=None, day=None, date=None, time=None, name_sign=None, doctor_notes=None):
    """
    Updates a CaseSummery instance with the provided data.
    
    Args:
        casesummery_id (int): ID of the CaseSummery to update.
        uhid=None, visit_id=None, hospital_number=None, dead_on_arrival=None, date_of_death=None, consultant=None, department=None, medical_history=None, physical_findings=None, investigation=None, management=None, treatment_after_discharge=None, recommendation=None, follow_up=None, day=None, date=None, time=None, name_sign=None, doctor_notes=None: Keyword arguments for CaseSummery fields to update.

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

        if  is_have_permission(request,APP_NAME, 'CaseSummery',code):

            existing_instance = CaseSummeryTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'hospital_number': hospital_number,
			'dead_on_arrival': dead_on_arrival,
			'date_of_death': date_of_death,
			'consultant': consultant,
			'department': department,
			'medical_history': medical_history,
			'physical_findings': physical_findings,
			'investigation': investigation,
			'management': management,
			'treatment_after_discharge': treatment_after_discharge,
			'recommendation': recommendation,
			'follow_up': follow_up,
			'day': day,
			'date': date,
			'time': time,
			'name_sign': name_sign,
			'doctor_notes': doctor_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = CaseSummeryTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='CaseSummery'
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
			'visit_id': visit_id,
			'hospital_number': hospital_number,
			'dead_on_arrival': dead_on_arrival,
			'date_of_death': date_of_death,
			'consultant': consultant,
			'department': department,
			'medical_history': medical_history,
			'physical_findings': physical_findings,
			'investigation': investigation,
			'management': management,
			'treatment_after_discharge': treatment_after_discharge,
			'recommendation': recommendation,
			'follow_up': follow_up,
			'day': day,
			'date': date,
			'time': time,
			'name_sign': name_sign,
			'doctor_notes': doctor_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = CaseSummeryTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='CaseSummery'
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
     
    except  CaseSummeryTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_casesummery(casesummery_id=None):
    """
    Retrieves and serializes a CaseSummery instance by its ID or all instances if ID is None.
    
    Args:
        CaseSummery_id (int, optional): ID of the CaseSummery to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if casesummery_id is not None:
            record = CaseSummeryTemp.objects.get(pk=casesummery_id,branch_id=branch_id)
            serializer = CaseSummeryTempSerializer(record).data
        else:
            obj = CaseSummeryLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='CaseSummery')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'CaseSummery').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'CaseSummery')
            live_data = CaseSummeryLiveSerializer(obj, many=True).data
            temp_data = CaseSummeryTempSerializer(obj_pa, many=True).data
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


def view_casesummery_single(code):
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

        record = CaseSummeryLive.objects.get(pk=code,branch_id=branch_id)
        serializer = CaseSummeryLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_casesummery(casesummery_id,model_name):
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

        record = CaseSummeryTemp.objects.get(pk=casesummery_id,branch_id=branch_id)
        serializer = CaseSummeryTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'casesummery':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_casesummery(casesummery_id,model_name):
    """
    Deletes a CaseSummery instance with the given ID.
    
    Args:
        casesummery_id (int): ID of the CaseSummery to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'CaseSummery', casesummery_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, casesummery_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=casesummery_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = CaseSummeryLive.objects.get(pk=casesummery_id,branch_id=branch_id)
            serializer = CaseSummeryLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'CaseSummery', casesummery_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'CaseSummery':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except CaseSummeryLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_casesummery_tempdata(casesummery_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = CaseSummeryTemp.objects.get(code=casesummery_id,branch_id=branch_id)
        serializer = CaseSummeryTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_casesummery_live(casesummery_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = CaseSummeryLive.objects.get(code=casesummery_id,branch_id=branch_id)
        serializer = CaseSummeryLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_CaseSummery(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=CaseSummeryTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except CaseSummeryTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_CaseSummery(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=CaseSummeryLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except CaseSummeryTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_chemotherapytreatmentsheet(uhid, visit_id, stage, weight, height, bsa, histology, drugs, dose_m2, notes):
    """
    Creates a ChemotherapyTreatmentSheet instance with the provided data.
        Args:
        uhid, visit_id, stage, weight, height, bsa, histology, drugs, dose_m2, notes: Keyword arguments for ChemotherapyTreatmentSheet fields.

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
			'visit_id': visit_id,
			'stage': stage,
			'weight': weight,
			'height': height,
			'bsa': bsa,
			'histology': histology,
			'drugs': drugs,
			'dose_m2': dose_m2,
			'notes': notes,}
        print('dataiiiiiiiiiiii',data)
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ChemotherapyTreatmentSheetTempSerializer(data=data_create)
        serializer_live=ChemotherapyTreatmentSheetLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ChemotherapyTreatmentSheet'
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

def update_chemotherapytreatmentsheet_temp(code,type,uhid=None, visit_id=None, stage=None, weight=None, height=None, bsa=None, histology=None, drugs=None, dose_m2=None, notes=None):
    """
    Updates a ChemotherapyTreatmentSheet instance with the provided data.
    
    Args:
        chemotherapytreatmentsheet_id (int): ID of the ChemotherapyTreatmentSheet to update.
        uhid=None, visit_id=None, stage=None, weight=None, height=None, bsa=None, histology=None, drugs=None, dose_m2=None, notes=None: Keyword arguments for ChemotherapyTreatmentSheet fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ChemotherapyTreatmentSheet',code):

            existing_instance = ChemotherapyTreatmentSheetTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'stage': stage,
			'weight': weight,
			'height': height,
			'bsa': bsa,
			'histology': histology,
			'drugs': drugs,
			'dose_m2': dose_m2,
			'notes': notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChemotherapyTreatmentSheetTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChemotherapyTreatmentSheet'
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
			'visit_id': visit_id,
			'stage': stage,
			'weight': weight,
			'height': height,
			'bsa': bsa,
			'histology': histology,
			'drugs': drugs,
			'dose_m2': dose_m2,
			'notes': notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChemotherapyTreatmentSheetTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChemotherapyTreatmentSheet'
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
     
    except  ChemotherapyTreatmentSheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_chemotherapytreatmentsheet(chemotherapytreatmentsheet_id=None):
    """
    Retrieves and serializes a ChemotherapyTreatmentSheet instance by its ID or all instances if ID is None.
    
    Args:
        ChemotherapyTreatmentSheet_id (int, optional): ID of the ChemotherapyTreatmentSheet to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if chemotherapytreatmentsheet_id is not None:
            record = ChemotherapyTreatmentSheetTemp.objects.get(pk=chemotherapytreatmentsheet_id,branch_id=branch_id)
            serializer = ChemotherapyTreatmentSheetTempSerializer(record).data
        else:
            obj = ChemotherapyTreatmentSheetLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ChemotherapyTreatmentSheet')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ChemotherapyTreatmentSheet').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ChemotherapyTreatmentSheet')
            live_data = ChemotherapyTreatmentSheetLiveSerializer(obj, many=True).data
            temp_data = ChemotherapyTreatmentSheetTempSerializer(obj_pa, many=True).data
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


def view_chemotherapytreatmentsheet_single(code):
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

        record = ChemotherapyTreatmentSheetLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_chemotherapytreatmentsheet(chemotherapytreatmentsheet_id,model_name):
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

        record = ChemotherapyTreatmentSheetTemp.objects.get(pk=chemotherapytreatmentsheet_id,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'chemotherapytreatmentsheet':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_chemotherapytreatmentsheet(chemotherapytreatmentsheet_id,model_name):
    """
    Deletes a ChemotherapyTreatmentSheet instance with the given ID.
    
    Args:
        chemotherapytreatmentsheet_id (int): ID of the ChemotherapyTreatmentSheet to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ChemotherapyTreatmentSheet', chemotherapytreatmentsheet_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, chemotherapytreatmentsheet_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=chemotherapytreatmentsheet_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ChemotherapyTreatmentSheetLive.objects.get(pk=chemotherapytreatmentsheet_id,branch_id=branch_id)
            serializer = ChemotherapyTreatmentSheetLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ChemotherapyTreatmentSheet', chemotherapytreatmentsheet_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ChemotherapyTreatmentSheet':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ChemotherapyTreatmentSheetLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_chemotherapytreatmentsheet_tempdata(chemotherapytreatmentsheet_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChemotherapyTreatmentSheetTemp.objects.get(code=chemotherapytreatmentsheet_id,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_chemotherapytreatmentsheet_live(chemotherapytreatmentsheet_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChemotherapyTreatmentSheetLive.objects.get(code=chemotherapytreatmentsheet_id,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ChemotherapyTreatmentSheet(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChemotherapyTreatmentSheetTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ChemotherapyTreatmentSheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ChemotherapyTreatmentSheet(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChemotherapyTreatmentSheetLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ChemotherapyTreatmentSheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_chemotherapytreatmentsheetsub(uhid, visit_id, date, blood_pressure, patient_temperature, white_blood_cells, hemoglobin, platelet_count, urea_electrolytes_creatinine, remark1, remark2, remark3, remark4):
    """
    Creates a ChemotherapyTreatmentSheetSub instance with the provided data.
        Args:
        uhid, visit_id, date, blood_pressure, patient_temperature, white_blood_cells, hemoglobin, platelet_count, urea_electrolytes_creatinine, remark1, remark2, remark3, remark4: Keyword arguments for ChemotherapyTreatmentSheetSub fields.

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
			'visit_id': visit_id,
			'date': date,
			'blood_pressure': blood_pressure,
			'patient_temperature': patient_temperature,
			'white_blood_cells': white_blood_cells,
			'hemoglobin': hemoglobin,
			'platelet_count': platelet_count,
			'urea_electrolytes_creatinine': urea_electrolytes_creatinine,
			'remark1': remark1,
			'remark2': remark2,
			'remark3': remark3,
			'remark4': remark4,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ChemotherapyTreatmentSheetSubTempSerializer(data=data_create)
        serializer_live=ChemotherapyTreatmentSheetSubLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ChemotherapyTreatmentSheetSub'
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

def update_chemotherapytreatmentsheetsub_temp(code,type,uhid=None, visit_id=None, date=None, blood_pressure=None, patient_temperature=None, white_blood_cells=None, hemoglobin=None, platelet_count=None, urea_electrolytes_creatinine=None, remark1=None, remark2=None, remark3=None, remark4=None):
    """
    Updates a ChemotherapyTreatmentSheetSub instance with the provided data.
    
    Args:
        chemotherapytreatmentsheetsub_id (int): ID of the ChemotherapyTreatmentSheetSub to update.
        uhid=None, visit_id=None, date=None, blood_pressure=None, patient_temperature=None, white_blood_cells=None, hemoglobin=None, platelet_count=None, urea_electrolytes_creatinine=None, remark1=None, remark2=None, remark3=None, remark4=None: Keyword arguments for ChemotherapyTreatmentSheetSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ChemotherapyTreatmentSheetSub',code):

            existing_instance = ChemotherapyTreatmentSheetSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'date': date,
			'blood_pressure': blood_pressure,
			'patient_temperature': patient_temperature,
			'white_blood_cells': white_blood_cells,
			'hemoglobin': hemoglobin,
			'platelet_count': platelet_count,
			'urea_electrolytes_creatinine': urea_electrolytes_creatinine,
			'remark1': remark1,
			'remark2': remark2,
			'remark3': remark3,
			'remark4': remark4,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChemotherapyTreatmentSheetSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChemotherapyTreatmentSheetSub'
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
			'visit_id': visit_id,
			'date': date,
			'blood_pressure': blood_pressure,
			'patient_temperature': patient_temperature,
			'white_blood_cells': white_blood_cells,
			'hemoglobin': hemoglobin,
			'platelet_count': platelet_count,
			'urea_electrolytes_creatinine': urea_electrolytes_creatinine,
			'remark1': remark1,
			'remark2': remark2,
			'remark3': remark3,
			'remark4': remark4,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ChemotherapyTreatmentSheetSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ChemotherapyTreatmentSheetSub'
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
     
    except  ChemotherapyTreatmentSheetSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_chemotherapytreatmentsheetsub(chemotherapytreatmentsheetsub_id=None):
    """
    Retrieves and serializes a ChemotherapyTreatmentSheetSub instance by its ID or all instances if ID is None.
    
    Args:
        ChemotherapyTreatmentSheetSub_id (int, optional): ID of the ChemotherapyTreatmentSheetSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if chemotherapytreatmentsheetsub_id is not None:
            record = ChemotherapyTreatmentSheetSubTemp.objects.get(pk=chemotherapytreatmentsheetsub_id,branch_id=branch_id)
            serializer = ChemotherapyTreatmentSheetSubTempSerializer(record).data
        else:
            obj = ChemotherapyTreatmentSheetSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ChemotherapyTreatmentSheetSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ChemotherapyTreatmentSheetSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ChemotherapyTreatmentSheetSub')
            live_data = ChemotherapyTreatmentSheetSubLiveSerializer(obj, many=True).data
            temp_data = ChemotherapyTreatmentSheetSubTempSerializer(obj_pa, many=True).data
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


def view_chemotherapytreatmentsheetsub_single(code):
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

        record = ChemotherapyTreatmentSheetSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_chemotherapytreatmentsheetsub(chemotherapytreatmentsheetsub_id,model_name):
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

        record = ChemotherapyTreatmentSheetSubTemp.objects.get(pk=chemotherapytreatmentsheetsub_id,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'chemotherapytreatmentsheetsub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_chemotherapytreatmentsheetsub(chemotherapytreatmentsheetsub_id,model_name):
    """
    Deletes a ChemotherapyTreatmentSheetSub instance with the given ID.
    
    Args:
        chemotherapytreatmentsheetsub_id (int): ID of the ChemotherapyTreatmentSheetSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ChemotherapyTreatmentSheetSub', chemotherapytreatmentsheetsub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, chemotherapytreatmentsheetsub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=chemotherapytreatmentsheetsub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ChemotherapyTreatmentSheetSubLive.objects.get(pk=chemotherapytreatmentsheetsub_id,branch_id=branch_id)
            serializer = ChemotherapyTreatmentSheetSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ChemotherapyTreatmentSheetSub', chemotherapytreatmentsheetsub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ChemotherapyTreatmentSheetSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ChemotherapyTreatmentSheetSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_chemotherapytreatmentsheetsub_tempdata(chemotherapytreatmentsheetsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChemotherapyTreatmentSheetSubTemp.objects.get(code=chemotherapytreatmentsheetsub_id,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_chemotherapytreatmentsheetsub_live(chemotherapytreatmentsheetsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ChemotherapyTreatmentSheetSubLive.objects.get(code=chemotherapytreatmentsheetsub_id,branch_id=branch_id)
        serializer = ChemotherapyTreatmentSheetSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ChemotherapyTreatmentSheetSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChemotherapyTreatmentSheetSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ChemotherapyTreatmentSheetSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ChemotherapyTreatmentSheetSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ChemotherapyTreatmentSheetSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ChemotherapyTreatmentSheetSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_consentchemotherapy(uhid, visit_id, date, time, patient_email, diagnosis, chemotherapy_protocol, informed_by_doctor, have, language, patient_signature, patient_relative_signature, witness):
    """
    Creates a ConsentChemotherapy instance with the provided data.
        Args:
        uhid, visit_id, date, time, patient_email, diagnosis, chemotherapy_protocol, informed_by_doctor, have, language, patient_signature, patient_relative_signature, witness: Keyword arguments for ConsentChemotherapy fields.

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
			'visit_id': visit_id,
			'date': date,
			'time': time,
			'patient_email': patient_email,
			'diagnosis': diagnosis,
			'chemotherapy_protocol': chemotherapy_protocol,
			'informed_by_doctor': informed_by_doctor,
			'have': have,
			'language': language,
			'patient_signature': patient_signature,
			'patient_relative_signature': patient_relative_signature,
			'witness': witness,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ConsentChemotherapyTempSerializer(data=data_create)
        serializer_live=ConsentChemotherapyLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ConsentChemotherapy'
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

def update_consentchemotherapy_temp(code,type,uhid=None, visit_id=None, date=None, time=None, patient_email=None, diagnosis=None, chemotherapy_protocol=None, informed_by_doctor=None, have=None, language=None, patient_signature=None, patient_relative_signature=None, witness=None):
    """
    Updates a ConsentChemotherapy instance with the provided data.
    
    Args:
        consentchemotherapy_id (int): ID of the ConsentChemotherapy to update.
        uhid=None, visit_id=None, date=None, time=None, patient_email=None, diagnosis=None, chemotherapy_protocol=None, informed_by_doctor=None, have=None, language=None, patient_signature=None, patient_relative_signature=None, witness=None: Keyword arguments for ConsentChemotherapy fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ConsentChemotherapy',code):

            existing_instance = ConsentChemotherapyTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'date': date,
			'time': time,
			'patient_email': patient_email,
			'diagnosis': diagnosis,
			'chemotherapy_protocol': chemotherapy_protocol,
			'informed_by_doctor': informed_by_doctor,
			'have': have,
			'language': language,
			'patient_signature': patient_signature,
			'patient_relative_signature': patient_relative_signature,
			'witness': witness,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsentChemotherapyTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsentChemotherapy'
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
			'visit_id': visit_id,
			'date': date,
			'time': time,
			'patient_email': patient_email,
			'diagnosis': diagnosis,
			'chemotherapy_protocol': chemotherapy_protocol,
			'informed_by_doctor': informed_by_doctor,
			'have': have,
			'language': language,
			'patient_signature': patient_signature,
			'patient_relative_signature': patient_relative_signature,
			'witness': witness,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsentChemotherapyTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsentChemotherapy'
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
     
    except  ConsentChemotherapyTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_consentchemotherapy(consentchemotherapy_id=None):
    """
    Retrieves and serializes a ConsentChemotherapy instance by its ID or all instances if ID is None.
    
    Args:
        ConsentChemotherapy_id (int, optional): ID of the ConsentChemotherapy to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if consentchemotherapy_id is not None:
            record = ConsentChemotherapyTemp.objects.get(pk=consentchemotherapy_id,branch_id=branch_id)
            serializer = ConsentChemotherapyTempSerializer(record).data
        else:
            obj = ConsentChemotherapyLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ConsentChemotherapy')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ConsentChemotherapy').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ConsentChemotherapy')
            live_data = ConsentChemotherapyLiveSerializer(obj, many=True).data
            temp_data = ConsentChemotherapyTempSerializer(obj_pa, many=True).data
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


def view_consentchemotherapy_single(code=None,uhid_code=None, visit_id_code=None):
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
        if uhid_code and visit_id_code:
            print('uhid_codeddddddddd',uhid_code)
            print('visit_id_codessssssssssssss',visit_id_code)
            record = ConsentChemotherapyLive.objects.filter(uhid=uhid_code,visit_id=visit_id_code,is_deactivate=False,branch_id=branch_id)
            print('recordiiiiiiiiiiiiii',record)
            serializer = ConsentChemotherapyLiveSerializer(record,many=True).data

        else:
            record = ConsentChemotherapyLive.objects.get(pk=code,branch_id=branch_id)
            serializer = ConsentChemotherapyLiveSerializer(record).data

        
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_consentchemotherapy(consentchemotherapy_id,model_name):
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

        record = ConsentChemotherapyTemp.objects.get(pk=consentchemotherapy_id,branch_id=branch_id)
        serializer = ConsentChemotherapyTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'consentchemotherapy':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_consentchemotherapy(consentchemotherapy_id,model_name):
    """
    Deletes a ConsentChemotherapy instance with the given ID.
    
    Args:
        consentchemotherapy_id (int): ID of the ConsentChemotherapy to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ConsentChemotherapy', consentchemotherapy_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, consentchemotherapy_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=consentchemotherapy_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ConsentChemotherapyLive.objects.get(pk=consentchemotherapy_id,branch_id=branch_id)
            serializer = ConsentChemotherapyLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ConsentChemotherapy', consentchemotherapy_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ConsentChemotherapy':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ConsentChemotherapyLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_consentchemotherapy_tempdata(consentchemotherapy_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsentChemotherapyTemp.objects.get(code=consentchemotherapy_id,branch_id=branch_id)
        serializer = ConsentChemotherapyTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_consentchemotherapy_live(consentchemotherapy_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsentChemotherapyLive.objects.get(code=consentchemotherapy_id,branch_id=branch_id)
        serializer = ConsentChemotherapyLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ConsentChemotherapy(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsentChemotherapyTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ConsentChemotherapyTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ConsentChemotherapy(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsentChemotherapyLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ConsentChemotherapyTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_consentkidneydialysis(uhid, visit_id, admission_number, name1, blood_sample, po_box_number, name2, signature, id_number, witnessed_admitted_nurse, date, time):
    """
    Creates a ConsentKidneyDialysis instance with the provided data.
        Args:
        uhid, visit_id, admission_number, name1, blood_sample, po_box_number, name2, signature, id_number, witnessed_admitted_nurse, date, time: Keyword arguments for ConsentKidneyDialysis fields.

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
			'visit_id': visit_id,
			'admission_number': admission_number,
			'name1': name1,
			'blood_sample': blood_sample,
			'po_box_number': po_box_number,
			'name2': name2,
			'signature': signature,
			'id_number': id_number,
			'witnessed_admitted_nurse': witnessed_admitted_nurse,
			'date': date,
			'time': time,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ConsentKidneyDialysisTempSerializer(data=data_create)
        serializer_live=ConsentKidneyDialysisLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ConsentKidneyDialysis'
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

def update_consentkidneydialysis_temp(code,type,uhid=None, visit_id=None, admission_number=None, name1=None, blood_sample=None, po_box_number=None, name2=None, signature=None, id_number=None, witnessed_admitted_nurse=None, date=None, time=None):
    """
    Updates a ConsentKidneyDialysis instance with the provided data.
    
    Args:
        consentkidneydialysis_id (int): ID of the ConsentKidneyDialysis to update.
        uhid=None, visit_id=None, admission_number=None, name1=None, blood_sample=None, po_box_number=None, name2=None, signature=None, id_number=None, witnessed_admitted_nurse=None, date=None, time=None: Keyword arguments for ConsentKidneyDialysis fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ConsentKidneyDialysis',code):

            existing_instance = ConsentKidneyDialysisTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'admission_number': admission_number,
			'name1': name1,
			'blood_sample': blood_sample,
			'po_box_number': po_box_number,
			'name2': name2,
			'signature': signature,
			'id_number': id_number,
			'witnessed_admitted_nurse': witnessed_admitted_nurse,
			'date': date,
			'time': time,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsentKidneyDialysisTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsentKidneyDialysis'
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
			'visit_id': visit_id,
			'admission_number': admission_number,
			'name1': name1,
			'blood_sample': blood_sample,
			'po_box_number': po_box_number,
			'name2': name2,
			'signature': signature,
			'id_number': id_number,
			'witnessed_admitted_nurse': witnessed_admitted_nurse,
			'date': date,
			'time': time,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsentKidneyDialysisTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsentKidneyDialysis'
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
     
    except  ConsentKidneyDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_consentkidneydialysis(consentkidneydialysis_id=None):
    """
    Retrieves and serializes a ConsentKidneyDialysis instance by its ID or all instances if ID is None.
    
    Args:
        ConsentKidneyDialysis_id (int, optional): ID of the ConsentKidneyDialysis to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if consentkidneydialysis_id is not None:
            record = ConsentKidneyDialysisTemp.objects.get(pk=consentkidneydialysis_id,branch_id=branch_id)
            serializer = ConsentKidneyDialysisTempSerializer(record).data
        else:
            obj = ConsentKidneyDialysisLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ConsentKidneyDialysis')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ConsentKidneyDialysis').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ConsentKidneyDialysis')
            live_data = ConsentKidneyDialysisLiveSerializer(obj, many=True).data
            temp_data = ConsentKidneyDialysisTempSerializer(obj_pa, many=True).data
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


def view_consentkidneydialysis_single(code):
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

        record = ConsentKidneyDialysisLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ConsentKidneyDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_consentkidneydialysis(consentkidneydialysis_id,model_name):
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

        record = ConsentKidneyDialysisTemp.objects.get(pk=consentkidneydialysis_id,branch_id=branch_id)
        serializer = ConsentKidneyDialysisTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'consentkidneydialysis':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_consentkidneydialysis(consentkidneydialysis_id,model_name):
    """
    Deletes a ConsentKidneyDialysis instance with the given ID.
    
    Args:
        consentkidneydialysis_id (int): ID of the ConsentKidneyDialysis to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ConsentKidneyDialysis', consentkidneydialysis_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, consentkidneydialysis_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=consentkidneydialysis_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ConsentKidneyDialysisLive.objects.get(pk=consentkidneydialysis_id,branch_id=branch_id)
            serializer = ConsentKidneyDialysisLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ConsentKidneyDialysis', consentkidneydialysis_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ConsentKidneyDialysis':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ConsentKidneyDialysisLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_consentkidneydialysis_tempdata(consentkidneydialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsentKidneyDialysisTemp.objects.get(code=consentkidneydialysis_id,branch_id=branch_id)
        serializer = ConsentKidneyDialysisTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_consentkidneydialysis_live(consentkidneydialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsentKidneyDialysisLive.objects.get(code=consentkidneydialysis_id,branch_id=branch_id)
        serializer = ConsentKidneyDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ConsentKidneyDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsentKidneyDialysisTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ConsentKidneyDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ConsentKidneyDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsentKidneyDialysisLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ConsentKidneyDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_dentaltreatmentdetailsmain(dental_treatment_id, patient_uhid, patient_visit_id, treatment_notes, treatment_date, treatment_status, dentist):
    """
    Creates a DentalTreatmentDetailsMain instance with the provided data.
        Args:
        dental_treatment_id, patient_uhid, patient_visit_id, treatment_notes, treatment_date, treatment_status, dentist: Keyword arguments for DentalTreatmentDetailsMain fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'dental_treatment_id': dental_treatment_id,
			'patient_uhid': patient_uhid,
			'patient_visit_id': patient_visit_id,
			'treatment_notes': treatment_notes,
			'treatment_date': treatment_date,
			'treatment_status': treatment_status,
			'dentist': dentist,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DentalTreatmentDetailsMainTempSerializer(data=data_create)
        serializer_live=DentalTreatmentDetailsMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DentalTreatmentDetailsMain'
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

def update_dentaltreatmentdetailsmain_temp(code,type,dental_treatment_id=None, patient_uhid=None, patient_visit_id=None, treatment_notes=None, treatment_date=None, treatment_status=None, dentist=None):
    """
    Updates a DentalTreatmentDetailsMain instance with the provided data.
    
    Args:
        dentaltreatmentdetailsmain_id (int): ID of the DentalTreatmentDetailsMain to update.
        dental_treatment_id=None, patient_uhid=None, patient_visit_id=None, treatment_notes=None, treatment_date=None, treatment_status=None, dentist=None: Keyword arguments for DentalTreatmentDetailsMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DentalTreatmentDetailsMain',code):

            existing_instance = DentalTreatmentDetailsMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'dental_treatment_id': dental_treatment_id,
			'patient_uhid': patient_uhid,
			'patient_visit_id': patient_visit_id,
			'treatment_notes': treatment_notes,
			'treatment_date': treatment_date,
			'treatment_status': treatment_status,
			'dentist': dentist,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DentalTreatmentDetailsMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DentalTreatmentDetailsMain'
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
                data={'dental_treatment_id': dental_treatment_id,
			'patient_uhid': patient_uhid,
			'patient_visit_id': patient_visit_id,
			'treatment_notes': treatment_notes,
			'treatment_date': treatment_date,
			'treatment_status': treatment_status,
			'dentist': dentist,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DentalTreatmentDetailsMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DentalTreatmentDetailsMain'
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
     
    except  DentalTreatmentDetailsMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_dentaltreatmentdetailsmain(dentaltreatmentdetailsmain_id=None):
    """
    Retrieves and serializes a DentalTreatmentDetailsMain instance by its ID or all instances if ID is None.
    
    Args:
        DentalTreatmentDetailsMain_id (int, optional): ID of the DentalTreatmentDetailsMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if dentaltreatmentdetailsmain_id is not None:
            record = DentalTreatmentDetailsMainTemp.objects.get(pk=dentaltreatmentdetailsmain_id,branch_id=branch_id)
            serializer = DentalTreatmentDetailsMainTempSerializer(record).data
        else:
            obj = DentalTreatmentDetailsMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DentalTreatmentDetailsMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DentalTreatmentDetailsMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DentalTreatmentDetailsMain')
            live_data = DentalTreatmentDetailsMainLiveSerializer(obj, many=True).data
            temp_data = DentalTreatmentDetailsMainTempSerializer(obj_pa, many=True).data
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


def view_dentaltreatmentdetailsmain_single(code):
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

        record = DentalTreatmentDetailsMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DentalTreatmentDetailsMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_dentaltreatmentdetailsmain(dentaltreatmentdetailsmain_id,model_name):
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

        record = DentalTreatmentDetailsMainTemp.objects.get(pk=dentaltreatmentdetailsmain_id,branch_id=branch_id)
        serializer = DentalTreatmentDetailsMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'dentaltreatmentdetailsmain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_dentaltreatmentdetailsmain(dentaltreatmentdetailsmain_id,model_name):
    """
    Deletes a DentalTreatmentDetailsMain instance with the given ID.
    
    Args:
        dentaltreatmentdetailsmain_id (int): ID of the DentalTreatmentDetailsMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DentalTreatmentDetailsMain', dentaltreatmentdetailsmain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, dentaltreatmentdetailsmain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=dentaltreatmentdetailsmain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DentalTreatmentDetailsMainLive.objects.get(pk=dentaltreatmentdetailsmain_id,branch_id=branch_id)
            serializer = DentalTreatmentDetailsMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DentalTreatmentDetailsMain', dentaltreatmentdetailsmain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DentalTreatmentDetailsMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DentalTreatmentDetailsMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_dentaltreatmentdetailsmain_tempdata(dentaltreatmentdetailsmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DentalTreatmentDetailsMainTemp.objects.get(code=dentaltreatmentdetailsmain_id,branch_id=branch_id)
        serializer = DentalTreatmentDetailsMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_dentaltreatmentdetailsmain_live(dentaltreatmentdetailsmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DentalTreatmentDetailsMainLive.objects.get(code=dentaltreatmentdetailsmain_id,branch_id=branch_id)
        serializer = DentalTreatmentDetailsMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DentalTreatmentDetailsMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DentalTreatmentDetailsMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DentalTreatmentDetailsMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DentalTreatmentDetailsMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DentalTreatmentDetailsMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DentalTreatmentDetailsMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_diagnosis(uhid, visit_id, bill_id, attendance, diagnosis_type, category, diagnosis, d_grg_code, state_of_diagnosis, adverse_effect, visit_date):
    """
    Creates a Diagnosis instance with the provided data.
        Args:
        uhid, visit_id, bill_id, attendance, type, category, diagnosis, d_grg_code, state_of_diagnosis, adverse_effect, visit_date: Keyword arguments for Diagnosis fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'attendance': attendance,
			'diagnosis_type': diagnosis_type,
			'category': category,
			'diagnosis': diagnosis,
			'd_grg_code': d_grg_code,
			'state_of_diagnosis': state_of_diagnosis,
			'adverse_effect': adverse_effect,
			'visit_date': visit_date,}
        print('==data=55555555555',data)
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DiagnosisTempSerializer(data=data_create)
        serializer_live=DiagnosisLiveSerializer(data=data)
        print('==serializer_live.is_valid()=',serializer_live.is_valid())
        print('==serializer_temp.is_valid()=',serializer_temp.is_valid())
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='Diagnosis'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                # 'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_diagnosis_temp(code,type,diagnosis_type=None,uhid=None, visit_id=None, bill_id=None, attendance=None, temp_record_type=None, category=None, diagnosis=None, d_grg_code=None, state_of_diagnosis=None, adverse_effect=None, visit_date=None):
    """
    Updates a Diagnosis instance with the provided data.
    
    Args:
        diagnosis_id (int): ID of the Diagnosis to update.
        uhid=None, visit_id=None, bill_id=None, attendance=None, type=None, category=None, diagnosis=None, d_grg_code=None, state_of_diagnosis=None, adverse_effect=None, visit_date=None: Keyword arguments for Diagnosis fields to update.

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

        if  is_have_permission(request,APP_NAME, 'Diagnosis',code):

            existing_instance = DiagnosisTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
            'diagnosis_type': diagnosis_type,
			'attendance': attendance,
			'temp_record_type': temp_record_type,   
			'category': category,
			'diagnosis': diagnosis,
			'd_grg_code': d_grg_code,
			'state_of_diagnosis': state_of_diagnosis,
			'adverse_effect': adverse_effect,
			'visit_date': visit_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DiagnosisTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='Diagnosis'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'attendance': attendance,
			'diagnosis_type': diagnosis_type,
			'category': category,
			'diagnosis': diagnosis,
			'd_grg_code': d_grg_code,
			'state_of_diagnosis': state_of_diagnosis,
			'adverse_effect': adverse_effect,
			'visit_date': visit_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DiagnosisTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='Diagnosis'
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
     
    except  DiagnosisTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_diagnosis(diagnosis_id=None):
    """
    Retrieves and serializes a Diagnosis instance by its ID or all instances if ID is None.
    
    Args:
        Diagnosis_id (int, optional): ID of the Diagnosis to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if diagnosis_id is not None:
            record = DiagnosisTemp.objects.get(pk=diagnosis_id,branch_id=branch_id)
            serializer = DiagnosisTempSerializer(record).data
        else:
            obj = DiagnosisLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='Diagnosis')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'Diagnosis').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'Diagnosis')
            live_data = DiagnosisLiveSerializer(obj, many=True).data
            temp_data = DiagnosisTempSerializer(obj_pa, many=True).data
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


def view_diagnosis_single(code):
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

        record = DiagnosisLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DiagnosisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_diagnosis(diagnosis_id,model_name):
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

        record = DiagnosisTemp.objects.get(pk=diagnosis_id,branch_id=branch_id)
        serializer = DiagnosisTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'diagnosis':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_diagnosis(diagnosis_id,model_name):
    """
    Deletes a Diagnosis instance with the given ID.
    
    Args:
        diagnosis_id (int): ID of the Diagnosis to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'Diagnosis', diagnosis_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, diagnosis_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=diagnosis_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DiagnosisLive.objects.get(pk=diagnosis_id,branch_id=branch_id)
            serializer = DiagnosisLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'Diagnosis', diagnosis_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'Diagnosis':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DiagnosisLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_diagnosis_tempdata(diagnosis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DiagnosisTemp.objects.get(code=diagnosis_id,branch_id=branch_id)
        serializer = DiagnosisTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_diagnosis_live(diagnosis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DiagnosisLive.objects.get(code=diagnosis_id,branch_id=branch_id)
        serializer = DiagnosisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_Diagnosis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DiagnosisTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DiagnosisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_Diagnosis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DiagnosisLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DiagnosisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_doctornotes(uhid, visit_id, date, diagnosis, duration_on_dialysis, current_medications, general_status, access_site, blood_pressure, qb_rate, ultrafiltration, investication, plan):
    """
    Creates a DoctorNotes instance with the provided data.
        Args:
        uhid, visit_id, date, diagnosis, duration_on_dialysis, current_medications, general_status, access_site, blood_pressure, qb_rate, ultrafiltration, investication, plan: Keyword arguments for DoctorNotes fields.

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
			'visit_id': visit_id,
			'date': date,
			'diagnosis': diagnosis,
			'duration_on_dialysis': duration_on_dialysis,
			'current_medications': current_medications,
			'general_status': general_status,
			'access_site': access_site,
			'blood_pressure': blood_pressure,
			'qb_rate': qb_rate,
			'ultrafiltration': ultrafiltration,
			'investication': investication,
			'plan': plan,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DoctorNotesTempSerializer(data=data_create)
        serializer_live=DoctorNotesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DoctorNotes'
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

def update_doctornotes_temp(code,type,uhid=None, visit_id=None, date=None, diagnosis=None, duration_on_dialysis=None, current_medications=None, general_status=None, access_site=None, blood_pressure=None, qb_rate=None, ultrafiltration=None, investication=None, plan=None):
    """
    Updates a DoctorNotes instance with the provided data.
    
    Args:
        doctornotes_id (int): ID of the DoctorNotes to update.
        uhid=None, visit_id=None, date=None, diagnosis=None, duration_on_dialysis=None, current_medications=None, general_status=None, access_site=None, blood_pressure=None, qb_rate=None, ultrafiltration=None, investication=None, plan=None: Keyword arguments for DoctorNotes fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DoctorNotes',code):

            existing_instance = DoctorNotesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'date': date,
			'diagnosis': diagnosis,
			'duration_on_dialysis': duration_on_dialysis,
			'current_medications': current_medications,
			'general_status': general_status,
			'access_site': access_site,
			'blood_pressure': blood_pressure,
			'qb_rate': qb_rate,
			'ultrafiltration': ultrafiltration,
			'investication': investication,
			'plan': plan,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorNotesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorNotes'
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
			'visit_id': visit_id,
			'date': date,
			'diagnosis': diagnosis,
			'duration_on_dialysis': duration_on_dialysis,
			'current_medications': current_medications,
			'general_status': general_status,
			'access_site': access_site,
			'blood_pressure': blood_pressure,
			'qb_rate': qb_rate,
			'ultrafiltration': ultrafiltration,
			'investication': investication,
			'plan': plan,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorNotesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorNotes'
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
     
    except  DoctorNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_doctornotes(doctornotes_id=None):
    """
    Retrieves and serializes a DoctorNotes instance by its ID or all instances if ID is None.
    
    Args:
        DoctorNotes_id (int, optional): ID of the DoctorNotes to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if doctornotes_id is not None:
            record = DoctorNotesTemp.objects.get(pk=doctornotes_id,branch_id=branch_id)
            serializer = DoctorNotesTempSerializer(record).data
        else:
            obj = DoctorNotesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DoctorNotes')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DoctorNotes').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DoctorNotes')
            live_data = DoctorNotesLiveSerializer(obj, many=True).data
            temp_data = DoctorNotesTempSerializer(obj_pa, many=True).data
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


def view_doctornotes_single(code):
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

        record = DoctorNotesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DoctorNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_doctornotes(doctornotes_id,model_name):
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

        record = DoctorNotesTemp.objects.get(pk=doctornotes_id,branch_id=branch_id)
        serializer = DoctorNotesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'doctornotes':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_doctornotes(doctornotes_id,model_name):
    """
    Deletes a DoctorNotes instance with the given ID.
    
    Args:
        doctornotes_id (int): ID of the DoctorNotes to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DoctorNotes', doctornotes_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, doctornotes_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=doctornotes_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DoctorNotesLive.objects.get(pk=doctornotes_id,branch_id=branch_id)
            serializer = DoctorNotesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DoctorNotes', doctornotes_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DoctorNotes':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DoctorNotesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_doctornotes_tempdata(doctornotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorNotesTemp.objects.get(code=doctornotes_id,branch_id=branch_id)
        serializer = DoctorNotesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_doctornotes_live(doctornotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorNotesLive.objects.get(code=doctornotes_id,branch_id=branch_id)
        serializer = DoctorNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DoctorNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorNotesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DoctorNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DoctorNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorNotesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DoctorNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_emrinfo(uhid, visit_id, bill_id, visit_date, record_type):
    """
    Creates a EmrInfo instance with the provided data.
        Args:
        uhid, visit_id, bill_id, visit_date, record_type: Keyword arguments for EmrInfo fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'visit_date': visit_date,
			'record_type': record_type,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmrInfoTempSerializer(data=data_create)
        serializer_live=EmrInfoLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmrInfo'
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

def update_emrinfo_temp(code,type,uhid=None, visit_id=None, bill_id=None, visit_date=None, record_type=None):
    """
    Updates a EmrInfo instance with the provided data.
    
    Args:
        emrinfo_id (int): ID of the EmrInfo to update.
        uhid=None, visit_id=None, bill_id=None, visit_date=None, record_type=None: Keyword arguments for EmrInfo fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmrInfo',code):

            existing_instance = EmrInfoTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'visit_date': visit_date,
			'record_type': record_type,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmrInfoTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmrInfo'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'visit_date': visit_date,
			'record_type': record_type,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmrInfoTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmrInfo'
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
     
    except  EmrInfoTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_emrinfo(emrinfo_id=None):
    """
    Retrieves and serializes a EmrInfo instance by its ID or all instances if ID is None.
    
    Args:
        EmrInfo_id (int, optional): ID of the EmrInfo to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if emrinfo_id is not None:
            record = EmrInfoTemp.objects.get(pk=emrinfo_id,branch_id=branch_id)
            serializer = EmrInfoTempSerializer(record).data
        else:
            obj = EmrInfoLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmrInfo')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmrInfo').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmrInfo')
            live_data = EmrInfoLiveSerializer(obj, many=True).data
            temp_data = EmrInfoTempSerializer(obj_pa, many=True).data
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


def view_emrinfo_single(code):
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

        record = EmrInfoLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmrInfoLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_emrinfo(emrinfo_id,model_name):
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

        record = EmrInfoTemp.objects.get(pk=emrinfo_id,branch_id=branch_id)
        serializer = EmrInfoTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'emrinfo':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_emrinfo(emrinfo_id,model_name):
    """
    Deletes a EmrInfo instance with the given ID.
    
    Args:
        emrinfo_id (int): ID of the EmrInfo to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmrInfo', emrinfo_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, emrinfo_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=emrinfo_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmrInfoLive.objects.get(pk=emrinfo_id,branch_id=branch_id)
            serializer = EmrInfoLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmrInfo', emrinfo_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmrInfo':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmrInfoLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_emrinfo_tempdata(emrinfo_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmrInfoTemp.objects.get(code=emrinfo_id,branch_id=branch_id)
        serializer = EmrInfoTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_emrinfo_live(emrinfo_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmrInfoLive.objects.get(code=emrinfo_id,branch_id=branch_id)
        serializer = EmrInfoLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmrInfo(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmrInfoTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmrInfoTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmrInfo(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmrInfoLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmrInfoTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_examination(uhid, visit_id, bill_id, general_examination, cardiovascular, respiration, gastrointestinal_system, genitourinary_system, musculoskeletal, integumentary, central_nervous_system, ent):
    """
    Creates a Examination instance with the provided data.
        Args:
        uhid, visit_id, bill_id, general_examination, cardiovascular, respiration, gastrointestinal_system, genitourinary_system, musculoskeletal, integumentary, central_nervous_system, ent: Keyword arguments for Examination fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'general_examination': general_examination,
			'cardiovascular': cardiovascular,
			'respiration': respiration,
			'gastrointestinal_system': gastrointestinal_system,
			'genitourinary_system': genitourinary_system,
			'musculoskeletal': musculoskeletal,
			'integumentary': integumentary,
			'central_nervous_system': central_nervous_system,
			'ent': ent,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ExaminationTempSerializer(data=data_create)
        serializer_live=ExaminationLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='Examination'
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

def update_examination_temp(code,type,uhid=None, visit_id=None, bill_id=None, general_examination=None, cardiovascular=None, respiration=None, gastrointestinal_system=None, genitourinary_system=None, musculoskeletal=None, integumentary=None, central_nervous_system=None, ent=None):
    """
    Updates a Examination instance with the provided data.
    
    Args:
        examination_id (int): ID of the Examination to update.
        uhid=None, visit_id=None, bill_id=None, general_examination=None, cardiovascular=None, respiration=None, gastrointestinal_system=None, genitourinary_system=None, musculoskeletal=None, integumentary=None, central_nervous_system=None, ent=None: Keyword arguments for Examination fields to update.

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

        if  is_have_permission(request,APP_NAME, 'Examination',code):

            existing_instance = ExaminationTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'general_examination': general_examination,
			'cardiovascular': cardiovascular,
			'respiration': respiration,
			'gastrointestinal_system': gastrointestinal_system,
			'genitourinary_system': genitourinary_system,
			'musculoskeletal': musculoskeletal,
			'integumentary': integumentary,
			'central_nervous_system': central_nervous_system,
			'ent': ent,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ExaminationTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='Examination'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'general_examination': general_examination,
			'cardiovascular': cardiovascular,
			'respiration': respiration,
			'gastrointestinal_system': gastrointestinal_system,
			'genitourinary_system': genitourinary_system,
			'musculoskeletal': musculoskeletal,
			'integumentary': integumentary,
			'central_nervous_system': central_nervous_system,
			'ent': ent,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ExaminationTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='Examination'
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
     
    except  ExaminationTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_examination(examination_id=None):
    """
    Retrieves and serializes a Examination instance by its ID or all instances if ID is None.
    
    Args:
        Examination_id (int, optional): ID of the Examination to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if examination_id is not None:
            record = ExaminationTemp.objects.get(pk=examination_id,branch_id=branch_id)
            serializer = ExaminationTempSerializer(record).data
        else:
            obj = ExaminationLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='Examination')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'Examination').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'Examination')
            live_data = ExaminationLiveSerializer(obj, many=True).data
            temp_data = ExaminationTempSerializer(obj_pa, many=True).data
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


def view_examination_single(code):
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

        record = ExaminationLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ExaminationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_examination(examination_id,model_name):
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

        record = ExaminationTemp.objects.get(pk=examination_id,branch_id=branch_id)
        serializer = ExaminationTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'examination':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_examination(examination_id,model_name):
    """
    Deletes a Examination instance with the given ID.
    
    Args:
        examination_id (int): ID of the Examination to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'Examination', examination_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, examination_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=examination_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ExaminationLive.objects.get(pk=examination_id,branch_id=branch_id)
            serializer = ExaminationLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'Examination', examination_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'Examination':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ExaminationLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_examination_tempdata(examination_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ExaminationTemp.objects.get(code=examination_id,branch_id=branch_id)
        serializer = ExaminationTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_examination_live(examination_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ExaminationLive.objects.get(code=examination_id,branch_id=branch_id)
        serializer = ExaminationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_Examination(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ExaminationTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ExaminationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_Examination(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ExaminationLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ExaminationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_history(uhid, visit_id, bill_id, past_medical_surgical, family_history, paediatric_history, gynaec_obstetric_history, socioeconomic_history):
    """
    Creates a History instance with the provided data.
        Args:
        uhid, visit_id, bill_id, past_medical_surgical, family_history, paediatric_history, gynaec_obstetric_history, socioeconomic_history: Keyword arguments for History fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'past_medical_surgical': past_medical_surgical,
			'family_history': family_history,
			'paediatric_history': paediatric_history,
			'gynaec_obstetric_history': gynaec_obstetric_history,
			'socioeconomic_history': socioeconomic_history,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = HistoryTempSerializer(data=data_create)
        serializer_live=HistoryLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='History'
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

def update_history_temp(code,type,uhid=None, visit_id=None, bill_id=None, past_medical_surgical=None, family_history=None, paediatric_history=None, gynaec_obstetric_history=None, socioeconomic_history=None):
    """
    Updates a History instance with the provided data.
    
    Args:
        history_id (int): ID of the History to update.
        uhid=None, visit_id=None, bill_id=None, past_medical_surgical=None, family_history=None, paediatric_history=None, gynaec_obstetric_history=None, socioeconomic_history=None: Keyword arguments for History fields to update.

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

        if  is_have_permission(request,APP_NAME, 'History',code):

            existing_instance = HistoryTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'past_medical_surgical': past_medical_surgical,
			'family_history': family_history,
			'paediatric_history': paediatric_history,
			'gynaec_obstetric_history': gynaec_obstetric_history,
			'socioeconomic_history': socioeconomic_history,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = HistoryTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='History'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'past_medical_surgical': past_medical_surgical,
			'family_history': family_history,
			'paediatric_history': paediatric_history,
			'gynaec_obstetric_history': gynaec_obstetric_history,
			'socioeconomic_history': socioeconomic_history,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = HistoryTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='History'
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
     
    except  HistoryTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_history(history_id=None):
    """
    Retrieves and serializes a History instance by its ID or all instances if ID is None.
    
    Args:
        History_id (int, optional): ID of the History to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if history_id is not None:
            record = HistoryTemp.objects.get(pk=history_id,branch_id=branch_id)
            serializer = HistoryTempSerializer(record).data
        else:
            obj = HistoryLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='History')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'History').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'History')
            live_data = HistoryLiveSerializer(obj, many=True).data
            temp_data = HistoryTempSerializer(obj_pa, many=True).data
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


def view_history_single(code):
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

        record = HistoryLive.objects.get(pk=code,branch_id=branch_id)
        serializer = HistoryLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_history(history_id,model_name):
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

        record = HistoryTemp.objects.get(pk=history_id,branch_id=branch_id)
        serializer = HistoryTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'history':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_history(history_id,model_name):
    """
    Deletes a History instance with the given ID.
    
    Args:
        history_id (int): ID of the History to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'History', history_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, history_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=history_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = HistoryLive.objects.get(pk=history_id,branch_id=branch_id)
            serializer = HistoryLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'History', history_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'History':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except HistoryLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_history_tempdata(history_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = HistoryTemp.objects.get(code=history_id,branch_id=branch_id)
        serializer = HistoryTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_history_live(history_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = HistoryLive.objects.get(code=history_id,branch_id=branch_id)
        serializer = HistoryLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_History(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=HistoryTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except HistoryTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_History(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=HistoryLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except HistoryTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_informedconsent(uhid, visit_id, date, time, mental_state, doctor_performing, description, explain_parent_patient, intend_benefits, serious_risk, extra_procedure, alternative_treatment, date2, time2, mental_state2, administering_sedation, mode_of_anesthesia, doctor_name, dr_explain_procedure, benefits_mode_anesthesia, alternative, patient_qst, patient_explain, doctor_signature, date3, time3, patient_accept_procedure, patient_signature, date4, time4, patient_understand_procedure, signature_self, date5, time5, signature_guardian, date6, time6):
    """
    Creates a InformedConsent instance with the provided data.
        Args:
        uhid, visit_id, date, time, mental_state, doctor_performing, description, explain_parent_patient, intend_benefits, serious_risk, extra_procedure, alternative_treatment, date2, time2, mental_state2, administering_sedation, mode_of_anesthesia, doctor_name, dr_explain_procedure, benefits_mode_anesthesia, alternative, patient_qst, patient_explain, doctor_signature, date3, time3, patient_accept_procedure, patient_signature, date4, time4, patient_understand_procedure, signature_self, date5, time5, signature_guardian, date6, time6: Keyword arguments for InformedConsent fields.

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
			'visit_id': visit_id,
			'date': date,
			'time': time,
			'mental_state': mental_state,
			'doctor_performing': doctor_performing,
			'description': description,
			'explain_parent_patient': explain_parent_patient,
			'intend_benefits': intend_benefits,
			'serious_risk': serious_risk,
			'extra_procedure': extra_procedure,
			'alternative_treatment': alternative_treatment,
			'date2': date2,
			'time2': time2,
			'mental_state2': mental_state2,
			'administering_sedation': administering_sedation,
			'mode_of_anesthesia': mode_of_anesthesia,
			'doctor_name': doctor_name,
			'dr_explain_procedure': dr_explain_procedure,
			'benefits_mode_anesthesia': benefits_mode_anesthesia,
			'alternative': alternative,
			'patient_qst': patient_qst,
			'patient_explain': patient_explain,
			'doctor_signature': doctor_signature,
			'date3': date3,
			'time3': time3,
			'patient_accept_procedure': patient_accept_procedure,
			'patient_signature': patient_signature,
			'date4': date4,
			'time4': time4,
			'patient_understand_procedure': patient_understand_procedure,
			'signature_self': signature_self,
			'date5': date5,
			'time5': time5,
			'signature_guardian': signature_guardian,
			'date6': date6,
			'time6': time6,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InformedConsentTempSerializer(data=data_create)
        serializer_live=InformedConsentLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InformedConsent'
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

def update_informedconsent_temp(code,type,uhid=None, visit_id=None, date=None, time=None, mental_state=None, doctor_performing=None, description=None, explain_parent_patient=None, intend_benefits=None, serious_risk=None, extra_procedure=None, alternative_treatment=None, date2=None, time2=None, mental_state2=None, administering_sedation=None, mode_of_anesthesia=None, doctor_name=None, dr_explain_procedure=None, benefits_mode_anesthesia=None, alternative=None, patient_qst=None, patient_explain=None, doctor_signature=None, date3=None, time3=None, patient_accept_procedure=None, patient_signature=None, date4=None, time4=None, patient_understand_procedure=None, signature_self=None, date5=None, time5=None, signature_guardian=None, date6=None, time6=None):
    """
    Updates a InformedConsent instance with the provided data.
    
    Args:
        informedconsent_id (int): ID of the InformedConsent to update.
        uhid=None, visit_id=None, date=None, time=None, mental_state=None, doctor_performing=None, description=None, explain_parent_patient=None, intend_benefits=None, serious_risk=None, extra_procedure=None, alternative_treatment=None, date2=None, time2=None, mental_state2=None, administering_sedation=None, mode_of_anesthesia=None, doctor_name=None, dr_explain_procedure=None, benefits_mode_anesthesia=None, alternative=None, patient_qst=None, patient_explain=None, doctor_signature=None, date3=None, time3=None, patient_accept_procedure=None, patient_signature=None, date4=None, time4=None, patient_understand_procedure=None, signature_self=None, date5=None, time5=None, signature_guardian=None, date6=None, time6=None: Keyword arguments for InformedConsent fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InformedConsent',code):

            existing_instance = InformedConsentTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'date': date,
			'time': time,
			'mental_state': mental_state,
			'doctor_performing': doctor_performing,
			'description': description,
			'explain_parent_patient': explain_parent_patient,
			'intend_benefits': intend_benefits,
			'serious_risk': serious_risk,
			'extra_procedure': extra_procedure,
			'alternative_treatment': alternative_treatment,
			'date2': date2,
			'time2': time2,
			'mental_state2': mental_state2,
			'administering_sedation': administering_sedation,
			'mode_of_anesthesia': mode_of_anesthesia,
			'doctor_name': doctor_name,
			'dr_explain_procedure': dr_explain_procedure,
			'benefits_mode_anesthesia': benefits_mode_anesthesia,
			'alternative': alternative,
			'patient_qst': patient_qst,
			'patient_explain': patient_explain,
			'doctor_signature': doctor_signature,
			'date3': date3,
			'time3': time3,
			'patient_accept_procedure': patient_accept_procedure,
			'patient_signature': patient_signature,
			'date4': date4,
			'time4': time4,
			'patient_understand_procedure': patient_understand_procedure,
			'signature_self': signature_self,
			'date5': date5,
			'time5': time5,
			'signature_guardian': signature_guardian,
			'date6': date6,
			'time6': time6,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InformedConsentTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InformedConsent'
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
			'visit_id': visit_id,
			'date': date,
			'time': time,
			'mental_state': mental_state,
			'doctor_performing': doctor_performing,
			'description': description,
			'explain_parent_patient': explain_parent_patient,
			'intend_benefits': intend_benefits,
			'serious_risk': serious_risk,
			'extra_procedure': extra_procedure,
			'alternative_treatment': alternative_treatment,
			'date2': date2,
			'time2': time2,
			'mental_state2': mental_state2,
			'administering_sedation': administering_sedation,
			'mode_of_anesthesia': mode_of_anesthesia,
			'doctor_name': doctor_name,
			'dr_explain_procedure': dr_explain_procedure,
			'benefits_mode_anesthesia': benefits_mode_anesthesia,
			'alternative': alternative,
			'patient_qst': patient_qst,
			'patient_explain': patient_explain,
			'doctor_signature': doctor_signature,
			'date3': date3,
			'time3': time3,
			'patient_accept_procedure': patient_accept_procedure,
			'patient_signature': patient_signature,
			'date4': date4,
			'time4': time4,
			'patient_understand_procedure': patient_understand_procedure,
			'signature_self': signature_self,
			'date5': date5,
			'time5': time5,
			'signature_guardian': signature_guardian,
			'date6': date6,
			'time6': time6,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InformedConsentTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InformedConsent'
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
     
    except  InformedConsentTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_informedconsent(informedconsent_id=None):
    """
    Retrieves and serializes a InformedConsent instance by its ID or all instances if ID is None.
    
    Args:
        InformedConsent_id (int, optional): ID of the InformedConsent to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if informedconsent_id is not None:
            record = InformedConsentTemp.objects.get(pk=informedconsent_id,branch_id=branch_id)
            serializer = InformedConsentTempSerializer(record).data
        else:
            obj = InformedConsentLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InformedConsent')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InformedConsent').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InformedConsent')
            live_data = InformedConsentLiveSerializer(obj, many=True).data
            temp_data = InformedConsentTempSerializer(obj_pa, many=True).data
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


def view_informedconsent_single(code):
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

        record = InformedConsentLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InformedConsentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_informedconsent(informedconsent_id,model_name):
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

        record = InformedConsentTemp.objects.get(pk=informedconsent_id,branch_id=branch_id)
        serializer = InformedConsentTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'informedconsent':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_informedconsent(informedconsent_id,model_name):
    """
    Deletes a InformedConsent instance with the given ID.
    
    Args:
        informedconsent_id (int): ID of the InformedConsent to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InformedConsent', informedconsent_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, informedconsent_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=informedconsent_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InformedConsentLive.objects.get(pk=informedconsent_id,branch_id=branch_id)
            serializer = InformedConsentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InformedConsent', informedconsent_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InformedConsent':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InformedConsentLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_informedconsent_tempdata(informedconsent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InformedConsentTemp.objects.get(code=informedconsent_id,branch_id=branch_id)
        serializer = InformedConsentTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_informedconsent_live(informedconsent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InformedConsentLive.objects.get(code=informedconsent_id,branch_id=branch_id)
        serializer = InformedConsentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InformedConsent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InformedConsentTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InformedConsentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InformedConsent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InformedConsentLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InformedConsentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_investigationprocedure(uhid, visit_id, bill_id, result_status, ot_required):
    """
    Creates a InvestigationProcedure instance with the provided data.
        Args:
        uhid, visit_id, bill_id, result_status, ot_required: Keyword arguments for InvestigationProcedure fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'result_status': result_status,
			'ot_required': ot_required,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InvestigationProcedureTempSerializer(data=data_create)
        serializer_live=InvestigationProcedureLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InvestigationProcedure'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                # 'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_investigationprocedure_temp(code,type,uhid=None, visit_id=None, bill_id=None, result_status=None, ot_required=None):
    """
    Updates a InvestigationProcedure instance with the provided data.
    
    Args:
        investigationprocedure_id (int): ID of the InvestigationProcedure to update.
        uhid=None, visit_id=None, bill_id=None, result_status=None, ot_required=None: Keyword arguments for InvestigationProcedure fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InvestigationProcedure',code):

            existing_instance = InvestigationProcedureTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'result_status': result_status,
			'ot_required': ot_required,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationProcedureTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationProcedure'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'result_status': result_status,
			'ot_required': ot_required,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationProcedureTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationProcedure'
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
     
    except  InvestigationProcedureTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_investigationprocedure(investigationprocedure_id=None):
    """
    Retrieves and serializes a InvestigationProcedure instance by its ID or all instances if ID is None.
    
    Args:
        InvestigationProcedure_id (int, optional): ID of the InvestigationProcedure to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if investigationprocedure_id is not None:
            record = InvestigationProcedureTemp.objects.get(pk=investigationprocedure_id,branch_id=branch_id)
            serializer = InvestigationProcedureTempSerializer(record).data
        else:
            obj = InvestigationProcedureLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InvestigationProcedure')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InvestigationProcedure').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InvestigationProcedure')
            live_data = InvestigationProcedureLiveSerializer(obj, many=True).data
            temp_data = InvestigationProcedureTempSerializer(obj_pa, many=True).data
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


def view_investigationprocedure_single(code):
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

        record = InvestigationProcedureLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InvestigationProcedureLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_investigationprocedure(investigationprocedure_id,model_name):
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

        record = InvestigationProcedureTemp.objects.get(pk=investigationprocedure_id,branch_id=branch_id)
        serializer = InvestigationProcedureTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'investigationprocedure':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_investigationprocedure(investigationprocedure_id,model_name):
    """
    Deletes a InvestigationProcedure instance with the given ID.
    
    Args:
        investigationprocedure_id (int): ID of the InvestigationProcedure to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InvestigationProcedure', investigationprocedure_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, investigationprocedure_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=investigationprocedure_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InvestigationProcedureLive.objects.get(pk=investigationprocedure_id,branch_id=branch_id)
            serializer = InvestigationProcedureLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InvestigationProcedure', investigationprocedure_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InvestigationProcedure':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InvestigationProcedureLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_investigationprocedure_tempdata(investigationprocedure_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationProcedureTemp.objects.get(code=investigationprocedure_id,branch_id=branch_id)
        serializer = InvestigationProcedureTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_investigationprocedure_live(investigationprocedure_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationProcedureLive.objects.get(code=investigationprocedure_id,branch_id=branch_id)
        serializer = InvestigationProcedureLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InvestigationProcedure(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationProcedureTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InvestigationProcedureTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InvestigationProcedure(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationProcedureLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InvestigationProcedureTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_investigationproceduretemp(uhid, visit_id, bill_id, investigation_and_procedure):
    """
    Creates a InvestigationProcedureTemp instance with the provided data.
        Args:
        uhid, visit_id, bill_id, investigation_and_procedure: Keyword arguments for InvestigationProcedureTemp fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'investigation_and_procedure': investigation_and_procedure,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InvestigationProcedureTempTempSerializer(data=data_create)
        serializer_live=InvestigationProcedureTempLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InvestigationProcedureTemp'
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

def update_investigationproceduretemp_temp(code,type,uhid=None, visit_id=None, bill_id=None, investigation_and_procedure=None):
    """
    Updates a InvestigationProcedureTemp instance with the provided data.
    
    Args:
        investigationproceduretemp_id (int): ID of the InvestigationProcedureTemp to update.
        uhid=None, visit_id=None, bill_id=None, investigation_and_procedure=None: Keyword arguments for InvestigationProcedureTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InvestigationProcedureTemp',code):

            existing_instance = InvestigationProcedureTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'investigation_and_procedure': investigation_and_procedure,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationProcedureTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationProcedureTemp'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'investigation_and_procedure': investigation_and_procedure,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationProcedureTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationProcedureTemp'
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
     
    except  InvestigationProcedureTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_investigationproceduretemp(investigationproceduretemp_id=None):
    """
    Retrieves and serializes a InvestigationProcedureTemp instance by its ID or all instances if ID is None.
    
    Args:
        InvestigationProcedureTemp_id (int, optional): ID of the InvestigationProcedureTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if investigationproceduretemp_id is not None:
            record = InvestigationProcedureTempTemp.objects.get(pk=investigationproceduretemp_id,branch_id=branch_id)
            serializer = InvestigationProcedureTempTempSerializer(record).data
        else:
            obj = InvestigationProcedureTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InvestigationProcedureTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InvestigationProcedureTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InvestigationProcedureTemp')
            live_data = InvestigationProcedureTempLiveSerializer(obj, many=True).data
            temp_data = InvestigationProcedureTempTempSerializer(obj_pa, many=True).data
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


def view_investigationproceduretemp_single(code):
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

        record = InvestigationProcedureTempLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InvestigationProcedureTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_investigationproceduretemp(investigationproceduretemp_id,model_name):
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

        record = InvestigationProcedureTempTemp.objects.get(pk=investigationproceduretemp_id,branch_id=branch_id)
        serializer = InvestigationProcedureTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'investigationproceduretemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_investigationproceduretemp(investigationproceduretemp_id,model_name):
    """
    Deletes a InvestigationProcedureTemp instance with the given ID.
    
    Args:
        investigationproceduretemp_id (int): ID of the InvestigationProcedureTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InvestigationProcedureTemp', investigationproceduretemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, investigationproceduretemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=investigationproceduretemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InvestigationProcedureTempLive.objects.get(pk=investigationproceduretemp_id,branch_id=branch_id)
            serializer = InvestigationProcedureTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InvestigationProcedureTemp', investigationproceduretemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InvestigationProcedureTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InvestigationProcedureTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_investigationproceduretemp_tempdata(investigationproceduretemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationProcedureTempTemp.objects.get(code=investigationproceduretemp_id,branch_id=branch_id)
        serializer = InvestigationProcedureTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_investigationproceduretemp_live(investigationproceduretemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationProcedureTempLive.objects.get(code=investigationproceduretemp_id,branch_id=branch_id)
        serializer = InvestigationProcedureTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InvestigationProcedureTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationProcedureTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InvestigationProcedureTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InvestigationProcedureTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationProcedureTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InvestigationProcedureTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_medicalcertificates(uhid, visit_id, bill_id, mc_templates, authorize_dr, finalized):
    """
    Creates a MedicalCertificates instance with the provided data.
        Args:
        uhid, visit_id, bill_id, mc_templates, authorize_dr, finalized: Keyword arguments for MedicalCertificates fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'mc_templates': mc_templates,
			'authorize_dr': authorize_dr,
			'finalized': finalized,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = MedicalCertificatesTempSerializer(data=data_create)
        serializer_live=MedicalCertificatesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='MedicalCertificates'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                # 'temp_errors': serializer_temp.errors,
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_medicalcertificates_temp(code,type,uhid=None, visit_id=None, bill_id=None, mc_templates=None, authorize_dr=None, finalized=None):
    """
    Updates a MedicalCertificates instance with the provided data.
    
    Args:
        medicalcertificates_id (int): ID of the MedicalCertificates to update.
        uhid=None, visit_id=None, bill_id=None, mc_templates=None, authorize_dr=None, finalized=None: Keyword arguments for MedicalCertificates fields to update.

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

        if  is_have_permission(request,APP_NAME, 'MedicalCertificates',code):

            existing_instance = MedicalCertificatesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'mc_templates': mc_templates,
			'authorize_dr': authorize_dr,
			'finalized': finalized,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MedicalCertificatesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MedicalCertificates'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'mc_templates': mc_templates,
			'authorize_dr': authorize_dr,
			'finalized': finalized,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MedicalCertificatesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MedicalCertificates'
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
     
    except  MedicalCertificatesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_medicalcertificates(medicalcertificates_id=None):
    """
    Retrieves and serializes a MedicalCertificates instance by its ID or all instances if ID is None.
    
    Args:
        MedicalCertificates_id (int, optional): ID of the MedicalCertificates to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if medicalcertificates_id is not None:
            record = MedicalCertificatesTemp.objects.get(pk=medicalcertificates_id,branch_id=branch_id)
            serializer = MedicalCertificatesTempSerializer(record).data
        else:
            obj = MedicalCertificatesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='MedicalCertificates')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'MedicalCertificates').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'MedicalCertificates')
            live_data = MedicalCertificatesLiveSerializer(obj, many=True).data
            temp_data = MedicalCertificatesTempSerializer(obj_pa, many=True).data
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


def view_medicalcertificates_single(code):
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

        record = MedicalCertificatesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = MedicalCertificatesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_medicalcertificates(medicalcertificates_id,model_name):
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

        record = MedicalCertificatesTemp.objects.get(pk=medicalcertificates_id,branch_id=branch_id)
        serializer = MedicalCertificatesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'medicalcertificates':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_medicalcertificates(medicalcertificates_id,model_name):
    """
    Deletes a MedicalCertificates instance with the given ID.
    
    Args:
        medicalcertificates_id (int): ID of the MedicalCertificates to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'MedicalCertificates', medicalcertificates_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, medicalcertificates_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=medicalcertificates_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = MedicalCertificatesLive.objects.get(pk=medicalcertificates_id,branch_id=branch_id)
            serializer = MedicalCertificatesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'MedicalCertificates', medicalcertificates_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'MedicalCertificates':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except MedicalCertificatesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_medicalcertificates_tempdata(medicalcertificates_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MedicalCertificatesTemp.objects.get(code=medicalcertificates_id,branch_id=branch_id)
        serializer = MedicalCertificatesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_medicalcertificates_live(medicalcertificates_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MedicalCertificatesLive.objects.get(code=medicalcertificates_id,branch_id=branch_id)
        serializer = MedicalCertificatesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_MedicalCertificates(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MedicalCertificatesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except MedicalCertificatesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_MedicalCertificates(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MedicalCertificatesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except MedicalCertificatesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_nursingnotes(uhid, visit_id, diagnosis, hospital_number, chemotherapy_protocol):
    """
    Creates a NursingNotes instance with the provided data.
        Args:
        uhid, visit_id, diagnosis, hospital_number, chemotherapy_protocol: Keyword arguments for NursingNotes fields.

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
			'visit_id': visit_id,
			'diagnosis': diagnosis,
			'hospital_number': hospital_number,
			'chemotherapy_protocol': chemotherapy_protocol,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = NursingNotesTempSerializer(data=data_create)
        serializer_live=NursingNotesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='NursingNotes'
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

def update_nursingnotes_temp(code,type,uhid=None, visit_id=None, diagnosis=None, hospital_number=None, chemotherapy_protocol=None):
    """
    Updates a NursingNotes instance with the provided data.
    
    Args:
        nursingnotes_id (int): ID of the NursingNotes to update.
        uhid=None, visit_id=None, diagnosis=None, hospital_number=None, chemotherapy_protocol=None: Keyword arguments for NursingNotes fields to update.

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

        if  is_have_permission(request,APP_NAME, 'NursingNotes',code):

            existing_instance = NursingNotesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'diagnosis': diagnosis,
			'hospital_number': hospital_number,
			'chemotherapy_protocol': chemotherapy_protocol,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = NursingNotesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='NursingNotes'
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
			'visit_id': visit_id,
			'diagnosis': diagnosis,
			'hospital_number': hospital_number,
			'chemotherapy_protocol': chemotherapy_protocol,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = NursingNotesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='NursingNotes'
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
     
    except  NursingNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_nursingnotes(nursingnotes_id=None):
    """
    Retrieves and serializes a NursingNotes instance by its ID or all instances if ID is None.
    
    Args:
        NursingNotes_id (int, optional): ID of the NursingNotes to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if nursingnotes_id is not None:
            record = NursingNotesTemp.objects.get(pk=nursingnotes_id,branch_id=branch_id)
            serializer = NursingNotesTempSerializer(record).data
        else:
            obj = NursingNotesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='NursingNotes')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'NursingNotes').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'NursingNotes')
            live_data = NursingNotesLiveSerializer(obj, many=True).data
            temp_data = NursingNotesTempSerializer(obj_pa, many=True).data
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


def view_nursingnotes_single(code):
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

        record = NursingNotesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = NursingNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_nursingnotes(nursingnotes_id,model_name):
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

        record = NursingNotesTemp.objects.get(pk=nursingnotes_id,branch_id=branch_id)
        serializer = NursingNotesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'nursingnotes':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_nursingnotes(nursingnotes_id,model_name):
    """
    Deletes a NursingNotes instance with the given ID.
    
    Args:
        nursingnotes_id (int): ID of the NursingNotes to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'NursingNotes', nursingnotes_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, nursingnotes_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=nursingnotes_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = NursingNotesLive.objects.get(pk=nursingnotes_id,branch_id=branch_id)
            serializer = NursingNotesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'NursingNotes', nursingnotes_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'NursingNotes':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except NursingNotesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_nursingnotes_tempdata(nursingnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NursingNotesTemp.objects.get(code=nursingnotes_id,branch_id=branch_id)
        serializer = NursingNotesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_nursingnotes_live(nursingnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = NursingNotesLive.objects.get(code=nursingnotes_id,branch_id=branch_id)
        serializer = NursingNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_NursingNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=NursingNotesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except NursingNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_NursingNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=NursingNotesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except NursingNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *

def create_patientallergy(uhid, visit_id, bill_id, allergy_type, allergen, reaction, pat_allergy_date):
    """
    Creates a PatientAllergy instance with the provided data.
        Args:
        uhid, visit_id, bill_id, type, allergen, reaction, pat_allergy_date: Keyword arguments for PatientAllergy fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'allergy_type': allergy_type,
			'allergen': allergen,
			'reaction': reaction,
			'pat_allergy_date': pat_allergy_date,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PatientAllergyTempSerializer(data=data_create)
        serializer_live=PatientAllergyLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PatientAllergy'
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

def update_patientallergy_temp(code,type,uhid=None, visit_id=None, bill_id=None, allergy_type=None, allergen=None, reaction=None, pat_allergy_date=None):
    """
    Updates a PatientAllergy instance with the provided data.
    
    Args:
        patientallergy_id (int): ID of the PatientAllergy to update.
        uhid=None, visit_id=None, bill_id=None, type=None, allergen=None, reaction=None, pat_allergy_date=None: Keyword arguments for PatientAllergy fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PatientAllergy',code):

            existing_instance = PatientAllergyTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'allergy_type': allergy_type,
			'allergen': allergen,
			'reaction': reaction,
			'pat_allergy_date': pat_allergy_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientAllergyTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientAllergy'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'allergy_type': allergy_type,
			'allergen': allergen,
			'reaction': reaction,
			'pat_allergy_date': pat_allergy_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientAllergyTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientAllergy'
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
     
    except  PatientAllergyTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_patientallergy(patientallergy_id=None):
    """
    Retrieves and serializes a PatientAllergy instance by its ID or all instances if ID is None.
    
    Args:
        PatientAllergy_id (int, optional): ID of the PatientAllergy to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if patientallergy_id is not None:
            record = PatientAllergyTemp.objects.get(pk=patientallergy_id,branch_id=branch_id)
            serializer = PatientAllergyTempSerializer(record).data
        else:
            obj = PatientAllergyLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PatientAllergy')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PatientAllergy').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PatientAllergy')
            live_data = PatientAllergyLiveSerializer(obj, many=True).data
            temp_data = PatientAllergyTempSerializer(obj_pa, many=True).data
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


def view_patientallergy_single(code):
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

        record = PatientAllergyLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PatientAllergyLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_patientallergy(patientallergy_id,model_name):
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

        record = PatientAllergyTemp.objects.get(pk=patientallergy_id,branch_id=branch_id)
        serializer = PatientAllergyTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'patientallergy':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_patientallergy(patientallergy_id,model_name):
    """
    Deletes a PatientAllergy instance with the given ID.
    
    Args:
        patientallergy_id (int): ID of the PatientAllergy to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PatientAllergy', patientallergy_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, patientallergy_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=patientallergy_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PatientAllergyLive.objects.get(pk=patientallergy_id,branch_id=branch_id)
            serializer = PatientAllergyLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PatientAllergy', patientallergy_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PatientAllergy':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PatientAllergyLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_patientallergy_tempdata(patientallergy_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientAllergyTemp.objects.get(code=patientallergy_id,branch_id=branch_id)
        serializer = PatientAllergyTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_patientallergy_live(patientallergy_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientAllergyLive.objects.get(code=patientallergy_id,branch_id=branch_id)
        serializer = PatientAllergyLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PatientAllergy(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientAllergyTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PatientAllergyTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PatientAllergy(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientAllergyLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PatientAllergyTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_patientimmunization(uhid, visit_id, bill_no, immunization,immunization_date):
    """
    Creates a PatientImmunization instance with the provided data.
        Args:
        uhid, visit_id, bill_no, immunization, immunization_date: Keyword arguments for PatientImmunization fields.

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
			'visit_id': visit_id,
			'bill_no': bill_no,
			'immunization': immunization,
			'immunization_date': immunization_date,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PatientImmunizationTempSerializer(data=data_create)
        serializer_live=PatientImmunizationLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PatientImmunization'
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
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_patientimmunization_temp(code,type,uhid=None, visit_id=None, bill_no=None, immunization=None, immunization_date=None):
    """
    Updates a PatientImmunization instance with the provided data.
    
    Args:
        patientimmunization_id (int): ID of the PatientImmunization to update.
        uhid=None, visit_id=None, bill_no=None, immunization=None, immunization_date=None: Keyword arguments for PatientImmunization fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PatientImmunization',code):

            existing_instance = PatientImmunizationTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_no': bill_no,
			'immunization': immunization,
			'immunization_date': immunization_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientImmunizationTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientImmunization'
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
			'visit_id': visit_id,
			'bill_no': bill_no,
			'immunization': immunization,
			'immunization_date': immunization_date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientImmunizationTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientImmunization'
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
     
    except  PatientImmunizationTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_patientimmunization(patientimmunization_id=None):
    """
    Retrieves and serializes a PatientImmunization instance by its ID or all instances if ID is None.
    
    Args:
        PatientImmunization_id (int, optional): ID of the PatientImmunization to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if patientimmunization_id is not None:
            record = PatientImmunizationTemp.objects.get(pk=patientimmunization_id,branch_id=branch_id)
            serializer = PatientImmunizationTempSerializer(record).data
        else:
            obj = PatientImmunizationLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PatientImmunization')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PatientImmunization').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PatientImmunization')
            live_data = PatientImmunizationLiveSerializer(obj, many=True).data
            temp_data = PatientImmunizationTempSerializer(obj_pa, many=True).data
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


def view_patientimmunization_single(code):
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

        record = PatientImmunizationLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PatientImmunizationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_patientimmunization(patientimmunization_id,model_name):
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

        record = PatientImmunizationTemp.objects.get(pk=patientimmunization_id,branch_id=branch_id)
        serializer = PatientImmunizationTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'patientimmunization':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_patientimmunization(patientimmunization_id,model_name):
    """
    Deletes a PatientImmunization instance with the given ID.
    
    Args:
        patientimmunization_id (int): ID of the PatientImmunization to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PatientImmunization', patientimmunization_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, patientimmunization_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=patientimmunization_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PatientImmunizationLive.objects.get(pk=patientimmunization_id,branch_id=branch_id)
            serializer = PatientImmunizationLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PatientImmunization', patientimmunization_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PatientImmunization':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PatientImmunizationLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_patientimmunization_tempdata(patientimmunization_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientImmunizationTemp.objects.get(code=patientimmunization_id,branch_id=branch_id)
        serializer = PatientImmunizationTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_patientimmunization_live(patientimmunization_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientImmunizationLive.objects.get(code=patientimmunization_id,branch_id=branch_id)
        serializer = PatientImmunizationLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PatientImmunization(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientImmunizationTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PatientImmunizationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PatientImmunization(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientImmunizationLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PatientImmunizationTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_premedicinemain(uhid, visit_id, bill_id, medichine_status):
    """
    Creates a PreMedicineMain instance with the provided data.
        Args:
        uhid, visit_id, bill_id, medichine_status: Keyword arguments for PreMedicineMain fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'medichine_status': medichine_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PreMedicineMainTempSerializer(data=data_create)
        serializer_live=PreMedicineMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PreMedicineMain'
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

def update_premedicinemain_temp(code,type,uhid=None, visit_id=None, bill_id=None, medichine_status=None):
    """
    Updates a PreMedicineMain instance with the provided data.
    
    Args:
        premedicinemain_id (int): ID of the PreMedicineMain to update.
        uhid=None, visit_id=None, bill_id=None, medichine_status=None: Keyword arguments for PreMedicineMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PreMedicineMain',code):

            existing_instance = PreMedicineMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'medichine_status': medichine_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreMedicineMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreMedicineMain'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'medichine_status': medichine_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreMedicineMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreMedicineMain'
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
     
    except  PreMedicineMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_premedicinemain(premedicinemain_id=None):
    """
    Retrieves and serializes a PreMedicineMain instance by its ID or all instances if ID is None.
    
    Args:
        PreMedicineMain_id (int, optional): ID of the PreMedicineMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if premedicinemain_id is not None:
            record = PreMedicineMainTemp.objects.get(pk=premedicinemain_id,branch_id=branch_id)
            serializer = PreMedicineMainTempSerializer(record).data
        else:
            obj = PreMedicineMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PreMedicineMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PreMedicineMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PreMedicineMain')
            live_data = PreMedicineMainLiveSerializer(obj, many=True).data
            temp_data = PreMedicineMainTempSerializer(obj_pa, many=True).data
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


def view_premedicinemain_single(code):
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

        record = PreMedicineMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PreMedicineMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_premedicinemain(premedicinemain_id,model_name):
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

        record = PreMedicineMainTemp.objects.get(pk=premedicinemain_id,branch_id=branch_id)
        serializer = PreMedicineMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'premedicinemain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_premedicinemain(premedicinemain_id,model_name):
    """
    Deletes a PreMedicineMain instance with the given ID.
    
    Args:
        premedicinemain_id (int): ID of the PreMedicineMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreMedicineMain', premedicinemain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, premedicinemain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=premedicinemain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PreMedicineMainLive.objects.get(pk=premedicinemain_id,branch_id=branch_id)
            serializer = PreMedicineMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PreMedicineMain', premedicinemain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PreMedicineMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PreMedicineMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_premedicinemain_tempdata(premedicinemain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreMedicineMainTemp.objects.get(code=premedicinemain_id,branch_id=branch_id)
        serializer = PreMedicineMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_premedicinemain_live(premedicinemain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreMedicineMainLive.objects.get(code=premedicinemain_id,branch_id=branch_id)
        serializer = PreMedicineMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PreMedicineMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreMedicineMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PreMedicineMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PreMedicineMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreMedicineMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PreMedicineMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_preproceduralchecklist(uhid, visit_id, referring_doctor, other_name, duration, cause_kidney_disease, comorbidity, type1, site, duration_use, others, reason_last_access_failure, current_intend_access, reason_for_current_intended, procedure_notes, final_access_site, surgeon_name, signature):
    """
    Creates a PreProceduralChecklist instance with the provided data.
        Args:
        uhid, visit_id, referring_doctor, other_name, duration, cause_kidney_disease, comorbidity, type1, site, duration_use, others, reason_last_access_failure, current_intend_access, reason_for_current_intended, procedure_notes, final_access_site, surgeon_name, signature: Keyword arguments for PreProceduralChecklist fields.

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
			'visit_id': visit_id,
			'referring_doctor': referring_doctor,
			'other_name': other_name,
			'duration': duration,
			'cause_kidney_disease': cause_kidney_disease,
			'comorbidity': comorbidity,
			'type1': type1,
			'site': site,
			'duration_use': duration_use,
			'others': others,
			'reason_last_access_failure': reason_last_access_failure,
			'current_intend_access': current_intend_access,
			'reason_for_current_intended': reason_for_current_intended,
			'procedure_notes': procedure_notes,
			'final_access_site': final_access_site,
			'surgeon_name': surgeon_name,
			'signature': signature,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PreProceduralChecklistTempSerializer(data=data_create)
        serializer_live=PreProceduralChecklistLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PreProceduralChecklist'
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

def update_preproceduralchecklist_temp(code,type,uhid=None, visit_id=None, referring_doctor=None, other_name=None, duration=None, cause_kidney_disease=None, comorbidity=None, type1=None, site=None, duration_use=None, others=None, reason_last_access_failure=None, current_intend_access=None, reason_for_current_intended=None, procedure_notes=None, final_access_site=None, surgeon_name=None, signature=None):
    """
    Updates a PreProceduralChecklist instance with the provided data.
    
    Args:
        preproceduralchecklist_id (int): ID of the PreProceduralChecklist to update.
        uhid=None, visit_id=None, referring_doctor=None, other_name=None, duration=None, cause_kidney_disease=None, comorbidity=None, type1=None, site=None, duration_use=None, others=None, reason_last_access_failure=None, current_intend_access=None, reason_for_current_intended=None, procedure_notes=None, final_access_site=None, surgeon_name=None, signature=None: Keyword arguments for PreProceduralChecklist fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PreProceduralChecklist',code):

            existing_instance = PreProceduralChecklistTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'referring_doctor': referring_doctor,
			'other_name': other_name,
			'duration': duration,
			'cause_kidney_disease': cause_kidney_disease,
			'comorbidity': comorbidity,
			'type1': type1,
			'site': site,
			'duration_use': duration_use,
			'others': others,
			'reason_last_access_failure': reason_last_access_failure,
			'current_intend_access': current_intend_access,
			'reason_for_current_intended': reason_for_current_intended,
			'procedure_notes': procedure_notes,
			'final_access_site': final_access_site,
			'surgeon_name': surgeon_name,
			'signature': signature,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreProceduralChecklistTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreProceduralChecklist'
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
			'visit_id': visit_id,
			'referring_doctor': referring_doctor,
			'other_name': other_name,
			'duration': duration,
			'cause_kidney_disease': cause_kidney_disease,
			'comorbidity': comorbidity,
			'type1': type1,
			'site': site,
			'duration_use': duration_use,
			'others': others,
			'reason_last_access_failure': reason_last_access_failure,
			'current_intend_access': current_intend_access,
			'reason_for_current_intended': reason_for_current_intended,
			'procedure_notes': procedure_notes,
			'final_access_site': final_access_site,
			'surgeon_name': surgeon_name,
			'signature': signature,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreProceduralChecklistTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreProceduralChecklist'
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
     
    except  PreProceduralChecklistTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_preproceduralchecklist(preproceduralchecklist_id=None):
    """
    Retrieves and serializes a PreProceduralChecklist instance by its ID or all instances if ID is None.
    
    Args:
        PreProceduralChecklist_id (int, optional): ID of the PreProceduralChecklist to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if preproceduralchecklist_id is not None:
            record = PreProceduralChecklistTemp.objects.get(pk=preproceduralchecklist_id,branch_id=branch_id)
            serializer = PreProceduralChecklistTempSerializer(record).data
        else:
            obj = PreProceduralChecklistLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PreProceduralChecklist')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PreProceduralChecklist').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PreProceduralChecklist')
            live_data = PreProceduralChecklistLiveSerializer(obj, many=True).data
            temp_data = PreProceduralChecklistTempSerializer(obj_pa, many=True).data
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


def view_preproceduralchecklist_single(code):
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

        record = PreProceduralChecklistLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PreProceduralChecklistLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_preproceduralchecklist(preproceduralchecklist_id,model_name):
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

        record = PreProceduralChecklistTemp.objects.get(pk=preproceduralchecklist_id,branch_id=branch_id)
        serializer = PreProceduralChecklistTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'preproceduralchecklist':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_preproceduralchecklist(preproceduralchecklist_id,model_name):
    """
    Deletes a PreProceduralChecklist instance with the given ID.
    
    Args:
        preproceduralchecklist_id (int): ID of the PreProceduralChecklist to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreProceduralChecklist', preproceduralchecklist_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, preproceduralchecklist_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=preproceduralchecklist_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PreProceduralChecklistLive.objects.get(pk=preproceduralchecklist_id,branch_id=branch_id)
            serializer = PreProceduralChecklistLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PreProceduralChecklist', preproceduralchecklist_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PreProceduralChecklist':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PreProceduralChecklistLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_preproceduralchecklist_tempdata(preproceduralchecklist_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreProceduralChecklistTemp.objects.get(code=preproceduralchecklist_id,branch_id=branch_id)
        serializer = PreProceduralChecklistTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_preproceduralchecklist_live(preproceduralchecklist_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreProceduralChecklistLive.objects.get(code=preproceduralchecklist_id,branch_id=branch_id)
        serializer = PreProceduralChecklistLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PreProceduralChecklist(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreProceduralChecklistTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PreProceduralChecklistTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PreProceduralChecklist(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreProceduralChecklistLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PreProceduralChecklistTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_presentingcomplaint(uhid, visit_id, bill_id, visit_date, presenting_comp, initial_comp):
    """
    Creates a PresentingComplaint instance with the provided data.
        Args:
        uhid, visit_id, bill_id, visit_date, presenting_comp, initial_comp: Keyword arguments for PresentingComplaint fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'visit_date': visit_date,
			'presenting_comp': presenting_comp,
			'initial_comp': initial_comp,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PresentingComplaintTempSerializer(data=data_create)
        serializer_live=PresentingComplaintLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PresentingComplaint'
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

def update_presentingcomplaint_temp(code,type,uhid=None, visit_id=None, bill_id=None, visit_date=None, presenting_comp=None, initial_comp=None):
    """
    Updates a PresentingComplaint instance with the provided data.
    
    Args:
        presentingcomplaint_id (int): ID of the PresentingComplaint to update.
        uhid=None, visit_id=None, bill_id=None, visit_date=None, presenting_comp=None, initial_comp=None: Keyword arguments for PresentingComplaint fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PresentingComplaint',code):

            existing_instance = PresentingComplaintTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'visit_date': visit_date,
			'presenting_comp': presenting_comp,
			'initial_comp': initial_comp,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PresentingComplaintTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PresentingComplaint'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'visit_date': visit_date,
			'presenting_comp': presenting_comp,
			'initial_comp': initial_comp,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PresentingComplaintTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PresentingComplaint'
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
     
    except  PresentingComplaintTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_presentingcomplaint(presentingcomplaint_id=None):
    """
    Retrieves and serializes a PresentingComplaint instance by its ID or all instances if ID is None.
    
    Args:
        PresentingComplaint_id (int, optional): ID of the PresentingComplaint to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if presentingcomplaint_id is not None:
            record = PresentingComplaintTemp.objects.get(pk=presentingcomplaint_id,branch_id=branch_id)
            serializer = PresentingComplaintTempSerializer(record).data
        else:
            obj = PresentingComplaintLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PresentingComplaint')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PresentingComplaint').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PresentingComplaint')
            live_data = PresentingComplaintLiveSerializer(obj, many=True).data
            temp_data = PresentingComplaintTempSerializer(obj_pa, many=True).data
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


def view_presentingcomplaint_single(code):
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

        record = PresentingComplaintLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PresentingComplaintLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_presentingcomplaint(presentingcomplaint_id,model_name):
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

        record = PresentingComplaintTemp.objects.get(pk=presentingcomplaint_id,branch_id=branch_id)
        serializer = PresentingComplaintTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'presentingcomplaint':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_presentingcomplaint(presentingcomplaint_id,model_name):
    """
    Deletes a PresentingComplaint instance with the given ID.
    
    Args:
        presentingcomplaint_id (int): ID of the PresentingComplaint to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PresentingComplaint', presentingcomplaint_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, presentingcomplaint_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=presentingcomplaint_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PresentingComplaintLive.objects.get(pk=presentingcomplaint_id,branch_id=branch_id)
            serializer = PresentingComplaintLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PresentingComplaint', presentingcomplaint_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PresentingComplaint':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PresentingComplaintLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_presentingcomplaint_tempdata(presentingcomplaint_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PresentingComplaintTemp.objects.get(code=presentingcomplaint_id,branch_id=branch_id)
        serializer = PresentingComplaintTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_presentingcomplaint_live(presentingcomplaint_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PresentingComplaintLive.objects.get(code=presentingcomplaint_id,branch_id=branch_id)
        serializer = PresentingComplaintLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PresentingComplaint(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PresentingComplaintTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PresentingComplaintTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PresentingComplaint(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PresentingComplaintLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PresentingComplaintTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_referralform(uhid, visit_id, referring_doctor, referral_hospital, other_names, duration_dialysis, cause_kidney, comorbidity, reason, current_medication, dosage, duration, others, procedural_notes):
    """
    Creates a ReferralForm instance with the provided data.
        Args:
        uhid, visit_id, referring_doctor, referral_hospital, other_names, duration_dialysis, cause_kidney, comorbidity, reason, current_medication, dosage, duration, others, procedural_notes: Keyword arguments for ReferralForm fields.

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
			'visit_id': visit_id,
			'referring_doctor': referring_doctor,
			'referral_hospital': referral_hospital,
			'other_names': other_names,
			'duration_dialysis': duration_dialysis,
			'cause_kidney': cause_kidney,
			'comorbidity': comorbidity,
			'reason': reason,
			'current_medication': current_medication,
			'dosage': dosage,
			'duration': duration,
			'others': others,
			'procedural_notes': procedural_notes,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ReferralFormTempSerializer(data=data_create)
        serializer_live=ReferralFormLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ReferralForm'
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

def update_referralform_temp(code,type,uhid=None, visit_id=None, referring_doctor=None, referral_hospital=None, other_names=None, duration_dialysis=None, cause_kidney=None, comorbidity=None, reason=None, current_medication=None, dosage=None, duration=None, others=None, procedural_notes=None):
    """
    Updates a ReferralForm instance with the provided data.
    
    Args:
        referralform_id (int): ID of the ReferralForm to update.
        uhid=None, visit_id=None, referring_doctor=None, referral_hospital=None, other_names=None, duration_dialysis=None, cause_kidney=None, comorbidity=None, reason=None, current_medication=None, dosage=None, duration=None, others=None, procedural_notes=None: Keyword arguments for ReferralForm fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ReferralForm',code):

            existing_instance = ReferralFormTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'referring_doctor': referring_doctor,
			'referral_hospital': referral_hospital,
			'other_names': other_names,
			'duration_dialysis': duration_dialysis,
			'cause_kidney': cause_kidney,
			'comorbidity': comorbidity,
			'reason': reason,
			'current_medication': current_medication,
			'dosage': dosage,
			'duration': duration,
			'others': others,
			'procedural_notes': procedural_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ReferralFormTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ReferralForm'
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
			'visit_id': visit_id,
			'referring_doctor': referring_doctor,
			'referral_hospital': referral_hospital,
			'other_names': other_names,
			'duration_dialysis': duration_dialysis,
			'cause_kidney': cause_kidney,
			'comorbidity': comorbidity,
			'reason': reason,
			'current_medication': current_medication,
			'dosage': dosage,
			'duration': duration,
			'others': others,
			'procedural_notes': procedural_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ReferralFormTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ReferralForm'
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
     
    except  ReferralFormTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_referralform(referralform_id=None):
    """
    Retrieves and serializes a ReferralForm instance by its ID or all instances if ID is None.
    
    Args:
        ReferralForm_id (int, optional): ID of the ReferralForm to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if referralform_id is not None:
            record = ReferralFormTemp.objects.get(pk=referralform_id,branch_id=branch_id)
            serializer = ReferralFormTempSerializer(record).data
        else:
            obj = ReferralFormLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ReferralForm')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ReferralForm').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ReferralForm')
            live_data = ReferralFormLiveSerializer(obj, many=True).data
            temp_data = ReferralFormTempSerializer(obj_pa, many=True).data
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


def view_referralform_single(code):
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

        record = ReferralFormLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ReferralFormLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_referralform(referralform_id,model_name):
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

        record = ReferralFormTemp.objects.get(pk=referralform_id,branch_id=branch_id)
        serializer = ReferralFormTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'referralform':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_referralform(referralform_id,model_name):
    """
    Deletes a ReferralForm instance with the given ID.
    
    Args:
        referralform_id (int): ID of the ReferralForm to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ReferralForm', referralform_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, referralform_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=referralform_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ReferralFormLive.objects.get(pk=referralform_id,branch_id=branch_id)
            serializer = ReferralFormLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ReferralForm', referralform_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ReferralForm':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ReferralFormLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_referralform_tempdata(referralform_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ReferralFormTemp.objects.get(code=referralform_id,branch_id=branch_id)
        serializer = ReferralFormTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_referralform_live(referralform_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ReferralFormLive.objects.get(code=referralform_id,branch_id=branch_id)
        serializer = ReferralFormLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ReferralForm(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ReferralFormTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ReferralFormTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ReferralForm(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ReferralFormLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ReferralFormTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_referralnotes(uhid, visit_id, date, doctor, register_id, diagnosis):
    """
    Creates a ReferralNotes instance with the provided data.
        Args:
        uhid, visit_id, date, doctor, register_id, diagnosis: Keyword arguments for ReferralNotes fields.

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
			'visit_id': visit_id,
			'date': date,
			'doctor': doctor,
			'register_id': register_id,
			'diagnosis': diagnosis,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ReferralNotesTempSerializer(data=data_create)
        serializer_live=ReferralNotesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ReferralNotes'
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

def update_referralnotes_temp(code,type,uhid=None, visit_id=None, date=None, doctor=None, register_id=None, diagnosis=None):
    """
    Updates a ReferralNotes instance with the provided data.
    
    Args:
        referralnotes_id (int): ID of the ReferralNotes to update.
        uhid=None, visit_id=None, date=None, doctor=None, register_id=None, diagnosis=None: Keyword arguments for ReferralNotes fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ReferralNotes',code):

            existing_instance = ReferralNotesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'date': date,
			'doctor': doctor,
			'register_id': register_id,
			'diagnosis': diagnosis,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ReferralNotesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ReferralNotes'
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
			'visit_id': visit_id,
			'date': date,
			'doctor': doctor,
			'register_id': register_id,
			'diagnosis': diagnosis,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ReferralNotesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ReferralNotes'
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
     
    except  ReferralNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_referralnotes(referralnotes_id=None):
    """
    Retrieves and serializes a ReferralNotes instance by its ID or all instances if ID is None.
    
    Args:
        ReferralNotes_id (int, optional): ID of the ReferralNotes to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if referralnotes_id is not None:
            record = ReferralNotesTemp.objects.get(pk=referralnotes_id,branch_id=branch_id)
            serializer = ReferralNotesTempSerializer(record).data
        else:
            obj = ReferralNotesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ReferralNotes')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ReferralNotes').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ReferralNotes')
            live_data = ReferralNotesLiveSerializer(obj, many=True).data
            temp_data = ReferralNotesTempSerializer(obj_pa, many=True).data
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


def view_referralnotes_single(code):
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

        record = ReferralNotesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ReferralNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_referralnotes(referralnotes_id,model_name):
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

        record = ReferralNotesTemp.objects.get(pk=referralnotes_id,branch_id=branch_id)
        serializer = ReferralNotesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'referralnotes':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_referralnotes(referralnotes_id,model_name):
    """
    Deletes a ReferralNotes instance with the given ID.
    
    Args:
        referralnotes_id (int): ID of the ReferralNotes to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ReferralNotes', referralnotes_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, referralnotes_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=referralnotes_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ReferralNotesLive.objects.get(pk=referralnotes_id,branch_id=branch_id)
            serializer = ReferralNotesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ReferralNotes', referralnotes_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ReferralNotes':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ReferralNotesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_referralnotes_tempdata(referralnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ReferralNotesTemp.objects.get(code=referralnotes_id,branch_id=branch_id)
        serializer = ReferralNotesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_referralnotes_live(referralnotes_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ReferralNotesLive.objects.get(code=referralnotes_id,branch_id=branch_id)
        serializer = ReferralNotesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ReferralNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ReferralNotesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ReferralNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ReferralNotes(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ReferralNotesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ReferralNotesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_triageinfo(uhid, visit_id, bill_id, social_status, tobacco, tobacco_frequency, alcohol, alcohol_frequency, ou, ou_corrected, os, os_corrected, od, od_corrected, heart_disease, diabetes, cancer, other_family_disease, alert, awake, oriented, unresponsive, response_to_pain, color_pink, color_palle, color_cyanosis, skin_warm, skin_cold, skin_hot, skin_dry, past_htn, past_heart_disease, past_diabetes, past_cancer, past_hiv, past_tb, past_other_disease, past_surgery_gall_bladder, past_surgery_appendix, past_surgery_hernia, past_surgery_other, bleeding, skin_intact, skin_other, shortness_of_breath, coughing, vital_bp, vital_pulse, vital_temp, patient_name):
    """
    Creates a TriageInfo instance with the provided data.
        Args:
        uhid, visit_id, bill_id, social_status, tobacco, tobacco_frequency, alcohol, alcohol_frequency, ou, ou_corrected, os, os_corrected, od, od_corrected, heart_disease, diabetes, cancer, other_family_disease, alert, awake, oriented, unresponsive, response_to_pain, color_pink, color_palle, color_cyanosis, skin_warm, skin_cold, skin_hot, skin_dry, past_htn, past_heart_disease, past_diabetes, past_cancer, past_hiv, past_tb, past_other_disease, past_surgery_gall_bladder, past_surgery_appendix, past_surgery_hernia, past_surgery_other, bleeding, skin_intact, skin_other, shortness_of_breath, coughing, vital_bp, vital_pulse, vital_temp, patient_name: Keyword arguments for TriageInfo fields.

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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'social_status': social_status,
			'tobacco': tobacco,
			'tobacco_frequency': tobacco_frequency,
			'alcohol': alcohol,
			'alcohol_frequency': alcohol_frequency,
			'ou': ou,
			'ou_corrected': ou_corrected,
			'os': os,
			'os_corrected': os_corrected,
			'od': od,
			'od_corrected': od_corrected,
			'heart_disease': heart_disease,
			'diabetes': diabetes,
			'cancer': cancer,
			'other_family_disease': other_family_disease,
			'alert': alert,
			'awake': awake,
			'oriented': oriented,
			'unresponsive': unresponsive,
			'response_to_pain': response_to_pain,
			'color_pink': color_pink,
			'color_palle': color_palle,
			'color_cyanosis': color_cyanosis,
			'skin_warm': skin_warm,
			'skin_cold': skin_cold,
			'skin_hot': skin_hot,
			'skin_dry': skin_dry,
			'past_htn': past_htn,
			'past_heart_disease': past_heart_disease,
			'past_diabetes': past_diabetes,
			'past_cancer': past_cancer,
			'past_hiv': past_hiv,
			'past_tb': past_tb,
			'past_other_disease': past_other_disease,
			'past_surgery_gall_bladder': past_surgery_gall_bladder,
			'past_surgery_appendix': past_surgery_appendix,
			'past_surgery_hernia': past_surgery_hernia,
			'past_surgery_other': past_surgery_other,
			'bleeding': bleeding,
			'skin_intact': skin_intact,
			'skin_other': skin_other,
			'shortness_of_breath': shortness_of_breath,
			'coughing': coughing,
			'vital_bp': vital_bp,
			'vital_pulse': vital_pulse,
			'vital_temp': vital_temp,
			'patient_name': patient_name,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = TriageInfoTempSerializer(data=data_create)
        serializer_live=TriageInfoLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='TriageInfo'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {temp_instance} Temp ')
     
        else:
            errors = {
                
                'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_triageinfo_temp(code,type,uhid=None, visit_id=None, bill_id=None, social_status=None, tobacco=None, tobacco_frequency=None, alcohol=None, alcohol_frequency=None, ou=None, ou_corrected=None, os=None, os_corrected=None, od=None, od_corrected=None, heart_disease=None, diabetes=None, cancer=None, other_family_disease=None, alert=None, awake=None, oriented=None, unresponsive=None, response_to_pain=None, color_pink=None, color_palle=None, color_cyanosis=None, skin_warm=None, skin_cold=None, skin_hot=None, skin_dry=None, past_htn=None, past_heart_disease=None, past_diabetes=None, past_cancer=None, past_hiv=None, past_tb=None, past_other_disease=None, past_surgery_gall_bladder=None, past_surgery_appendix=None, past_surgery_hernia=None, past_surgery_other=None, bleeding=None, skin_intact=None, skin_other=None, shortness_of_breath=None, coughing=None, vital_bp=None, vital_pulse=None, vital_temp=None, patient_name=None):
    """
    Updates a TriageInfo instance with the provided data.
    
    Args:
        triageinfo_id (int): ID of the TriageInfo to update.
        uhid=None, visit_id=None, bill_id=None, social_status=None, tobacco=None, tobacco_frequency=None, alcohol=None, alcohol_frequency=None, ou=None, ou_corrected=None, os=None, os_corrected=None, od=None, od_corrected=None, heart_disease=None, diabetes=None, cancer=None, other_family_disease=None, alert=None, awake=None, oriented=None, unresponsive=None, response_to_pain=None, color_pink=None, color_palle=None, color_cyanosis=None, skin_warm=None, skin_cold=None, skin_hot=None, skin_dry=None, past_htn=None, past_heart_disease=None, past_diabetes=None, past_cancer=None, past_hiv=None, past_tb=None, past_other_disease=None, past_surgery_gall_bladder=None, past_surgery_appendix=None, past_surgery_hernia=None, past_surgery_other=None, bleeding=None, skin_intact=None, skin_other=None, shortness_of_breath=None, coughing=None, vital_bp=None, vital_pulse=None, vital_temp=None, patient_name=None: Keyword arguments for TriageInfo fields to update.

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

        if  is_have_permission(request,APP_NAME, 'TriageInfo',code):

            existing_instance = TriageInfoTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_id': bill_id,
			'social_status': social_status,
			'tobacco': tobacco,
			'tobacco_frequency': tobacco_frequency,
			'alcohol': alcohol,
			'alcohol_frequency': alcohol_frequency,
			'ou': ou,
			'ou_corrected': ou_corrected,
			'os': os,
			'os_corrected': os_corrected,
			'od': od,
			'od_corrected': od_corrected,
			'heart_disease': heart_disease,
			'diabetes': diabetes,
			'cancer': cancer,
			'other_family_disease': other_family_disease,
			'alert': alert,
			'awake': awake,
			'oriented': oriented,
			'unresponsive': unresponsive,
			'response_to_pain': response_to_pain,
			'color_pink': color_pink,
			'color_palle': color_palle,
			'color_cyanosis': color_cyanosis,
			'skin_warm': skin_warm,
			'skin_cold': skin_cold,
			'skin_hot': skin_hot,
			'skin_dry': skin_dry,
			'past_htn': past_htn,
			'past_heart_disease': past_heart_disease,
			'past_diabetes': past_diabetes,
			'past_cancer': past_cancer,
			'past_hiv': past_hiv,
			'past_tb': past_tb,
			'past_other_disease': past_other_disease,
			'past_surgery_gall_bladder': past_surgery_gall_bladder,
			'past_surgery_appendix': past_surgery_appendix,
			'past_surgery_hernia': past_surgery_hernia,
			'past_surgery_other': past_surgery_other,
			'bleeding': bleeding,
			'skin_intact': skin_intact,
			'skin_other': skin_other,
			'shortness_of_breath': shortness_of_breath,
			'coughing': coughing,
			'vital_bp': vital_bp,
			'vital_pulse': vital_pulse,
			'vital_temp': vital_temp,
			'patient_name': patient_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = TriageInfoTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='TriageInfo'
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
			'visit_id': visit_id,
			'bill_id': bill_id,
			'social_status': social_status,
			'tobacco': tobacco,
			'tobacco_frequency': tobacco_frequency,
			'alcohol': alcohol,
			'alcohol_frequency': alcohol_frequency,
			'ou': ou,
			'ou_corrected': ou_corrected,
			'os': os,
			'os_corrected': os_corrected,
			'od': od,
			'od_corrected': od_corrected,
			'heart_disease': heart_disease,
			'diabetes': diabetes,
			'cancer': cancer,
			'other_family_disease': other_family_disease,
			'alert': alert,
			'awake': awake,
			'oriented': oriented,
			'unresponsive': unresponsive,
			'response_to_pain': response_to_pain,
			'color_pink': color_pink,
			'color_palle': color_palle,
			'color_cyanosis': color_cyanosis,
			'skin_warm': skin_warm,
			'skin_cold': skin_cold,
			'skin_hot': skin_hot,
			'skin_dry': skin_dry,
			'past_htn': past_htn,
			'past_heart_disease': past_heart_disease,
			'past_diabetes': past_diabetes,
			'past_cancer': past_cancer,
			'past_hiv': past_hiv,
			'past_tb': past_tb,
			'past_other_disease': past_other_disease,
			'past_surgery_gall_bladder': past_surgery_gall_bladder,
			'past_surgery_appendix': past_surgery_appendix,
			'past_surgery_hernia': past_surgery_hernia,
			'past_surgery_other': past_surgery_other,
			'bleeding': bleeding,
			'skin_intact': skin_intact,
			'skin_other': skin_other,
			'shortness_of_breath': shortness_of_breath,
			'coughing': coughing,
			'vital_bp': vital_bp,
			'vital_pulse': vital_pulse,
			'vital_temp': vital_temp,
			'patient_name': patient_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = TriageInfoTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='TriageInfo'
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
     
    except  TriageInfoTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_triageinfo(triageinfo_id=None):
    """
    Retrieves and serializes a TriageInfo instance by its ID or all instances if ID is None.
    
    Args:
        TriageInfo_id (int, optional): ID of the TriageInfo to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if triageinfo_id is not None:
            record = TriageInfoTemp.objects.get(pk=triageinfo_id,branch_id=branch_id)
            serializer = TriageInfoTempSerializer(record).data
        else:
            obj = TriageInfoLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='TriageInfo')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'TriageInfo').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'TriageInfo')
            live_data = TriageInfoLiveSerializer(obj, many=True).data
            temp_data = TriageInfoTempSerializer(obj_pa, many=True).data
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


def view_triageinfo_single(code):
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

        record = TriageInfoLive.objects.get(pk=code,branch_id=branch_id)
        serializer = TriageInfoLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_triageinfo(triageinfo_id,model_name):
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

        record = TriageInfoTemp.objects.get(pk=triageinfo_id,branch_id=branch_id)
        serializer = TriageInfoTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'triageinfo':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_triageinfo(triageinfo_id,model_name):
    """
    Deletes a TriageInfo instance with the given ID.
    
    Args:
        triageinfo_id (int): ID of the TriageInfo to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'TriageInfo', triageinfo_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, triageinfo_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=triageinfo_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = TriageInfoLive.objects.get(pk=triageinfo_id,branch_id=branch_id)
            serializer = TriageInfoLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'TriageInfo', triageinfo_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'TriageInfo':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except TriageInfoLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_triageinfo_tempdata(triageinfo_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TriageInfoTemp.objects.get(code=triageinfo_id,branch_id=branch_id)
        serializer = TriageInfoTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_triageinfo_live(triageinfo_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TriageInfoLive.objects.get(code=triageinfo_id,branch_id=branch_id)
        serializer = TriageInfoLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_TriageInfo(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=TriageInfoTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except TriageInfoTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_TriageInfo(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=TriageInfoLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except TriageInfoTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from clinical_management.models import *
from master.models import *


def create_dentaltreatmentdetailssub(dental_treatment, treatment_service, treatment_medicines, treatment_status):
    """
    Creates a DentalTreatmentDetailsSub instance with the provided data.
        Args:
        dental_treatment, treatment_service, treatment_medicines, treatment_status: Keyword arguments for DentalTreatmentDetailsSub fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'dental_treatment': dental_treatment,
			'treatment_service': treatment_service,
			'treatment_medicines': treatment_medicines,
			'treatment_status': treatment_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DentalTreatmentDetailsSubTempSerializer(data=data_create)
        serializer_live=DentalTreatmentDetailsSubLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DentalTreatmentDetailsSub'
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

def update_dentaltreatmentdetailssub_temp(code,type,dental_treatment=None, treatment_service=None, treatment_medicines=None, treatment_status=None):
    """
    Updates a DentalTreatmentDetailsSub instance with the provided data.
    
    Args:
        dentaltreatmentdetailssub_id (int): ID of the DentalTreatmentDetailsSub to update.
        dental_treatment=None, treatment_service=None, treatment_medicines=None, treatment_status=None: Keyword arguments for DentalTreatmentDetailsSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DentalTreatmentDetailsSub',code):

            existing_instance = DentalTreatmentDetailsSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'dental_treatment': dental_treatment,
			'treatment_service': treatment_service,
			'treatment_medicines': treatment_medicines,
			'treatment_status': treatment_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DentalTreatmentDetailsSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DentalTreatmentDetailsSub'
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
                data={'dental_treatment': dental_treatment,
			'treatment_service': treatment_service,
			'treatment_medicines': treatment_medicines,
			'treatment_status': treatment_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DentalTreatmentDetailsSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DentalTreatmentDetailsSub'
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
     
    except  DentalTreatmentDetailsSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_dentaltreatmentdetailssub(dentaltreatmentdetailssub_id=None):
    """
    Retrieves and serializes a DentalTreatmentDetailsSub instance by its ID or all instances if ID is None.
    
    Args:
        DentalTreatmentDetailsSub_id (int, optional): ID of the DentalTreatmentDetailsSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if dentaltreatmentdetailssub_id is not None:
            record = DentalTreatmentDetailsSubTemp.objects.get(pk=dentaltreatmentdetailssub_id,branch_id=branch_id)
            serializer = DentalTreatmentDetailsSubTempSerializer(record).data
        else:
            obj = DentalTreatmentDetailsSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DentalTreatmentDetailsSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DentalTreatmentDetailsSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DentalTreatmentDetailsSub')
            live_data = DentalTreatmentDetailsSubLiveSerializer(obj, many=True).data
            temp_data = DentalTreatmentDetailsSubTempSerializer(obj_pa, many=True).data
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


def view_dentaltreatmentdetailssub_single(code):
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

        record = DentalTreatmentDetailsSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DentalTreatmentDetailsSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_dentaltreatmentdetailssub(dentaltreatmentdetailssub_id,model_name):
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

        record = DentalTreatmentDetailsSubTemp.objects.get(pk=dentaltreatmentdetailssub_id,branch_id=branch_id)
        serializer = DentalTreatmentDetailsSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'dentaltreatmentdetailssub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_dentaltreatmentdetailssub(dentaltreatmentdetailssub_id,model_name):
    """
    Deletes a DentalTreatmentDetailsSub instance with the given ID.
    
    Args:
        dentaltreatmentdetailssub_id (int): ID of the DentalTreatmentDetailsSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DentalTreatmentDetailsSub', dentaltreatmentdetailssub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, dentaltreatmentdetailssub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=dentaltreatmentdetailssub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DentalTreatmentDetailsSubLive.objects.get(pk=dentaltreatmentdetailssub_id,branch_id=branch_id)
            serializer = DentalTreatmentDetailsSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DentalTreatmentDetailsSub', dentaltreatmentdetailssub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DentalTreatmentDetailsSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DentalTreatmentDetailsSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_dentaltreatmentdetailssub_tempdata(dentaltreatmentdetailssub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DentalTreatmentDetailsSubTemp.objects.get(code=dentaltreatmentdetailssub_id,branch_id=branch_id)
        serializer = DentalTreatmentDetailsSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_dentaltreatmentdetailssub_live(dentaltreatmentdetailssub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DentalTreatmentDetailsSubLive.objects.get(code=dentaltreatmentdetailssub_id,branch_id=branch_id)
        serializer = DentalTreatmentDetailsSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DentalTreatmentDetailsSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DentalTreatmentDetailsSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DentalTreatmentDetailsSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DentalTreatmentDetailsSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DentalTreatmentDetailsSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DentalTreatmentDetailsSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from clinical_management.models import *


def create_emrinforecord(emrinfo, medical_record_type, medical_record_file):
    """
    Creates a EmrInfoRecord instance with the provided data.
        Args:
        emrinfo, medical_record_type, medical_record_file: Keyword arguments for EmrInfoRecord fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'emrinfo': emrinfo,
			'medical_record_type': medical_record_type,
			'medical_record_file': medical_record_file,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EmrInfoRecordTempSerializer(data=data_create)
        serializer_live=EmrInfoRecordLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EmrInfoRecord'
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

def update_emrinforecord_temp(code,type,emrinfo=None, medical_record_type=None, medical_record_file=None):
    """
    Updates a EmrInfoRecord instance with the provided data.
    
    Args:
        emrinforecord_id (int): ID of the EmrInfoRecord to update.
        emrinfo=None, medical_record_type=None, medical_record_file=None: Keyword arguments for EmrInfoRecord fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EmrInfoRecord',code):

            existing_instance = EmrInfoRecordTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'emrinfo': emrinfo,
			'medical_record_type': medical_record_type,
			'medical_record_file': medical_record_file,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmrInfoRecordTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmrInfoRecord'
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
                data={'emrinfo': emrinfo,
			'medical_record_type': medical_record_type,
			'medical_record_file': medical_record_file,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EmrInfoRecordTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EmrInfoRecord'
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
     
    except  EmrInfoRecordTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_emrinforecord(emrinforecord_id=None):
    """
    Retrieves and serializes a EmrInfoRecord instance by its ID or all instances if ID is None.
    
    Args:
        EmrInfoRecord_id (int, optional): ID of the EmrInfoRecord to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if emrinforecord_id is not None:
            record = EmrInfoRecordTemp.objects.get(pk=emrinforecord_id,branch_id=branch_id)
            serializer = EmrInfoRecordTempSerializer(record).data
        else:
            obj = EmrInfoRecordLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EmrInfoRecord')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EmrInfoRecord').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EmrInfoRecord')
            live_data = EmrInfoRecordLiveSerializer(obj, many=True).data
            temp_data = EmrInfoRecordTempSerializer(obj_pa, many=True).data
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


def view_emrinforecord_single(code):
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

        record = EmrInfoRecordLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EmrInfoRecordLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_emrinforecord(emrinforecord_id,model_name):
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

        record = EmrInfoRecordTemp.objects.get(pk=emrinforecord_id,branch_id=branch_id)
        serializer = EmrInfoRecordTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'emrinforecord':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_emrinforecord(emrinforecord_id,model_name):
    """
    Deletes a EmrInfoRecord instance with the given ID.
    
    Args:
        emrinforecord_id (int): ID of the EmrInfoRecord to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EmrInfoRecord', emrinforecord_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, emrinforecord_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=emrinforecord_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EmrInfoRecordLive.objects.get(pk=emrinforecord_id,branch_id=branch_id)
            serializer = EmrInfoRecordLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EmrInfoRecord', emrinforecord_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EmrInfoRecord':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EmrInfoRecordLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_emrinforecord_tempdata(emrinforecord_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmrInfoRecordTemp.objects.get(code=emrinforecord_id,branch_id=branch_id)
        serializer = EmrInfoRecordTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_emrinforecord_live(emrinforecord_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EmrInfoRecordLive.objects.get(code=emrinforecord_id,branch_id=branch_id)
        serializer = EmrInfoRecordLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EmrInfoRecord(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmrInfoRecordTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EmrInfoRecordTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EmrInfoRecord(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EmrInfoRecordLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EmrInfoRecordTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from clinical_management.models import *
from master.models import *


def create_investigationproceduresub(main_id, investigation_and_procedure, investigation_status, result_status, ot_required):
    """
    Creates a InvestigationProcedureSub instance with the provided data.
        Args:
        main_id, investigation_and_procedure, investigation_status, result_status, ot_required: Keyword arguments for InvestigationProcedureSub fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'main_id': main_id,
			'investigation_and_procedure': investigation_and_procedure,
			'investigation_status': investigation_status,
			'result_status': result_status,
			'ot_required': ot_required,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InvestigationProcedureSubTempSerializer(data=data_create)
        serializer_live=InvestigationProcedureSubLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InvestigationProcedureSub'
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

def update_investigationproceduresub_temp(code,type,main_id=None, investigation_and_procedure=None, investigation_status=None, result_status=None, ot_required=None):
    """
    Updates a InvestigationProcedureSub instance with the provided data.
    
    Args:
        investigationproceduresub_id (int): ID of the InvestigationProcedureSub to update.
        main_id=None, investigation_and_procedure=None, investigation_status=None, result_status=None, ot_required=None: Keyword arguments for InvestigationProcedureSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InvestigationProcedureSub',code):

            existing_instance = InvestigationProcedureSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'main_id': main_id,
			'investigation_and_procedure': investigation_and_procedure,
			'investigation_status': investigation_status,
			'result_status': result_status,
			'ot_required': ot_required,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationProcedureSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationProcedureSub'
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
                data={'main_id': main_id,
			'investigation_and_procedure': investigation_and_procedure,
			'investigation_status': investigation_status,
			'result_status': result_status,
			'ot_required': ot_required,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationProcedureSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationProcedureSub'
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
     
    except  InvestigationProcedureSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_investigationproceduresub(investigationproceduresub_id=None):
    """
    Retrieves and serializes a InvestigationProcedureSub instance by its ID or all instances if ID is None.
    
    Args:
        InvestigationProcedureSub_id (int, optional): ID of the InvestigationProcedureSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if investigationproceduresub_id is not None:
            record = InvestigationProcedureSubTemp.objects.get(pk=investigationproceduresub_id,branch_id=branch_id)
            serializer = InvestigationProcedureSubTempSerializer(record).data
        else:
            obj = InvestigationProcedureSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InvestigationProcedureSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InvestigationProcedureSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InvestigationProcedureSub')
            live_data = InvestigationProcedureSubLiveSerializer(obj, many=True).data
            temp_data = InvestigationProcedureSubTempSerializer(obj_pa, many=True).data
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


def view_investigationproceduresub_single(code):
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

        record = InvestigationProcedureSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InvestigationProcedureSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_investigationproceduresub(investigationproceduresub_id,model_name):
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

        record = InvestigationProcedureSubTemp.objects.get(pk=investigationproceduresub_id,branch_id=branch_id)
        serializer = InvestigationProcedureSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'investigationproceduresub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_investigationproceduresub(investigationproceduresub_id,model_name):
    """
    Deletes a InvestigationProcedureSub instance with the given ID.
    
    Args:
        investigationproceduresub_id (int): ID of the InvestigationProcedureSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InvestigationProcedureSub', investigationproceduresub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, investigationproceduresub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=investigationproceduresub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InvestigationProcedureSubLive.objects.get(pk=investigationproceduresub_id,branch_id=branch_id)
            serializer = InvestigationProcedureSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InvestigationProcedureSub', investigationproceduresub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InvestigationProcedureSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InvestigationProcedureSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_investigationproceduresub_tempdata(investigationproceduresub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationProcedureSubTemp.objects.get(code=investigationproceduresub_id,branch_id=branch_id)
        serializer = InvestigationProcedureSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_investigationproceduresub_live(investigationproceduresub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationProcedureSubLive.objects.get(code=investigationproceduresub_id,branch_id=branch_id)
        serializer = InvestigationProcedureSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InvestigationProcedureSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationProcedureSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InvestigationProcedureSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InvestigationProcedureSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationProcedureSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InvestigationProcedureSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_vitalsign(uhid, visit_id, bill_no, sys_bp, dia_bp, temp, weight, height, bmi, resp_rate, heart_rate, urine_output, blood_sugar_f, blood_sugar_r, spo2, avpu, trauma, mobility, oxygen_supplementation, comments, gcs):
    """
    Creates a VitalSign instance with the provided data.
        Args:
        uhid, visit_no, bill_no, sys_bp, dia_bp, temp, weight, height, bmi, resp_rate, heart_rate, urine_output, blood_sugar_f, blood_sugar_r, spo2, avpu, trauma, mobility, oxygen_supplementation, comments, gcs: Keyword arguments for VitalSign fields.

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
			'visit_id': visit_id,
			'bill_no': bill_no,
			'sys_bp': sys_bp,
			'dia_bp': dia_bp,
			'temp': temp,
			'weight': weight,
			'height': height,
			'bmi': bmi,
			'resp_rate': resp_rate,
			'heart_rate': heart_rate,
			'urine_output': urine_output,
			'blood_sugar_f': blood_sugar_f,
			'blood_sugar_r': blood_sugar_r,
			'spo2': spo2,
			'avpu': avpu,
			'trauma': trauma,
			'mobility': mobility,
			'oxygen_supplementation': oxygen_supplementation,
			'comments': comments,
			'gcs': gcs,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = VitalSignTempSerializer(data=data_create)
        serializer_live=VitalSignLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='VitalSign'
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

def update_vitalsign_temp(code,type,uhid=None, visit_id=None, bill_no=None, sys_bp=None, dia_bp=None, temp=None, weight=None, height=None, bmi=None, resp_rate=None, heart_rate=None, urine_output=None, blood_sugar_f=None, blood_sugar_r=None, spo2=None, avpu=None, trauma=None, mobility=None, oxygen_supplementation=None, comments=None, gcs=None):
    """
    Updates a VitalSign instance with the provided data.
    
    Args:
        vitalsign_id (int): ID of the VitalSign to update.
        uhid=None, visit_no=None, bill_no=None, sys_bp=None, dia_bp=None, temp=None, weight=None, height=None, bmi=None, resp_rate=None, heart_rate=None, urine_output=None, blood_sugar_f=None, blood_sugar_r=None, spo2=None, avpu=None, trauma=None, mobility=None, oxygen_supplementation=None, comments=None, gcs=None: Keyword arguments for VitalSign fields to update.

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

        if  is_have_permission(request,APP_NAME, 'VitalSign',code):

            existing_instance = VitalSignTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'bill_no': bill_no,
			'sys_bp': sys_bp,
			'dia_bp': dia_bp,
			'temp': temp,
			'weight': weight,
			'height': height,
			'bmi': bmi,
			'resp_rate': resp_rate,
			'heart_rate': heart_rate,
			'urine_output': urine_output,
			'blood_sugar_f': blood_sugar_f,
			'blood_sugar_r': blood_sugar_r,
			'spo2': spo2,
			'avpu': avpu,
			'trauma': trauma,
			'mobility': mobility,
			'oxygen_supplementation': oxygen_supplementation,
			'comments': comments,
			'gcs': gcs,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = VitalSignTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='VitalSign'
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
			'visit_id': visit_id,
			'bill_no': bill_no,
			'sys_bp': sys_bp,
			'dia_bp': dia_bp,
			'temp': temp,
			'weight': weight,
			'height': height,
			'bmi': bmi,
			'resp_rate': resp_rate,
			'heart_rate': heart_rate,
			'urine_output': urine_output,
			'blood_sugar_f': blood_sugar_f,
			'blood_sugar_r': blood_sugar_r,
			'spo2': spo2,
			'avpu': avpu,
			'trauma': trauma,
			'mobility': mobility,
			'oxygen_supplementation': oxygen_supplementation,
			'comments': comments,
			'gcs': gcs,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = VitalSignTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='VitalSign'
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
     
    except  VitalSignTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_vitalsign(vitalsign_id=None):
    """
    Retrieves and serializes a VitalSign instance by its ID or all instances if ID is None.
    
    Args:
        VitalSign_id (int, optional): ID of the VitalSign to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if vitalsign_id is not None:
            record = VitalSignTemp.objects.get(pk=vitalsign_id,branch_id=branch_id)
            serializer = VitalSignTempSerializer(record).data
        else:
            obj = VitalSignLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='VitalSign')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'VitalSign').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'VitalSign')
            live_data = VitalSignLiveSerializer(obj, many=True).data
            temp_data = VitalSignTempSerializer(obj_pa, many=True).data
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


def view_vitalsign_single(code):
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

        record = VitalSignLive.objects.get(pk=code,branch_id=branch_id)
        serializer = VitalSignLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_vitalsign(vitalsign_id,model_name):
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

        record = VitalSignTemp.objects.get(pk=vitalsign_id,branch_id=branch_id)
        serializer = VitalSignTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'vitalsign':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_vitalsign(vitalsign_id,model_name):
    """
    Deletes a VitalSign instance with the given ID.
    
    Args:
        vitalsign_id (int): ID of the VitalSign to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'VitalSign', vitalsign_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, vitalsign_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=vitalsign_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = VitalSignLive.objects.get(pk=vitalsign_id,branch_id=branch_id)
            serializer = VitalSignLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'VitalSign', vitalsign_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'VitalSign':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except VitalSignLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_vitalsign_tempdata(vitalsign_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = VitalSignTemp.objects.get(code=vitalsign_id,branch_id=branch_id)
        serializer = VitalSignTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_vitalsign_live(vitalsign_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = VitalSignLive.objects.get(code=vitalsign_id,branch_id=branch_id)
        serializer = VitalSignLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_VitalSign(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=VitalSignTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except VitalSignTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_VitalSign(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=VitalSignLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except VitalSignTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from clinical_management.models import *
from master.models import *


def create_premedicinesub(main_id, medicine, dosage, frequency, no_of_days, food_relations, route, instruction, prescribe_start_date, prescribe_end_date, prescribed_date, pre_medidcine_sub_status, medichine_status):
    """
    Creates a PreMedicineSub instance with the provided data.
        Args:
        main_id, medicine, dosage, frequency, no_of_days, food_relations, route, instruction, prescribe_start_date, prescribe_end_date, prescribed_date, pre_medidcine_sub_status, medichine_status: Keyword arguments for PreMedicineSub fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'main_id': main_id,
			'medicine': medicine,
			'dosage': dosage,
			'frequency': frequency,
			'no_of_days': no_of_days,
			'food_relations': food_relations,
			'route': route,
			'instruction': instruction,
			'prescribe_start_date': prescribe_start_date,
			'prescribe_end_date': prescribe_end_date,
			'prescribed_date': prescribed_date,
			'pre_medidcine_sub_status': pre_medidcine_sub_status,
			'medichine_status': medichine_status,}
        
        print('datalllll',data)
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PreMedicineSubTempSerializer(data=data_create)
        serializer_live=PreMedicineSubLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PreMedicineSub'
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

def update_premedicinesub_temp(code,type,main_id=None, medicine=None, dosage=None, frequency=None, no_of_days=None, food_relations=None, route=None, instruction=None, prescribe_start_date=None, prescribe_end_date=None, prescribed_date=None, pre_medidcine_sub_status=None, medichine_status=None):
    """
    Updates a PreMedicineSub instance with the provided data.
    
    Args:
        premedicinesub_id (int): ID of the PreMedicineSub to update.
        main_id=None, medicine=None, dosage=None, frequency=None, no_of_days=None, food_relations=None, route=None, instruction=None, prescribe_start_date=None, prescribe_end_date=None, prescribed_date=None, pre_medidcine_sub_status=None, medichine_status=None: Keyword arguments for PreMedicineSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PreMedicineSub',code):

            existing_instance = PreMedicineSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'main_id': main_id,
			'medicine': medicine,
			'dosage': dosage,
			'frequency': frequency,
			'no_of_days': no_of_days,
			'food_relations': food_relations,
			'route': route,
			'instruction': instruction,
			'prescribe_start_date': prescribe_start_date,
			'prescribe_end_date': prescribe_end_date,
			'prescribed_date': prescribed_date,
			'pre_medidcine_sub_status': pre_medidcine_sub_status,
			'medichine_status': medichine_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreMedicineSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreMedicineSub'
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
                data={'main_id': main_id,
			'medicine': medicine,
			'dosage': dosage,
			'frequency': frequency,
			'no_of_days': no_of_days,
			'food_relations': food_relations,
			'route': route,
			'instruction': instruction,
			'prescribe_start_date': prescribe_start_date,
			'prescribe_end_date': prescribe_end_date,
			'prescribed_date': prescribed_date,
			'pre_medidcine_sub_status': pre_medidcine_sub_status,
			'medichine_status': medichine_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreMedicineSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreMedicineSub'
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
     
    except  PreMedicineSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_premedicinesub(premedicinesub_id=None):
    """
    Retrieves and serializes a PreMedicineSub instance by its ID or all instances if ID is None.
    
    Args:
        PreMedicineSub_id (int, optional): ID of the PreMedicineSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if premedicinesub_id is not None:
            record = PreMedicineSubTemp.objects.get(pk=premedicinesub_id,branch_id=branch_id)
            serializer = PreMedicineSubTempSerializer(record).data
        else:
            obj = PreMedicineSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PreMedicineSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PreMedicineSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PreMedicineSub')
            live_data = PreMedicineSubLiveSerializer(obj, many=True).data
            temp_data = PreMedicineSubTempSerializer(obj_pa, many=True).data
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


def view_premedicinesub_single(code):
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

        record = PreMedicineSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PreMedicineSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_premedicinesub(premedicinesub_id,model_name):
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

        record = PreMedicineSubTemp.objects.get(pk=premedicinesub_id,branch_id=branch_id)
        serializer = PreMedicineSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'premedicinesub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_premedicinesub(premedicinesub_id,model_name):
    """
    Deletes a PreMedicineSub instance with the given ID.
    
    Args:
        premedicinesub_id (int): ID of the PreMedicineSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreMedicineSub', premedicinesub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, premedicinesub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=premedicinesub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PreMedicineSubLive.objects.get(pk=premedicinesub_id,branch_id=branch_id)
            serializer = PreMedicineSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PreMedicineSub', premedicinesub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PreMedicineSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PreMedicineSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_premedicinesub_tempdata(premedicinesub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreMedicineSubTemp.objects.get(code=premedicinesub_id,branch_id=branch_id)
        serializer = PreMedicineSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_premedicinesub_live(premedicinesub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreMedicineSubLive.objects.get(code=premedicinesub_id,branch_id=branch_id)
        serializer = PreMedicineSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PreMedicineSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreMedicineSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PreMedicineSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PreMedicineSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreMedicineSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PreMedicineSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




