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


def create_bedmastermain(wing_name, floor_name, room_number, bed_no, ward_type, ward_category, bed_location, status, description):
    """
    Creates a BedMasterMain instance with the provided data.
        Args:
        wing_name, floor_name, room_number, bed_no, ward_type, ward_category, bed_location, status, description: Keyword arguments for BedMasterMain fields.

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
			'bed_no': bed_no,
			'ward_type': ward_type,
			'ward_category': ward_category,
			'bed_location': bed_location,
			'status': status,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = BedMasterMainTempSerializer(data=data_create)
        serializer_live=BedMasterMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='BedMasterMain'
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

def update_bedmastermain_temp(code,type,wing_name=None, floor_name=None, room_number=None, bed_no=None, ward_type=None, ward_category=None, bed_location=None, status=None, description=None):
    """
    Updates a BedMasterMain instance with the provided data.
    
    Args:
        bedmastermain_id (int): ID of the BedMasterMain to update.
        wing_name=None, floor_name=None, room_number=None, bed_no=None, ward_type=None, ward_category=None, bed_location=None, status=None, description=None: Keyword arguments for BedMasterMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'BedMasterMain',code):

            existing_instance = BedMasterMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'wing_name': wing_name,
			'floor_name': floor_name,
			'room_number': room_number,
			'bed_no': bed_no,
			'ward_type': ward_type,
			'ward_category': ward_category,
			'bed_location': bed_location,
			'status': status,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BedMasterMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BedMasterMain'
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
			'bed_no': bed_no,
			'ward_type': ward_type,
			'ward_category': ward_category,
			'bed_location': bed_location,
			'status': status,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BedMasterMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BedMasterMain'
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
     
    except  BedMasterMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_bedmastermain(bedmastermain_id=None):
    """
    Retrieves and serializes a BedMasterMain instance by its ID or all instances if ID is None.
    
    Args:
        BedMasterMain_id (int, optional): ID of the BedMasterMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if bedmastermain_id is not None:
            record = BedMasterMainTemp.objects.get(pk=bedmastermain_id,branch_id=branch_id)
            serializer = BedMasterMainTempSerializer(record).data
        else:
            obj = BedMasterMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='BedMasterMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'BedMasterMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'BedMasterMain')
            live_data = BedMasterMainLiveSerializer(obj, many=True).data
            temp_data = BedMasterMainTempSerializer(obj_pa, many=True).data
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


def view_bedmastermain_single(code):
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

        record = BedMasterMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = BedMasterMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bedmastermain(bedmastermain_id,model_name):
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

        record = BedMasterMainTemp.objects.get(pk=bedmastermain_id,branch_id=branch_id)
        serializer = BedMasterMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'bedmastermain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_bedmastermain(bedmastermain_id,model_name):
    """
    Deletes a BedMasterMain instance with the given ID.
    
    Args:
        bedmastermain_id (int): ID of the BedMasterMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'BedMasterMain', bedmastermain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, bedmastermain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=bedmastermain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = BedMasterMainLive.objects.get(pk=bedmastermain_id,branch_id=branch_id)
            serializer = BedMasterMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'BedMasterMain', bedmastermain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'BedMasterMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except BedMasterMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bedmastermain_tempdata(bedmastermain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BedMasterMainTemp.objects.get(code=bedmastermain_id,branch_id=branch_id)
        serializer = BedMasterMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_bedmastermain_live(bedmastermain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BedMasterMainLive.objects.get(code=bedmastermain_id,branch_id=branch_id)
        serializer = BedMasterMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_BedMasterMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BedMasterMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except BedMasterMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BedMasterMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BedMasterMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except BedMasterMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_bedallotments(bed_id, room_nos, bed_nos):
    """
    Creates a BedAllotments instance with the provided data.
        Args:
        bed_id, room_nos, bed_nos: Keyword arguments for BedAllotments fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'bed_id': bed_id,
			'room_nos': room_nos,
			'bed_nos': bed_nos,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = BedAllotmentsTempSerializer(data=data_create)
        serializer_live=BedAllotmentsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='BedAllotments'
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

def update_bedallotments_temp(code,type,bed_id=None, room_nos=None, bed_nos=None):
    """
    Updates a BedAllotments instance with the provided data.
    
    Args:
        bedallotments_id (int): ID of the BedAllotments to update.
        bed_id=None, room_nos=None, bed_nos=None: Keyword arguments for BedAllotments fields to update.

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

        if  is_have_permission(request,APP_NAME, 'BedAllotments',code):

            existing_instance = BedAllotmentsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'bed_id': bed_id,
			'room_nos': room_nos,
			'bed_nos': bed_nos,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BedAllotmentsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BedAllotments'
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
                data={'bed_id': bed_id,
			'room_nos': room_nos,
			'bed_nos': bed_nos,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BedAllotmentsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BedAllotments'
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
     
    except  BedAllotmentsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_bedallotments(bedallotments_id=None):
    """
    Retrieves and serializes a BedAllotments instance by its ID or all instances if ID is None.
    
    Args:
        BedAllotments_id (int, optional): ID of the BedAllotments to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if bedallotments_id is not None:
            record = BedAllotmentsTemp.objects.get(pk=bedallotments_id,branch_id=branch_id)
            serializer = BedAllotmentsTempSerializer(record).data
        else:
            obj = BedAllotmentsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='BedAllotments')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'BedAllotments').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'BedAllotments')
            live_data = BedAllotmentsLiveSerializer(obj, many=True).data
            temp_data = BedAllotmentsTempSerializer(obj_pa, many=True).data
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


def view_bedallotments_single(code):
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

        record = BedAllotmentsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = BedAllotmentsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bedallotments(bedallotments_id,model_name):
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

        record = BedAllotmentsTemp.objects.get(pk=bedallotments_id,branch_id=branch_id)
        serializer = BedAllotmentsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'bedallotments':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_bedallotments(bedallotments_id,model_name):
    """
    Deletes a BedAllotments instance with the given ID.
    
    Args:
        bedallotments_id (int): ID of the BedAllotments to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'BedAllotments', bedallotments_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, bedallotments_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=bedallotments_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = BedAllotmentsLive.objects.get(pk=bedallotments_id,branch_id=branch_id)
            serializer = BedAllotmentsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'BedAllotments', bedallotments_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'BedAllotments':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except BedAllotmentsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bedallotments_tempdata(bedallotments_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BedAllotmentsTemp.objects.get(code=bedallotments_id,branch_id=branch_id)
        serializer = BedAllotmentsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_bedallotments_live(bedallotments_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BedAllotmentsLive.objects.get(code=bedallotments_id,branch_id=branch_id)
        serializer = BedAllotmentsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_BedAllotments(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BedAllotmentsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except BedAllotmentsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BedAllotments(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BedAllotmentsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except BedAllotmentsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from master.models import *


def create_admissionwardcategory(ward_type, ward_category, description):
    """
    Creates a AdmissionWardCategory instance with the provided data.
        Args:
        ward_type, ward_category, description: Keyword arguments for AdmissionWardCategory fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'ward_type': ward_type,
			'ward_category': ward_category,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AdmissionWardCategoryTempSerializer(data=data_create)
        serializer_live=AdmissionWardCategoryLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AdmissionWardCategory'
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

def update_admissionwardcategory_temp(code,type,ward_type=None, ward_category=None, description=None):
    """
    Updates a AdmissionWardCategory instance with the provided data.
    
    Args:
        admissionwardcategory_id (int): ID of the AdmissionWardCategory to update.
        ward_type=None, ward_category=None, description=None: Keyword arguments for AdmissionWardCategory fields to update.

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

        if  is_have_permission(request,APP_NAME, 'AdmissionWardCategory',code):

            existing_instance = AdmissionWardCategoryTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'ward_type': ward_type,
			'ward_category': ward_category,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmissionWardCategoryTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmissionWardCategory'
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
                data={'ward_type': ward_type,
			'ward_category': ward_category,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmissionWardCategoryTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmissionWardCategory'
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
     
    except  AdmissionWardCategoryTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_admissionwardcategory(admissionwardcategory_id=None):
    """
    Retrieves and serializes a AdmissionWardCategory instance by its ID or all instances if ID is None.
    
    Args:
        AdmissionWardCategory_id (int, optional): ID of the AdmissionWardCategory to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if admissionwardcategory_id is not None:
            record = AdmissionWardCategoryTemp.objects.get(pk=admissionwardcategory_id,branch_id=branch_id)
            serializer = AdmissionWardCategoryTempSerializer(record).data
        else:
            obj = AdmissionWardCategoryLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AdmissionWardCategory')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AdmissionWardCategory').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AdmissionWardCategory')
            live_data = AdmissionWardCategoryLiveSerializer(obj, many=True).data
            temp_data = AdmissionWardCategoryTempSerializer(obj_pa, many=True).data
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


def view_admissionwardcategory_single(code):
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

        record = AdmissionWardCategoryLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AdmissionWardCategoryLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_admissionwardcategory(admissionwardcategory_id,model_name):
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

        record = AdmissionWardCategoryTemp.objects.get(pk=admissionwardcategory_id,branch_id=branch_id)
        serializer = AdmissionWardCategoryTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'admissionwardcategory':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_admissionwardcategory(admissionwardcategory_id,model_name):
    """
    Deletes a AdmissionWardCategory instance with the given ID.
    
    Args:
        admissionwardcategory_id (int): ID of the AdmissionWardCategory to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AdmissionWardCategory', admissionwardcategory_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, admissionwardcategory_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=admissionwardcategory_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AdmissionWardCategoryLive.objects.get(pk=admissionwardcategory_id,branch_id=branch_id)
            serializer = AdmissionWardCategoryLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AdmissionWardCategory', admissionwardcategory_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AdmissionWardCategory':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AdmissionWardCategoryLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_admissionwardcategory_tempdata(admissionwardcategory_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmissionWardCategoryTemp.objects.get(code=admissionwardcategory_id,branch_id=branch_id)
        serializer = AdmissionWardCategoryTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_admissionwardcategory_live(admissionwardcategory_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmissionWardCategoryLive.objects.get(code=admissionwardcategory_id,branch_id=branch_id)
        serializer = AdmissionWardCategoryLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AdmissionWardCategory(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmissionWardCategoryTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AdmissionWardCategoryTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AdmissionWardCategory(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmissionWardCategoryLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AdmissionWardCategoryTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *
from in_patient.models import *


def create_admissioninfos(uhid, admission_type, req_ward_type, req_ward_cate, infected, mlc, mlc_no, primary_doctor, department, secondary_doctor, ref_hospital, admission_charge, schedule_id, bed_no, status, discharge_date, co_pay, co_pay_patient, tariff_name, insurance_name, package):
    """
    Creates a AdmissionInfos instance with the provided data.
        Args:
        uhid, admission_id, admission_type, req_ward_type, req_ward_cate, infected, mlc, mlc_no, primary_doctor, department, secondary_doctor, ref_hospital, admission_charge, schedule_id, bed_no, status, discharge_date, co_pay, co_pay_patient, tariff_name, insurance_name, package: Keyword arguments for AdmissionInfos fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        from datetime import datetime
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        admission_date_time = datetime.now()


        admission_id=generate_unique_id('AdmissionInfos')

        data={'uhid': uhid,
			'admission_id': admission_id,
            'admission_datetime': admission_date_time,
			'admission_type': admission_type,
			'req_ward_type': req_ward_type,
			'req_ward_cate': req_ward_cate,
			'infected': infected,
			'mlc': mlc,
			'mlc_no': mlc_no,
			'primary_doctor': primary_doctor,
			'department': department,
			'secondary_doctor': secondary_doctor,
			'ref_hospital': ref_hospital,
			'admission_charge': admission_charge,
			'schedule_id': schedule_id,
			'bed_no': bed_no,
			'status': status,
			'discharge_date': discharge_date,
			'co_pay': co_pay,
			'co_pay_patient': co_pay_patient,
			'tariff_name': tariff_name,
			'insurance_name': insurance_name,
			'package': package,}
        print('data88754392',data)
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with fthe data
        serializer_temp = AdmissionInfosTempSerializer(data=data_create)
        print('serializer_tempvenna',serializer_temp)
        serializer_live=AdmissionInfosLiveSerializer(data=data)
        print('serializer_livemavanea',serializer_live)
        print('serializer_temp',serializer_temp.is_valid())
        print('serializer_live',serializer_live.is_valid())
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            print('temp_instanceok',temp_instance)
            type=temp_instance.temp_record_type

            model_name='AdmissionInfos'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            
            if user_ids_resp is None:
                uhid=temp_instance.uhid
                a = AdmissionInfosLive.objects.filter(uhid_id=uhid,branch_id=branch_id)
                serializer = AdmissionInfosLiveSerializer(a,many=True).data
                return success(serializer)
     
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

def update_admissioninfos_temp(code,type,uhid=None, admission_id=None,admission_datetime=None, admission_type=None, req_ward_type=None, req_ward_cate=None, infected=None, mlc=None, mlc_no=None, primary_doctor=None, department=None, secondary_doctor=None, ref_hospital=None, admission_charge=None, schedule_id=None, bed_no=None, status=None, discharge_date=None, co_pay=None, co_pay_patient=None, tariff_name=None, insurance_name=None, package=None):
    """
    Updates a AdmissionInfos instance with the provided data.
    
    Args:
        admissioninfos_id (int): ID of the AdmissionInfos to update.
        uhid=None, admission_id=None, admission_type=None, req_ward_type=None, req_ward_cate=None, infected=None, mlc=None, mlc_no=None, primary_doctor=None, department=None, secondary_doctor=None, ref_hospital=None, admission_charge=None, schedule_id=None, bed_no=None, status=None, discharge_date=None, co_pay=None, co_pay_patient=None, tariff_name=None, insurance_name=None, package=None: Keyword arguments for AdmissionInfos fields to update.

    Returns:
        dict: Success or error message.
    """
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        admission_date_time = datetime.now()
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AdmissionInfos',code):

            existing_instance = AdmissionInfosTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
            'admission_datetime':admission_date_time,
			'admission_id': admission_id,
			'admission_type': admission_type,
			'req_ward_type': req_ward_type,
			'req_ward_cate': req_ward_cate,
			'infected': infected,
			'mlc': mlc,
			'mlc_no': mlc_no,
			'primary_doctor': primary_doctor,
			'department': department,
			'secondary_doctor': secondary_doctor,
			'ref_hospital': ref_hospital,
			'admission_charge': admission_charge,
			'schedule_id': schedule_id,
			'bed_no': bed_no,
			'status': status,
			'discharge_date': discharge_date,
			'co_pay': co_pay,
			'co_pay_patient': co_pay_patient,
			'tariff_name': tariff_name,
			'insurance_name': insurance_name,
			'package': package,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmissionInfosTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmissionInfos'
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
            'admission_datetime': admission_date_time,
			'admission_type': admission_type,
			'req_ward_type': req_ward_type,
			'req_ward_cate': req_ward_cate,
			'infected': infected,
			'mlc': mlc,
			'mlc_no': mlc_no,
			'primary_doctor': primary_doctor,
			'department': department,
			'secondary_doctor': secondary_doctor,
			'ref_hospital': ref_hospital,
			'admission_charge': admission_charge,
			'schedule_id': schedule_id,
			'bed_no': bed_no,
			'status': status,
			'discharge_date': discharge_date,
			'co_pay': co_pay,
			'co_pay_patient': co_pay_patient,
			'tariff_name': tariff_name,
			'insurance_name': insurance_name,
			'package': package,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmissionInfosTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmissionInfos'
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
     
    except  AdmissionInfosTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_admissioninfos(admissioninfos_id=None,req_ward_type=None, req_ward_cate=None):
    """
    Retrieves and serializes a AdmissionInfos instance by its ID or all instances if ID is None.
    
    Args:
        AdmissionInfos_id (int, optional): ID of the AdmissionInfos to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        
        
        branch_id=request.user.branch.id
        print("req_ward_cate",req_ward_cate)
        print("req_ward_type",req_ward_type)

        if admissioninfos_id is not None:
            record = AdmissionInfosTemp.objects.get(pk=admissioninfos_id,branch_id=branch_id)
            print('recorduuuuuuuuuuuuu',record)
            serializer = AdmissionInfosTempSerializer(record).data

        

        else:
            obj = AdmissionInfosLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            print('objuuuuuuuuuuuuuuu',obj)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AdmissionInfos')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AdmissionInfos').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AdmissionInfos')
            live_data = AdmissionInfosLiveSerializer(obj, many=True).data
            temp_data = AdmissionInfosTempSerializer(obj_pa, many=True).data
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


def view_admissioninfos_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    print('code 1111111=======================>,',code)
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmissionInfosLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AdmissionInfosLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_admissioninfos(admissioninfos_id,model_name):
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

        record = AdmissionInfosTemp.objects.get(pk=admissioninfos_id,branch_id=branch_id)
        serializer = AdmissionInfosTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'admissioninfos':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_admissioninfos(admissioninfos_id,model_name):
    """
    Deletes a AdmissionInfos instance with the given ID.
    
    Args:
        admissioninfos_id (int): ID of the AdmissionInfos to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AdmissionInfos', admissioninfos_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, admissioninfos_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=admissioninfos_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AdmissionInfosLive.objects.get(pk=admissioninfos_id,branch_id=branch_id)
            serializer = AdmissionInfosLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AdmissionInfos', admissioninfos_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AdmissionInfos':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AdmissionInfosLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_admissioninfos_tempdata(admissioninfos_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmissionInfosTemp.objects.get(code=admissioninfos_id,branch_id=branch_id)
        serializer = AdmissionInfosTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_admissioninfos_live(admissioninfos_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmissionInfosLive.objects.get(code=admissioninfos_id,branch_id=branch_id)
        serializer = AdmissionInfosLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AdmissionInfos(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmissionInfosTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AdmissionInfosTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AdmissionInfos(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmissionInfosLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AdmissionInfosTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *


def create_admissionstatus(uhid, admission_id, status, schedule_id, desc):
    """
    Creates a AdmissionStatus instance with the provided data.
        Args:
        uhid, admission_id, status, schedule_id, desc: Keyword arguments for AdmissionStatus fields.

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
			'status': status,
			'schedule_id': schedule_id,
			'desc': desc,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AdmissionStatusTempSerializer(data=data_create)
        serializer_live=AdmissionStatusLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AdmissionStatus'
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

def update_admissionstatus_temp(code,type,uhid=None, admission_id=None, status=None, schedule_id=None, desc=None):
    """
    Updates a AdmissionStatus instance with the provided data.
    
    Args:
        admissionstatus_id (int): ID of the AdmissionStatus to update.
        uhid=None, admission_id=None, status=None, schedule_id=None, desc=None: Keyword arguments for AdmissionStatus fields to update.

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

        if  is_have_permission(request,APP_NAME, 'AdmissionStatus',code):

            existing_instance = AdmissionStatusTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'status': status,
			'schedule_id': schedule_id,
			'desc': desc,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmissionStatusTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmissionStatus'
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
			'status': status,
			'schedule_id': schedule_id,
			'desc': desc,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AdmissionStatusTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AdmissionStatus'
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
     
    except  AdmissionStatusTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_admissionstatus(admissionstatus_id=None):
    """
    Retrieves and serializes a AdmissionStatus instance by its ID or all instances if ID is None.
    
    Args:
        AdmissionStatus_id (int, optional): ID of the AdmissionStatus to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if admissionstatus_id is not None:
            record = AdmissionStatusTemp.objects.get(pk=admissionstatus_id,branch_id=branch_id)
            serializer = AdmissionStatusTempSerializer(record).data
        else:
            obj = AdmissionStatusLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AdmissionStatus')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AdmissionStatus').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AdmissionStatus')
            live_data = AdmissionStatusLiveSerializer(obj, many=True).data
            temp_data = AdmissionStatusTempSerializer(obj_pa, many=True).data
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


def view_admissionstatus_single(code):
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

        record = AdmissionStatusLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AdmissionStatusLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_admissionstatus(admissionstatus_id,model_name):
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

        record = AdmissionStatusTemp.objects.get(pk=admissionstatus_id,branch_id=branch_id)
        serializer = AdmissionStatusTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'admissionstatus':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_admissionstatus(admissionstatus_id,model_name):
    """
    Deletes a AdmissionStatus instance with the given ID.
    
    Args:
        admissionstatus_id (int): ID of the AdmissionStatus to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AdmissionStatus', admissionstatus_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, admissionstatus_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=admissionstatus_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AdmissionStatusLive.objects.get(pk=admissionstatus_id,branch_id=branch_id)
            serializer = AdmissionStatusLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AdmissionStatus', admissionstatus_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AdmissionStatus':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AdmissionStatusLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_admissionstatus_tempdata(admissionstatus_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmissionStatusTemp.objects.get(code=admissionstatus_id,branch_id=branch_id)
        serializer = AdmissionStatusTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_admissionstatus_live(admissionstatus_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AdmissionStatusLive.objects.get(code=admissionstatus_id,branch_id=branch_id)
        serializer = AdmissionStatusLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AdmissionStatus(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmissionStatusTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AdmissionStatusTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AdmissionStatus(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AdmissionStatusLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AdmissionStatusTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_bedtransfer(uhid, admission_id, from_ward_type, from_ward_cat, from_bed_no, to_ward_type, to_ward_cat, to_bed_no):
    """
    Creates a BedTransfer instance with the provided data.
        Args:
        uhid, admission_id, bed_transfer_id, from_ward_type, from_ward_cat, from_bed_no, to_ward_type, to_ward_cat, to_bed_no: Keyword arguments for BedTransfer fields.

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
			
			'from_ward_type': from_ward_type,
			'from_ward_cat': from_ward_cat,
			'from_bed_no': from_bed_no,
			'to_ward_type': to_ward_type,
			'to_ward_cat': to_ward_cat,
			'to_bed_no': to_bed_no,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = BedTransferTempSerializer(data=data_create)
        serializer_live=BedTransferLiveSerializer(data=data)
        
        # Validate and save the serializer data
        print('serializer_live...............',serializer_live)
        print('serializer_temp////////////',serializer_temp)
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            print('serializer_live...............',serializer_live.is_valid())
            print('serializer_temp////////////',serializer_temp.is_valid())
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='BedTransfer'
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

def update_bedtransfer_temp(code,type,uhid=None, admission_id=None, bed_transfer_id=None, from_ward_type=None, from_ward_cat=None, from_bed_no=None, to_ward_type=None, to_ward_cat=None, to_bed_no=None):
    """
    Updates a BedTransfer instance with the provided data.
    
    Args:
        bedtransfer_id (int): ID of the BedTransfer to update.
        uhid=None, admission_id=None, bed_transfer_id=None, from_ward_type=None, from_ward_cat=None, from_bed_no=None, to_ward_type=None, to_ward_cat=None, to_bed_no=None: Keyword arguments for BedTransfer fields to update.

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

        if  is_have_permission(request,APP_NAME, 'BedTransfer',code):

            existing_instance = BedTransferTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'bed_transfer_id': bed_transfer_id,
			'from_ward_type': from_ward_type,
			'from_ward_cat': from_ward_cat,
			'from_bed_no': from_bed_no,
			'to_ward_type': to_ward_type,
			'to_ward_cat': to_ward_cat,
			'to_bed_no': to_bed_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BedTransferTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BedTransfer'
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
			'bed_transfer_id': bed_transfer_id,
			'from_ward_type': from_ward_type,
			'from_ward_cat': from_ward_cat,
			'from_bed_no': from_bed_no,
			'to_ward_type': to_ward_type,
			'to_ward_cat': to_ward_cat,
			'to_bed_no': to_bed_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BedTransferTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BedTransfer'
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
     
    except  BedTransferTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_bedtransfer(bedtransfer_id=None):
    """
    Retrieves and serializes a BedTransfer instance by its ID or all instances if ID is None.
    
    Args:
        BedTransfer_id (int, optional): ID of the BedTransfer to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if bedtransfer_id is not None:
            record = BedTransferTemp.objects.get(pk=bedtransfer_id,branch_id=branch_id)
            print('recorddddddddddddddd=========================>',record)
            serializer = BedTransferTempSerializer(record).data
        else:
            obj = BedTransferLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            print('obj=777777777777=======>',obj)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='BedTransfer')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'BedTransfer').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'BedTransfer')
            live_data = BedTransferLiveSerializer(obj, many=True).data
            temp_data = BedTransferTempSerializer(obj_pa, many=True).data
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


def view_bedtransfer_single(code=None,uhid_code=None, admission_id_code=None):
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

        if uhid_code and admission_id_code:
            record = BedTransferLive.objects.filter(uhid=uhid_code,admission_id=admission_id_code,is_deactivate=False,branch_id=branch_id)
            serializer = BedTransferLiveSerializer(record,many=True).data

        else:
            record = BedTransferLive.objects.get(pk=code,branch_id=branch_id)
            print('reco33333',record)
            serializer = BedTransferLiveSerializer(record).data


        
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bedtransfer(bedtransfer_id,model_name):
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

        record = BedTransferTemp.objects.get(pk=bedtransfer_id,branch_id=branch_id)
        serializer = BedTransferTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'bedtransfer':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_bedtransfer(bedtransfer_id,model_name):
    """
    Deletes a BedTransfer instance with the given ID.
    
    Args:
        bedtransfer_id (int): ID of the BedTransfer to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'BedTransfer', bedtransfer_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, bedtransfer_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=bedtransfer_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = BedTransferLive.objects.get(pk=bedtransfer_id,branch_id=branch_id)
            serializer = BedTransferLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'BedTransfer', bedtransfer_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'BedTransfer':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except BedTransferLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bedtransfer_tempdata(bedtransfer_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BedTransferTemp.objects.get(code=bedtransfer_id,branch_id=branch_id)
        serializer = BedTransferTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_bedtransfer_live(bedtransfer_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BedTransferLive.objects.get(code=bedtransfer_id,branch_id=branch_id)
        serializer = BedTransferLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_BedTransfer(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BedTransferTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except BedTransferTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BedTransfer(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BedTransferLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except BedTransferTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_consultationmain(uhid, admission_id, consultation_id, service_name, service_charge, qty, cons_date, requisition_id):
    """
    Creates a ConsultationMain instance with the provided data.
        Args:
        uhid, admission_id, consultation_id, service_name, service_charge, qty, cons_date, requisition_id: Keyword arguments for ConsultationMain fields.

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
			'consultation_id': consultation_id,
			'service_name': service_name,
			'service_charge': service_charge,
			'qty': qty,
			'cons_date': cons_date,
			'requisition_id': requisition_id,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ConsultationMainTempSerializer(data=data_create)
        serializer_live=ConsultationMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ConsultationMain'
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

def update_consultationmain_temp(code,type,uhid=None, admission_id=None, consultation_id=None, service_name=None, service_charge=None, qty=None, cons_date=None, requisition_id=None):
    """
    Updates a ConsultationMain instance with the provided data.
    
    Args:
        consultationmain_id (int): ID of the ConsultationMain to update.
        uhid=None, admission_id=None, consultation_id=None, service_name=None, service_charge=None, qty=None, cons_date=None, requisition_id=None: Keyword arguments for ConsultationMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ConsultationMain',code):

            existing_instance = ConsultationMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'consultation_id': consultation_id,
			'service_name': service_name,
			'service_charge': service_charge,
			'qty': qty,
			'cons_date': cons_date,
			'requisition_id': requisition_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsultationMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsultationMain'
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
			'consultation_id': consultation_id,
			'service_name': service_name,
			'service_charge': service_charge,
			'qty': qty,
			'cons_date': cons_date,
			'requisition_id': requisition_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsultationMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsultationMain'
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
     
    except  ConsultationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_consultationmain(consultationmain_id=None):
    """
    Retrieves and serializes a ConsultationMain instance by its ID or all instances if ID is None.
    
    Args:
        ConsultationMain_id (int, optional): ID of the ConsultationMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if consultationmain_id is not None:
            record = ConsultationMainTemp.objects.get(pk=consultationmain_id,branch_id=branch_id)
            serializer = ConsultationMainTempSerializer(record).data
        else:
            obj = ConsultationMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ConsultationMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ConsultationMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ConsultationMain')
            live_data = ConsultationMainLiveSerializer(obj, many=True).data
            temp_data = ConsultationMainTempSerializer(obj_pa, many=True).data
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


def view_consultationmain_single(code):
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

        record = ConsultationMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ConsultationMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_consultationmain(consultationmain_id,model_name):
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

        record = ConsultationMainTemp.objects.get(pk=consultationmain_id,branch_id=branch_id)
        serializer = ConsultationMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'consultationmain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_consultationmain(consultationmain_id,model_name):
    """
    Deletes a ConsultationMain instance with the given ID.
    
    Args:
        consultationmain_id (int): ID of the ConsultationMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ConsultationMain', consultationmain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, consultationmain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=consultationmain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ConsultationMainLive.objects.get(pk=consultationmain_id,branch_id=branch_id)
            serializer = ConsultationMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ConsultationMain', consultationmain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ConsultationMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ConsultationMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_consultationmain_tempdata(consultationmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultationMainTemp.objects.get(code=consultationmain_id,branch_id=branch_id)
        serializer = ConsultationMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_consultationmain_live(consultationmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultationMainLive.objects.get(code=consultationmain_id,branch_id=branch_id)
        serializer = ConsultationMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ConsultationMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsultationMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ConsultationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ConsultationMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsultationMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ConsultationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_consultationtemp(uhid, admission_id, service_name, qty, service_charge):
    """
    Creates a ConsultationTemp instance with the provided data.
        Args:
        uhid, admission_id, service_name, qty, service_charge: Keyword arguments for ConsultationTemp fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        print('===uhid==',uhid)
        print('===service_charge==',service_charge)
        print('===admission_id==',admission_id)
        print('===admission_id==',service_name)
        print('===qty==',qty)
        data={'uhid': uhid,
			'admission_id': admission_id,
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ConsultationTempTempSerializer(data=data_create)
        serializer_live=ConsultationTempLiveSerializer(data=data)
        
        # Validate and save the serializer data
        print('serializer_tempjjjjjjjjjjjj',serializer_temp.is_valid())
        print('serializer_livlllllllllll',serializer_live.is_valid())
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ConsultationTemp'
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

def update_consultationtemp_temp(code,type,uhid=None, admission_id=None, service_name=None, qty=None, service_charge=None):
    """
    Updates a ConsultationTemp instance with the provided data.
    
    Args:
        consultationtemp_id (int): ID of the ConsultationTemp to update.
        uhid=None, admission_id=None, service_name=None, qty=None, service_charge=None: Keyword arguments for ConsultationTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ConsultationTemp',code):

            existing_instance = ConsultationTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsultationTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsultationTemp'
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
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ConsultationTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ConsultationTemp'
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
     
    except  ConsultationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_consultationtemp(consultationtemp_id=None):
    """
    Retrieves and serializes a ConsultationTemp instance by its ID or all instances if ID is None.
    
    Args:
        ConsultationTemp_id (int, optional): ID of the ConsultationTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if consultationtemp_id is not None:
            record = ConsultationTempTemp.objects.get(pk=consultationtemp_id,branch_id=branch_id)
            serializer = ConsultationTempTempSerializer(record).data
        else:
            obj = ConsultationTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ConsultationTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ConsultationTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ConsultationTemp')
            live_data = ConsultationTempLiveSerializer(obj, many=True).data
            temp_data = ConsultationTempTempSerializer(obj_pa, many=True).data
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


def view_consultationtemp_single(code=None,uhid_code=None, admission_id_code=None):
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
        if uhid_code and admission_id_code:
            record = ConsultationTempLive.objects.filter(uhid=uhid_code,admission_id=admission_id_code,is_deactivate=False,branch_id=branch_id)
            serializer = ConsultationTempLiveSerializer(record,many=True).data

        else:
            
            record = ConsultationTempLive.objects.get(pk=code,branch_id=branch_id)
            serializer = ConsultationTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_consultationtemp(consultationtemp_id,model_name):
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

        record = ConsultationTempTemp.objects.get(pk=consultationtemp_id,branch_id=branch_id)
        serializer = ConsultationTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'consultationtemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_consultationtemp(consultationtemp_id,model_name):
    """
    Deletes a ConsultationTemp instance with the given ID.
    
    Args:
        consultationtemp_id (int): ID of the ConsultationTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ConsultationTemp', consultationtemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, consultationtemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=consultationtemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ConsultationTempLive.objects.get(pk=consultationtemp_id,branch_id=branch_id)
            serializer = ConsultationTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ConsultationTemp', consultationtemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ConsultationTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ConsultationTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_consultationtemp_tempdata(consultationtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultationTempTemp.objects.get(code=consultationtemp_id,branch_id=branch_id)
        serializer = ConsultationTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_consultationtemp_live(consultationtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ConsultationTempLive.objects.get(code=consultationtemp_id,branch_id=branch_id)
        serializer = ConsultationTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ConsultationTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsultationTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ConsultationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ConsultationTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ConsultationTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ConsultationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_doctortransfer(uhid, admission_id, from_doctor, from_department, to_doctor, to_department):
    """
    Creates a DoctorTransfer instance with the provided data.
        Args:
        uhid, admission_id, doctor_transfer_id, from_doctor, from_department, to_doctor, to_department: Keyword arguments for DoctorTransfer fields.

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
			
			'from_doctor': from_doctor,
			'from_department': from_department,
			'to_doctor': to_doctor,
			'to_department': to_department,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DoctorTransferTempSerializer(data=data_create)
        serializer_live=DoctorTransferLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DoctorTransfer'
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

def update_doctortransfer_temp(code,type,uhid=None, admission_id=None, doctor_transfer_id=None, from_doctor=None, from_department=None, to_doctor=None, to_department=None):
    """
    Updates a DoctorTransfer instance with the provided data.
    
    Args:
        doctortransfer_id (int): ID of the DoctorTransfer to update.
        uhid=None, admission_id=None, doctor_transfer_id=None, from_doctor=None, from_department=None, to_doctor=None, to_department=None: Keyword arguments for DoctorTransfer fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DoctorTransfer',code):

            existing_instance = DoctorTransferTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'doctor_transfer_id': doctor_transfer_id,
			'from_doctor': from_doctor,
			'from_department': from_department,
			'to_doctor': to_doctor,
			'to_department': to_department,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorTransferTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorTransfer'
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
			'doctor_transfer_id': doctor_transfer_id,
			'from_doctor': from_doctor,
			'from_department': from_department,
			'to_doctor': to_doctor,
			'to_department': to_department,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorTransferTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorTransfer'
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
     
    except  DoctorTransferTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_doctortransfer(doctortransfer_id=None):
    """
    Retrieves and serializes a DoctorTransfer instance by its ID or all instances if ID is None.
    
    Args:
        DoctorTransfer_id (int, optional): ID of the DoctorTransfer to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if doctortransfer_id is not None:
            record = DoctorTransferTemp.objects.get(pk=doctortransfer_id,branch_id=branch_id)
            serializer = DoctorTransferTempSerializer(record).data
        else:
            obj = DoctorTransferLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DoctorTransfer')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DoctorTransfer').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DoctorTransfer')
            live_data = DoctorTransferLiveSerializer(obj, many=True).data
            temp_data = DoctorTransferTempSerializer(obj_pa, many=True).data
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


def view_doctortransfer_single(code=None,uhid_code=None, admission_id_code=None):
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

        if uhid_code and admission_id_code:
            record = DoctorTransferLive.objects.filter(uhid=uhid_code,admission_id=admission_id_code,is_deactivate=False,branch_id=branch_id)
            serializer = DoctorTransferLiveSerializer(record,many=True).data

        else:
            record = DoctorTransferLive.objects.get(pk=code,branch_id=branch_id)
            serializer = DoctorTransferLiveSerializer(record).data

        
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_doctortransfer(doctortransfer_id,model_name):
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

        record = DoctorTransferTemp.objects.get(pk=doctortransfer_id,branch_id=branch_id)
        serializer = DoctorTransferTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'doctortransfer':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_doctortransfer(doctortransfer_id,model_name):
    """
    Deletes a DoctorTransfer instance with the given ID.
    
    Args:
        doctortransfer_id (int): ID of the DoctorTransfer to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DoctorTransfer', doctortransfer_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, doctortransfer_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=doctortransfer_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DoctorTransferLive.objects.get(pk=doctortransfer_id,branch_id=branch_id)
            serializer = DoctorTransferLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DoctorTransfer', doctortransfer_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DoctorTransfer':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DoctorTransferLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_doctortransfer_tempdata(doctortransfer_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorTransferTemp.objects.get(code=doctortransfer_id,branch_id=branch_id)
        serializer = DoctorTransferTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_doctortransfer_live(doctortransfer_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorTransferLive.objects.get(code=doctortransfer_id,branch_id=branch_id)
        serializer = DoctorTransferLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DoctorTransfer(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorTransferTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DoctorTransferTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DoctorTransfer(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorTransferLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DoctorTransferTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_investigationmain(uhid, admission_id, investigation_id, service_name, qty, service_type, service_charge, requisition_id, date_time):
    """
    Creates a InvestigationMain instance with the provided data.
        Args:
        uhid, admission_id, investigation_id, service_name, qty, service_type, service_charge, requisition_id, date_time: Keyword arguments for InvestigationMain fields.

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
			'investigation_id': investigation_id,
			'service_name': service_name,
			'qty': qty,
			'service_type': service_type,
			'service_charge': service_charge,
			'requisition_id': requisition_id,
			'date_time': date_time,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InvestigationMainTempSerializer(data=data_create)
        serializer_live=InvestigationMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InvestigationMain'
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

def update_investigationmain_temp(code,type,uhid=None, admission_id=None, investigation_id=None, service_name=None, qty=None, service_type=None, service_charge=None, requisition_id=None, date_time=None):
    """
    Updates a InvestigationMain instance with the provided data.
    
    Args:
        investigationmain_id (int): ID of the InvestigationMain to update.
        uhid=None, admission_id=None, investigation_id=None, service_name=None, qty=None, service_type=None, service_charge=None, requisition_id=None, date_time=None: Keyword arguments for InvestigationMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InvestigationMain',code):

            existing_instance = InvestigationMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'investigation_id': investigation_id,
			'service_name': service_name,
			'qty': qty,
			'service_type': service_type,
			'service_charge': service_charge,
			'requisition_id': requisition_id,
			'date_time': date_time,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationMain'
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
			'investigation_id': investigation_id,
			'service_name': service_name,
			'qty': qty,
			'service_type': service_type,
			'service_charge': service_charge,
			'requisition_id': requisition_id,
			'date_time': date_time,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationMain'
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
     
    except  InvestigationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_investigationmain(investigationmain_id=None):
    """
    Retrieves and serializes a InvestigationMain instance by its ID or all instances if ID is None.
    
    Args:
        InvestigationMain_id (int, optional): ID of the InvestigationMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if investigationmain_id is not None:
            record = InvestigationMainTemp.objects.get(pk=investigationmain_id,branch_id=branch_id)
            print('record66666666666',record)
            serializer = InvestigationMainTempSerializer(record).data
        else:
            obj = InvestigationMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            print('obj66666666666222',obj)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InvestigationMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InvestigationMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InvestigationMain')
            live_data = InvestigationMainLiveSerializer(obj, many=True).data
            temp_data = InvestigationMainTempSerializer(obj_pa, many=True).data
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


def view_investigationmain_single(code):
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

        record = InvestigationMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InvestigationMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_investigationmain(investigationmain_id,model_name):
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

        record = InvestigationMainTemp.objects.get(pk=investigationmain_id,branch_id=branch_id)
        serializer = InvestigationMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'investigationmain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_investigationmain(investigationmain_id,model_name):
    """
    Deletes a InvestigationMain instance with the given ID.
    
    Args:
        investigationmain_id (int): ID of the InvestigationMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InvestigationMain', investigationmain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, investigationmain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=investigationmain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InvestigationMainLive.objects.get(pk=investigationmain_id,branch_id=branch_id)
            serializer = InvestigationMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InvestigationMain', investigationmain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InvestigationMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InvestigationMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_investigationmain_tempdata(investigationmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationMainTemp.objects.get(code=investigationmain_id,branch_id=branch_id)
        serializer = InvestigationMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_investigationmain_live(investigationmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationMainLive.objects.get(code=investigationmain_id,branch_id=branch_id)
        serializer = InvestigationMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InvestigationMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InvestigationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InvestigationMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InvestigationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_investigationtemp(uhid, admission_id, service_name, qty, service_charge=None):
    """
    Creates a InvestigationTemp instance with the provided data.
        Args:
        uhid, admission_id, service_name, qty, service_charge: Keyword arguments for InvestigationTemp fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if service_charge is None:
            service_charge = 0.0

        data={'uhid': uhid,
			'admission_id': admission_id,
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}

        print('==data=',data)
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        # data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        print('[==data_create==]',data_create)
        # Initialize the serializer with the data
        serializer_temp = InvestigationTempTempSerializer(data=data_create)
        serializer_live=InvestigationTempLiveSerializer(data=data)
        print('==serializer_live.is_valid()=',serializer_live.is_valid(),serializer_temp.is_valid())
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()

            type=temp_instance.temp_record_type

            model_name='InvestigationTemp'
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
                # 'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_investigationtemp_temp(code,type,uhid=None, admission_id=None, service_name=None, qty=None, service_charge=None):
    """
    Updates a InvestigationTemp instance with the provided data.
    
    Args:
        investigationtemp_id (int): ID of the InvestigationTemp to update.
        uhid=None, admission_id=None, service_name=None, qty=None, service_charge=None: Keyword arguments for InvestigationTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InvestigationTemp',code):

            existing_instance = InvestigationTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationTemp'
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
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InvestigationTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InvestigationTemp'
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
     
    except  InvestigationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_investigationtemp(investigationtemp_id=None):
    """
    Retrieves and serializes a InvestigationTemp instance by its ID or all instances if ID is None.
    
    Args:
        InvestigationTemp_id (int, optional): ID of the InvestigationTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if investigationtemp_id is not None:
            record = InvestigationTempTemp.objects.get(pk=investigationtemp_id,branch_id=branch_id)
            print('reco555',record)
            serializer = InvestigationTempTempSerializer(record).data
        else:
            obj = InvestigationTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            print('obj4444444444444444',obj)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InvestigationTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InvestigationTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InvestigationTemp')
            live_data = InvestigationTempLiveSerializer(obj, many=True).data
            temp_data = InvestigationTempTempSerializer(obj_pa, many=True).data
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


def view_investigationtemp_single(code=None,uhid_code=None, admission_id_code=None):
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
        if uhid_code and admission_id_code:
            record = InvestigationTempLive.objects.filter(uhid=uhid_code,admission_id=admission_id_code,is_deactivate=False,branch_id=branch_id)
            serializer = InvestigationTempLiveSerializer(record,many=True).data

        else:
            record = InvestigationTempLive.objects.get(pk=code,branch_id=branch_id)
            serializer = InvestigationTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_investigationtemp(investigationtemp_id,model_name):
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

        record = InvestigationTempTemp.objects.get(pk=investigationtemp_id,branch_id=branch_id)
        serializer = InvestigationTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'investigationtemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_investigationtemp(investigationtemp_id,model_name):
    """
    Deletes a InvestigationTemp instance with the given ID.
    
    Args:
        investigationtemp_id (int): ID of the InvestigationTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InvestigationTemp', investigationtemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, investigationtemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=investigationtemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InvestigationTempLive.objects.get(pk=investigationtemp_id,branch_id=branch_id)
            serializer = InvestigationTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InvestigationTemp', investigationtemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InvestigationTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InvestigationTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_investigationtemp_tempdata(investigationtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationTempTemp.objects.get(code=investigationtemp_id,branch_id=branch_id)
        serializer = InvestigationTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_investigationtemp_live(investigationtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InvestigationTempLive.objects.get(code=investigationtemp_id,branch_id=branch_id)
        serializer = InvestigationTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InvestigationTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InvestigationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InvestigationTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InvestigationTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InvestigationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_ipdadvancdpay(receipt_no, uhid, admission_id, adv_amt, mode_type, bank_no, card_no, paid_by, ref_number, card_holder_name, remark, status):
    """
    Creates a IpdAdvancdPay instance with the provided data.
        Args:
        receipt_no, uhid, admission_id, adv_amt, mode_type, bank_no, card_no, paid_by, ref_number, card_holder_name, remark, status: Keyword arguments for IpdAdvancdPay fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'adv_amt': adv_amt,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'remark': remark,
			'status': status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IpdAdvancdPayTempSerializer(data=data_create)
        serializer_live=IpdAdvancdPayLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IpdAdvancdPay'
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

def update_ipdadvancdpay_temp(code,type,receipt_no=None, uhid=None, admission_id=None, adv_amt=None, mode_type=None, bank_no=None, card_no=None, paid_by=None, ref_number=None, card_holder_name=None, remark=None, status=None):
    """
    Updates a IpdAdvancdPay instance with the provided data.
    
    Args:
        ipdadvancdpay_id (int): ID of the IpdAdvancdPay to update.
        receipt_no=None, uhid=None, admission_id=None, adv_amt=None, mode_type=None, bank_no=None, card_no=None, paid_by=None, ref_number=None, card_holder_name=None, remark=None, status=None: Keyword arguments for IpdAdvancdPay fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IpdAdvancdPay',code):

            existing_instance = IpdAdvancdPayTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'adv_amt': adv_amt,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'remark': remark,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IpdAdvancdPayTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IpdAdvancdPay'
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
                data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'adv_amt': adv_amt,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'remark': remark,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IpdAdvancdPayTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IpdAdvancdPay'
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
     
    except  IpdAdvancdPayTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdadvancdpay(ipdadvancdpay_id=None):
    """
    Retrieves and serializes a IpdAdvancdPay instance by its ID or all instances if ID is None.
    
    Args:
        IpdAdvancdPay_id (int, optional): ID of the IpdAdvancdPay to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdadvancdpay_id is not None:
            record = IpdAdvancdPayTemp.objects.get(pk=ipdadvancdpay_id,branch_id=branch_id)
            serializer = IpdAdvancdPayTempSerializer(record).data
        else:
            obj = IpdAdvancdPayLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IpdAdvancdPay')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IpdAdvancdPay').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IpdAdvancdPay')
            live_data = IpdAdvancdPayLiveSerializer(obj, many=True).data
            temp_data = IpdAdvancdPayTempSerializer(obj_pa, many=True).data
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


def view_ipdadvancdpay_single(code):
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

        record = IpdAdvancdPayLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IpdAdvancdPayLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdadvancdpay(ipdadvancdpay_id,model_name):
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

        record = IpdAdvancdPayTemp.objects.get(pk=ipdadvancdpay_id,branch_id=branch_id)
        serializer = IpdAdvancdPayTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdadvancdpay':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdadvancdpay(ipdadvancdpay_id,model_name):
    """
    Deletes a IpdAdvancdPay instance with the given ID.
    
    Args:
        ipdadvancdpay_id (int): ID of the IpdAdvancdPay to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IpdAdvancdPay', ipdadvancdpay_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdadvancdpay_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdadvancdpay_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IpdAdvancdPayLive.objects.get(pk=ipdadvancdpay_id,branch_id=branch_id)
            serializer = IpdAdvancdPayLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IpdAdvancdPay', ipdadvancdpay_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IpdAdvancdPay':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IpdAdvancdPayLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdadvancdpay_tempdata(ipdadvancdpay_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IpdAdvancdPayTemp.objects.get(code=ipdadvancdpay_id,branch_id=branch_id)
        serializer = IpdAdvancdPayTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdadvancdpay_live(ipdadvancdpay_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IpdAdvancdPayLive.objects.get(code=ipdadvancdpay_id,branch_id=branch_id)
        serializer = IpdAdvancdPayLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IpdAdvancdPay(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IpdAdvancdPayTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IpdAdvancdPayTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IpdAdvancdPay(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IpdAdvancdPayLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IpdAdvancdPayTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *


def create_ipdadvancedpay(receipt_no, uhid, admission_id, advance_amount, mode_type, bank_no, card_no, paid_by, reference_number, mobile_number, card_holder_name, remark):
    """
    Creates a IpdAdvancedPay instance with the provided data.
        Args:
        receipt_no, uhid, admission_id, advance_amount, mode_type, bank_no, card_no, paid_by, reference_number, mobile_number, card_holder_name, remark: Keyword arguments for IpdAdvancedPay fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'advance_amount': advance_amount,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'reference_number': reference_number,
			'mobile_number': mobile_number,
			'card_holder_name': card_holder_name,
			'remark': remark,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IpdAdvancedPayTempSerializer(data=data_create)
        serializer_live=IpdAdvancedPayLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IpdAdvancedPay'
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

def update_ipdadvancedpay_temp(code,type,receipt_no=None, uhid=None, admission_id=None, advance_amount=None, mode_type=None, bank_no=None, card_no=None, paid_by=None, reference_number=None, mobile_number=None, card_holder_name=None, remark=None):
    """
    Updates a IpdAdvancedPay instance with the provided data.
    
    Args:
        ipdadvancedpay_id (int): ID of the IpdAdvancedPay to update.
        receipt_no=None, uhid=None, admission_id=None, advance_amount=None, mode_type=None, bank_no=None, card_no=None, paid_by=None, reference_number=None, mobile_number=None, card_holder_name=None, remark=None: Keyword arguments for IpdAdvancedPay fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IpdAdvancedPay',code):

            existing_instance = IpdAdvancedPayTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'advance_amount': advance_amount,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'reference_number': reference_number,
			'mobile_number': mobile_number,
			'card_holder_name': card_holder_name,
			'remark': remark,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IpdAdvancedPayTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IpdAdvancedPay'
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
                data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'advance_amount': advance_amount,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'reference_number': reference_number,
			'mobile_number': mobile_number,
			'card_holder_name': card_holder_name,
			'remark': remark,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IpdAdvancedPayTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IpdAdvancedPay'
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
     
    except  IpdAdvancedPayTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdadvancedpay(ipdadvancedpay_id=None):
    """
    Retrieves and serializes a IpdAdvancedPay instance by its ID or all instances if ID is None.
    
    Args:
        IpdAdvancedPay_id (int, optional): ID of the IpdAdvancedPay to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdadvancedpay_id is not None:
            record = IpdAdvancedPayTemp.objects.get(pk=ipdadvancedpay_id,branch_id=branch_id)
            serializer = IpdAdvancedPayTempSerializer(record).data
        else:
            obj = IpdAdvancedPayLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IpdAdvancedPay')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IpdAdvancedPay').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IpdAdvancedPay')
            live_data = IpdAdvancedPayLiveSerializer(obj, many=True).data
            temp_data = IpdAdvancedPayTempSerializer(obj_pa, many=True).data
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


def view_ipdadvancedpay_single(code):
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

        record = IpdAdvancedPayLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IpdAdvancedPayLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdadvancedpay(ipdadvancedpay_id,model_name):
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

        record = IpdAdvancedPayTemp.objects.get(pk=ipdadvancedpay_id,branch_id=branch_id)
        serializer = IpdAdvancedPayTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdadvancedpay':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdadvancedpay(ipdadvancedpay_id,model_name):
    """
    Deletes a IpdAdvancedPay instance with the given ID.
    
    Args:
        ipdadvancedpay_id (int): ID of the IpdAdvancedPay to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IpdAdvancedPay', ipdadvancedpay_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdadvancedpay_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdadvancedpay_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IpdAdvancedPayLive.objects.get(pk=ipdadvancedpay_id,branch_id=branch_id)
            serializer = IpdAdvancedPayLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IpdAdvancedPay', ipdadvancedpay_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IpdAdvancedPay':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IpdAdvancedPayLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdadvancedpay_tempdata(ipdadvancedpay_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IpdAdvancedPayTemp.objects.get(code=ipdadvancedpay_id,branch_id=branch_id)
        serializer = IpdAdvancedPayTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdadvancedpay_live(ipdadvancedpay_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IpdAdvancedPayLive.objects.get(code=ipdadvancedpay_id,branch_id=branch_id)
        serializer = IpdAdvancedPayLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IpdAdvancedPay(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IpdAdvancedPayTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IpdAdvancedPayTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IpdAdvancedPay(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IpdAdvancedPayLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IpdAdvancedPayTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *


def create_ipdbillingmain(uhid, admission_id, ipd_bill_no, service_charge, discount, net_amt, paid_amt, payable_amt, outstanding_amt, tot_qty, remark, advance_paid_amt, refund_amt_to_patient, patient_due_amt, bill_status, bill_types, checklist_status, claim_status, claim_amt_status, lou_no, claim_no, batch_no, paid_claim_amt, insurance_amt, inside_package_amt, out_side_amt, bp_payable_amt, package_dis_amt, bp_net_amt):
    """
    Creates a IPDBillingMain instance with the provided data.
        Args:
        uhid, admission_id, ipd_bill_no, service_charge, discount, net_amt, paid_amt, payable_amt, outstanding_amt, tot_qty, remark, advance_paid_amt, refund_amt_to_patient, patient_due_amt, bill_status, bill_types, checklist_status, claim_status, claim_amt_status, lou_no, claim_no, batch_no, paid_claim_amt, insurance_amt, inside_package_amt, out_side_amt, bp_payable_amt, package_dis_amt, bp_net_amt: Keyword arguments for IPDBillingMain fields.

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
			'ipd_bill_no': ipd_bill_no,
			'service_charge': service_charge,
			'discount': discount,
			'net_amt': net_amt,
			'paid_amt': paid_amt,
			'payable_amt': payable_amt,
			'outstanding_amt': outstanding_amt,
			'tot_qty': tot_qty,
			'remark': remark,
			'advance_paid_amt': advance_paid_amt,
			'refund_amt_to_patient': refund_amt_to_patient,
			'patient_due_amt': patient_due_amt,
			'bill_status': bill_status,
			'bill_types': bill_types,
			'checklist_status': checklist_status,
			'claim_status': claim_status,
			'claim_amt_status': claim_amt_status,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'paid_claim_amt': paid_claim_amt,
			'insurance_amt': insurance_amt,
			'inside_package_amt': inside_package_amt,
			'out_side_amt': out_side_amt,
			'bp_payable_amt': bp_payable_amt,
			'package_dis_amt': package_dis_amt,
			'bp_net_amt': bp_net_amt,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IPDBillingMainTempSerializer(data=data_create)
        serializer_live=IPDBillingMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IPDBillingMain'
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

def update_ipdbillingmain_temp(code,type,uhid=None, admission_id=None, ipd_bill_no=None, service_charge=None, discount=None, net_amt=None, paid_amt=None, payable_amt=None, outstanding_amt=None, tot_qty=None, remark=None, advance_paid_amt=None, refund_amt_to_patient=None, patient_due_amt=None, bill_status=None, bill_types=None, checklist_status=None, claim_status=None, claim_amt_status=None, lou_no=None, claim_no=None, batch_no=None, paid_claim_amt=None, insurance_amt=None, inside_package_amt=None, out_side_amt=None, bp_payable_amt=None, package_dis_amt=None, bp_net_amt=None):
    """
    Updates a IPDBillingMain instance with the provided data.
    
    Args:
        ipdbillingmain_id (int): ID of the IPDBillingMain to update.
        uhid=None, admission_id=None, ipd_bill_no=None, service_charge=None, discount=None, net_amt=None, paid_amt=None, payable_amt=None, outstanding_amt=None, tot_qty=None, remark=None, advance_paid_amt=None, refund_amt_to_patient=None, patient_due_amt=None, bill_status=None, bill_types=None, checklist_status=None, claim_status=None, claim_amt_status=None, lou_no=None, claim_no=None, batch_no=None, paid_claim_amt=None, insurance_amt=None, inside_package_amt=None, out_side_amt=None, bp_payable_amt=None, package_dis_amt=None, bp_net_amt=None: Keyword arguments for IPDBillingMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IPDBillingMain',code):

            existing_instance = IPDBillingMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'ipd_bill_no': ipd_bill_no,
			'service_charge': service_charge,
			'discount': discount,
			'net_amt': net_amt,
			'paid_amt': paid_amt,
			'payable_amt': payable_amt,
			'outstanding_amt': outstanding_amt,
			'tot_qty': tot_qty,
			'remark': remark,
			'advance_paid_amt': advance_paid_amt,
			'refund_amt_to_patient': refund_amt_to_patient,
			'patient_due_amt': patient_due_amt,
			'bill_status': bill_status,
			'bill_types': bill_types,
			'checklist_status': checklist_status,
			'claim_status': claim_status,
			'claim_amt_status': claim_amt_status,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'paid_claim_amt': paid_claim_amt,
			'insurance_amt': insurance_amt,
			'inside_package_amt': inside_package_amt,
			'out_side_amt': out_side_amt,
			'bp_payable_amt': bp_payable_amt,
			'package_dis_amt': package_dis_amt,
			'bp_net_amt': bp_net_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDBillingMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDBillingMain'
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
			'ipd_bill_no': ipd_bill_no,
			'service_charge': service_charge,
			'discount': discount,
			'net_amt': net_amt,
			'paid_amt': paid_amt,
			'payable_amt': payable_amt,
			'outstanding_amt': outstanding_amt,
			'tot_qty': tot_qty,
			'remark': remark,
			'advance_paid_amt': advance_paid_amt,
			'refund_amt_to_patient': refund_amt_to_patient,
			'patient_due_amt': patient_due_amt,
			'bill_status': bill_status,
			'bill_types': bill_types,
			'checklist_status': checklist_status,
			'claim_status': claim_status,
			'claim_amt_status': claim_amt_status,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'paid_claim_amt': paid_claim_amt,
			'insurance_amt': insurance_amt,
			'inside_package_amt': inside_package_amt,
			'out_side_amt': out_side_amt,
			'bp_payable_amt': bp_payable_amt,
			'package_dis_amt': package_dis_amt,
			'bp_net_amt': bp_net_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDBillingMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDBillingMain'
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
     
    except  IPDBillingMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdbillingmain(ipdbillingmain_id=None):
    """
    Retrieves and serializes a IPDBillingMain instance by its ID or all instances if ID is None.
    
    Args:
        IPDBillingMain_id (int, optional): ID of the IPDBillingMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdbillingmain_id is not None:
            record = IPDBillingMainTemp.objects.get(pk=ipdbillingmain_id,branch_id=branch_id)
            serializer = IPDBillingMainTempSerializer(record).data
        else:
            obj = IPDBillingMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IPDBillingMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IPDBillingMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IPDBillingMain')
            live_data = IPDBillingMainLiveSerializer(obj, many=True).data
            temp_data = IPDBillingMainTempSerializer(obj_pa, many=True).data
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


def view_ipdbillingmain_single(code):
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

        record = IPDBillingMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IPDBillingMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdbillingmain(ipdbillingmain_id,model_name):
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

        record = IPDBillingMainTemp.objects.get(pk=ipdbillingmain_id,branch_id=branch_id)
        serializer = IPDBillingMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdbillingmain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdbillingmain(ipdbillingmain_id,model_name):
    """
    Deletes a IPDBillingMain instance with the given ID.
    
    Args:
        ipdbillingmain_id (int): ID of the IPDBillingMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IPDBillingMain', ipdbillingmain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdbillingmain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdbillingmain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IPDBillingMainLive.objects.get(pk=ipdbillingmain_id,branch_id=branch_id)
            serializer = IPDBillingMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IPDBillingMain', ipdbillingmain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IPDBillingMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IPDBillingMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdbillingmain_tempdata(ipdbillingmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDBillingMainTemp.objects.get(code=ipdbillingmain_id,branch_id=branch_id)
        serializer = IPDBillingMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdbillingmain_live(ipdbillingmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDBillingMainLive.objects.get(code=ipdbillingmain_id,branch_id=branch_id)
        serializer = IPDBillingMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IPDBillingMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDBillingMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IPDBillingMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IPDBillingMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDBillingMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IPDBillingMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_ipdbillingtemp(uhid, admission_id, temp_bill_no, service_name, service_charge, qty, discount, net_amt, payable_amt, paid_amt, outstanding_amt, requisition_id, remark, status, package_status):
    """
    Creates a IPDBillingTemp instance with the provided data.
        Args:
        uhid, admission_id, temp_bill_no, service_name, service_charge, qty, discount, net_amt, payable_amt, paid_amt, outstanding_amt, requisition_id, remark, status, package_status: Keyword arguments for IPDBillingTemp fields.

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
			'temp_bill_no': temp_bill_no,
			'service_name': service_name,
			'service_charge': service_charge,
			'qty': qty,
			'discount': discount,
			'net_amt': net_amt,
			'payable_amt': payable_amt,
			'paid_amt': paid_amt,
			'outstanding_amt': outstanding_amt,
			'requisition_id': requisition_id,
			'remark': remark,
			'status': status,
			'package_status': package_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IPDBillingTempTempSerializer(data=data_create)
        serializer_live=IPDBillingTempLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IPDBillingTemp'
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

def update_ipdbillingtemp_temp(code,type,uhid=None, admission_id=None, temp_bill_no=None, service_name=None, service_charge=None, qty=None, discount=None, net_amt=None, payable_amt=None, paid_amt=None, outstanding_amt=None, requisition_id=None, remark=None, status=None, package_status=None):
    """
    Updates a IPDBillingTemp instance with the provided data.
    
    Args:
        ipdbillingtemp_id (int): ID of the IPDBillingTemp to update.
        uhid=None, admission_id=None, temp_bill_no=None, service_name=None, service_charge=None, qty=None, discount=None, net_amt=None, payable_amt=None, paid_amt=None, outstanding_amt=None, requisition_id=None, remark=None, status=None, package_status=None: Keyword arguments for IPDBillingTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IPDBillingTemp',code):

            existing_instance = IPDBillingTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'temp_bill_no': temp_bill_no,
			'service_name': service_name,
			'service_charge': service_charge,
			'qty': qty,
			'discount': discount,
			'net_amt': net_amt,
			'payable_amt': payable_amt,
			'paid_amt': paid_amt,
			'outstanding_amt': outstanding_amt,
			'requisition_id': requisition_id,
			'remark': remark,
			'status': status,
			'package_status': package_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDBillingTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDBillingTemp'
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
			'temp_bill_no': temp_bill_no,
			'service_name': service_name,
			'service_charge': service_charge,
			'qty': qty,
			'discount': discount,
			'net_amt': net_amt,
			'payable_amt': payable_amt,
			'paid_amt': paid_amt,
			'outstanding_amt': outstanding_amt,
			'requisition_id': requisition_id,
			'remark': remark,
			'status': status,
			'package_status': package_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDBillingTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDBillingTemp'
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
     
    except  IPDBillingTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdbillingtemp(ipdbillingtemp_id=None):
    """
    Retrieves and serializes a IPDBillingTemp instance by its ID or all instances if ID is None.
    
    Args:
        IPDBillingTemp_id (int, optional): ID of the IPDBillingTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdbillingtemp_id is not None:
            record = IPDBillingTempTemp.objects.get(pk=ipdbillingtemp_id,branch_id=branch_id)
            serializer = IPDBillingTempTempSerializer(record).data
        else:
            obj = IPDBillingTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IPDBillingTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IPDBillingTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IPDBillingTemp')
            live_data = IPDBillingTempLiveSerializer(obj, many=True).data
            temp_data = IPDBillingTempTempSerializer(obj_pa, many=True).data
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


def view_ipdbillingtemp_single(code):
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

        record = IPDBillingTempLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IPDBillingTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdbillingtemp(ipdbillingtemp_id,model_name):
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

        record = IPDBillingTempTemp.objects.get(pk=ipdbillingtemp_id,branch_id=branch_id)
        serializer = IPDBillingTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdbillingtemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdbillingtemp(ipdbillingtemp_id,model_name):
    """
    Deletes a IPDBillingTemp instance with the given ID.
    
    Args:
        ipdbillingtemp_id (int): ID of the IPDBillingTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IPDBillingTemp', ipdbillingtemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdbillingtemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdbillingtemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IPDBillingTempLive.objects.get(pk=ipdbillingtemp_id,branch_id=branch_id)
            serializer = IPDBillingTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IPDBillingTemp', ipdbillingtemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IPDBillingTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IPDBillingTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdbillingtemp_tempdata(ipdbillingtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDBillingTempTemp.objects.get(code=ipdbillingtemp_id,branch_id=branch_id)
        serializer = IPDBillingTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdbillingtemp_live(ipdbillingtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDBillingTempLive.objects.get(code=ipdbillingtemp_id,branch_id=branch_id)
        serializer = IPDBillingTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IPDBillingTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDBillingTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IPDBillingTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IPDBillingTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDBillingTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IPDBillingTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_medicationmain(uhid, admission_id, medication_id, mediaction_name, qty, medidicine_charge, status):
    """
    Creates a MedicationMain instance with the provided data.
        Args:
        uhid, admission_id, medication_id, mediaction_name, qty, medidicine_charge, status: Keyword arguments for MedicationMain fields.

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
			'medication_id': medication_id,
			'mediaction_name': mediaction_name,
			'qty': qty,
			'medidicine_charge': medidicine_charge,
			'status': status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = MedicationMainTempSerializer(data=data_create)
        serializer_live=MedicationMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='MedicationMain'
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

def update_medicationmain_temp(code,type,uhid=None, admission_id=None, medication_id=None, mediaction_name=None, qty=None, medidicine_charge=None, status=None):
    """
    Updates a MedicationMain instance with the provided data.
    
    Args:
        medicationmain_id (int): ID of the MedicationMain to update.
        uhid=None, admission_id=None, medication_id=None, mediaction_name=None, qty=None, medidicine_charge=None, status=None: Keyword arguments for MedicationMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'MedicationMain',code):

            existing_instance = MedicationMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'medication_id': medication_id,
			'mediaction_name': mediaction_name,
			'qty': qty,
			'medidicine_charge': medidicine_charge,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MedicationMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MedicationMain'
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
			'medication_id': medication_id,
			'mediaction_name': mediaction_name,
			'qty': qty,
			'medidicine_charge': medidicine_charge,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MedicationMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MedicationMain'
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
     
    except  MedicationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_medicationmain(medicationmain_id=None):
    """
    Retrieves and serializes a MedicationMain instance by its ID or all instances if ID is None.
    
    Args:
        MedicationMain_id (int, optional): ID of the MedicationMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if medicationmain_id is not None:
            record = MedicationMainTemp.objects.get(pk=medicationmain_id,branch_id=branch_id)
            serializer = MedicationMainTempSerializer(record).data
        else:
            obj = MedicationMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='MedicationMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'MedicationMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'MedicationMain')
            live_data = MedicationMainLiveSerializer(obj, many=True).data
            temp_data = MedicationMainTempSerializer(obj_pa, many=True).data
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


def view_medicationmain_single(code):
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

        record = MedicationMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = MedicationMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_medicationmain(medicationmain_id,model_name):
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

        record = MedicationMainTemp.objects.get(pk=medicationmain_id,branch_id=branch_id)
        serializer = MedicationMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'medicationmain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_medicationmain(medicationmain_id,model_name):
    """
    Deletes a MedicationMain instance with the given ID.
    
    Args:
        medicationmain_id (int): ID of the MedicationMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'MedicationMain', medicationmain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, medicationmain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=medicationmain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = MedicationMainLive.objects.get(pk=medicationmain_id,branch_id=branch_id)
            serializer = MedicationMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'MedicationMain', medicationmain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'MedicationMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except MedicationMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_medicationmain_tempdata(medicationmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MedicationMainTemp.objects.get(code=medicationmain_id,branch_id=branch_id)
        serializer = MedicationMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_medicationmain_live(medicationmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MedicationMainLive.objects.get(code=medicationmain_id,branch_id=branch_id)
        serializer = MedicationMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_MedicationMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MedicationMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except MedicationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_MedicationMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MedicationMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except MedicationMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_medicationtemp(uhid, admission_id, mediaction_name, qty,medidicine_charge):
    """
    Creates a MedicationTemp instance with the provided data.
        Args:
        uhid, admission_id, mediaction_name, qty, medidicine_charge: Keyword arguments for MedicationTemp fields.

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
            'medidicine_charge': medidicine_charge,
			'mediaction_name': mediaction_name,
			'qty': qty,
			}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = MedicationTempTempSerializer(data=data_create)
        serializer_live=MedicationTempLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='MedicationTemp'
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

def update_medicationtemp_temp(code,type,uhid=None, admission_id=None, mediaction_name=None, qty=None, medidicine_charge=None):
    """
    Updates a MedicationTemp instance with the provided data.
    
    Args:
        medicationtemp_id (int): ID of the MedicationTemp to update.
        uhid=None, admission_id=None, mediaction_name=None, qty=None, medidicine_charge=None: Keyword arguments for MedicationTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'MedicationTemp',code):

            existing_instance = MedicationTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'mediaction_name': mediaction_name,
			'qty': qty,
			'medidicine_charge': medidicine_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MedicationTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MedicationTemp'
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
			'mediaction_name': mediaction_name,
			'qty': qty,
			'medidicine_charge': medidicine_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = MedicationTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='MedicationTemp'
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
     
    except  MedicationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_medicationtemp(medicationtemp_id=None):
    """
    Retrieves and serializes a MedicationTemp instance by its ID or all instances if ID is None.
    
    Args:
        MedicationTemp_id (int, optional): ID of the MedicationTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if medicationtemp_id is not None:
            record = MedicationTempTemp.objects.get(pk=medicationtemp_id,branch_id=branch_id)
            serializer = MedicationTempTempSerializer(record).data
        else:
            obj = MedicationTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='MedicationTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'MedicationTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'MedicationTemp')
            live_data = MedicationTempLiveSerializer(obj, many=True).data
            temp_data = MedicationTempTempSerializer(obj_pa, many=True).data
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


def view_medicationtemp_single(code=None,uhid_code=None, admission_id_code=None):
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
        if uhid_code and admission_id_code:
            record = MedicationTempLive.objects.filter(uhid=uhid_code,admission_id=admission_id_code,is_deactivate=False,branch_id=branch_id)
            serializer = MedicationTempLiveSerializer(record,many=True).data

        else:
            record = MedicationTempLive.objects.get(pk=code,branch_id=branch_id)
            serializer = MedicationTempLiveSerializer(record).data

        
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_medicationtemp(medicationtemp_id,model_name):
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

        record = MedicationTempTemp.objects.get(pk=medicationtemp_id,branch_id=branch_id)
        serializer = MedicationTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'medicationtemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_medicationtemp(medicationtemp_id,model_name):
    """
    Deletes a MedicationTemp instance with the given ID.
    
    Args:
        medicationtemp_id (int): ID of the MedicationTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'MedicationTemp', medicationtemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, medicationtemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=medicationtemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = MedicationTempLive.objects.get(pk=medicationtemp_id,branch_id=branch_id)
            serializer = MedicationTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'MedicationTemp', medicationtemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'MedicationTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except MedicationTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_medicationtemp_tempdata(medicationtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MedicationTempTemp.objects.get(code=medicationtemp_id,branch_id=branch_id)
        serializer = MedicationTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_medicationtemp_live(medicationtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = MedicationTempLive.objects.get(code=medicationtemp_id,branch_id=branch_id)
        serializer = MedicationTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_MedicationTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MedicationTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except MedicationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_MedicationTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=MedicationTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except MedicationTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_proceduremain(uhid, admission_id, procedure_id, service_name, qty, requisition_id, pro_date, package_status):
    """
    Creates a ProcedureMain instance with the provided data.
        Args:
        uhid, admission_id, procedure_id, service_name, qty, service_charge, requisition_id, pro_date, package_status: Keyword arguments for ProcedureMain fields.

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
			'procedure_id': procedure_id,
			'service_name': service_name,
			'qty': qty,
			
			'requisition_id': requisition_id,
			'pro_date': pro_date,
			'package_status': package_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ProcedureMainTempSerializer(data=data_create)
        serializer_live=ProcedureMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ProcedureMain'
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

def update_proceduremain_temp(code,type,uhid=None, admission_id=None, procedure_id=None, service_name=None, qty=None, service_charge=None, requisition_id=None, pro_date=None, package_status=None):
    """
    Updates a ProcedureMain instance with the provided data.
    
    Args:
        proceduremain_id (int): ID of the ProcedureMain to update.
        uhid=None, admission_id=None, procedure_id=None, service_name=None, qty=None, service_charge=None, requisition_id=None, pro_date=None, package_status=None: Keyword arguments for ProcedureMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ProcedureMain',code):

            existing_instance = ProcedureMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'procedure_id': procedure_id,
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,
			'requisition_id': requisition_id,
			'pro_date': pro_date,
			'package_status': package_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ProcedureMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ProcedureMain'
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
			'procedure_id': procedure_id,
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,
			'requisition_id': requisition_id,
			'pro_date': pro_date,
			'package_status': package_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ProcedureMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ProcedureMain'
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
     
    except  ProcedureMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_proceduremain(proceduremain_id=None):
    """
    Retrieves and serializes a ProcedureMain instance by its ID or all instances if ID is None.
    
    Args:
        ProcedureMain_id (int, optional): ID of the ProcedureMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if proceduremain_id is not None:
            record = ProcedureMainTemp.objects.get(pk=proceduremain_id,branch_id=branch_id)
            serializer = ProcedureMainTempSerializer(record).data
        else:
            obj = ProcedureMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ProcedureMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ProcedureMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ProcedureMain')
            live_data = ProcedureMainLiveSerializer(obj, many=True).data
            temp_data = ProcedureMainTempSerializer(obj_pa, many=True).data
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


def view_proceduremain_single(code):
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

        record = ProcedureMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ProcedureMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_proceduremain(proceduremain_id,model_name):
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

        record = ProcedureMainTemp.objects.get(pk=proceduremain_id,branch_id=branch_id)
        serializer = ProcedureMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'proceduremain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_proceduremain(proceduremain_id,model_name):
    """
    Deletes a ProcedureMain instance with the given ID.
    
    Args:
        proceduremain_id (int): ID of the ProcedureMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ProcedureMain', proceduremain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, proceduremain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=proceduremain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ProcedureMainLive.objects.get(pk=proceduremain_id,branch_id=branch_id)
            serializer = ProcedureMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ProcedureMain', proceduremain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ProcedureMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ProcedureMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_proceduremain_tempdata(proceduremain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ProcedureMainTemp.objects.get(code=proceduremain_id,branch_id=branch_id)
        serializer = ProcedureMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_proceduremain_live(proceduremain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ProcedureMainLive.objects.get(code=proceduremain_id,branch_id=branch_id)
        serializer = ProcedureMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ProcedureMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ProcedureMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ProcedureMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ProcedureMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ProcedureMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ProcedureMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_proceduretemp(uhid, admission_id, service_name, qty, service_charge):
    """
    Creates a ProcedureTemp instance with the provided data.
        Args:
        uhid, admission_id, service_name, qty, service_charge: Keyword arguments for ProcedureTemp fields.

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
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
        print('dataiiiiiiiiiiiiiiiii',data)
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = ProcedureTempTempSerializer(data=data_create)
        serializer_live=ProcedureTempLiveSerializer(data=data)
        print('serializer_temp',serializer_temp.is_valid(),serializer_live.is_valid())
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='ProcedureTemp'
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
                # 'live_errors': serializer_live.errors,
            }
            return error(f"Error: {errors}")
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")

def update_proceduretemp_temp(code,type,uhid=None, admission_id=None, service_name=None, qty=None, service_charge=None):
    """
    Updates a ProcedureTemp instance with the provided data.
    
    Args:
        proceduretemp_id (int): ID of the ProcedureTemp to update.
        uhid=None, admission_id=None, service_name=None, qty=None, service_charge=None: Keyword arguments for ProcedureTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'ProcedureTemp',code):

            existing_instance = ProcedureTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ProcedureTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ProcedureTemp'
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
			'service_name': service_name,
			'qty': qty,
			'service_charge': service_charge,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = ProcedureTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='ProcedureTemp'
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
     
    except  ProcedureTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_proceduretemp(proceduretemp_id=None):
    """
    Retrieves and serializes a ProcedureTemp instance by its ID or all instances if ID is None.
    
    Args:
        ProcedureTemp_id (int, optional): ID of the ProcedureTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if proceduretemp_id is not None:
            record = ProcedureTempTemp.objects.get(pk=proceduretemp_id,branch_id=branch_id)
            serializer = ProcedureTempTempSerializer(record).data
        else:
            obj = ProcedureTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='ProcedureTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'ProcedureTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'ProcedureTemp')
            live_data = ProcedureTempLiveSerializer(obj, many=True).data
            temp_data = ProcedureTempTempSerializer(obj_pa, many=True).data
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


def view_proceduretemp_single(code):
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

        record = ProcedureTempLive.objects.get(pk=code,branch_id=branch_id)
        serializer = ProcedureTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_proceduretemp(proceduretemp_id,model_name):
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

        record = ProcedureTempTemp.objects.get(pk=proceduretemp_id,branch_id=branch_id)
        serializer = ProcedureTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'proceduretemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_proceduretemp(proceduretemp_id,model_name):
    """
    Deletes a ProcedureTemp instance with the given ID.
    
    Args:
        proceduretemp_id (int): ID of the ProcedureTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'ProcedureTemp', proceduretemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, proceduretemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=proceduretemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = ProcedureTempLive.objects.get(pk=proceduretemp_id,branch_id=branch_id)
            serializer = ProcedureTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'ProcedureTemp', proceduretemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'ProcedureTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except ProcedureTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_proceduretemp_tempdata(proceduretemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ProcedureTempTemp.objects.get(code=proceduretemp_id,branch_id=branch_id)
        serializer = ProcedureTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_proceduretemp_live(proceduretemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = ProcedureTempLive.objects.get(code=proceduretemp_id,branch_id=branch_id)
        serializer = ProcedureTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_ProcedureTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ProcedureTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except ProcedureTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_ProcedureTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=ProcedureTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except ProcedureTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_ipdbillingpaydetail(receipt_no, uhid, admission_id, ipd_bill_no, payable_amt, paid_amt, due_amt, advance_amt, refund_amt, mode_type, bank_no, card_no, paid_by, ref_number, card_holder_name, remark, bill_status, bill_types):
    """
    Creates a IpdBillingPayDetail instance with the provided data.
        Args:
        receipt_no, uhid, admission_id, ipd_bill_no, payable_amt, paid_amt, due_amt, advance_amt, refund_amt, mode_type, bank_no, card_no, paid_by, ref_number, card_holder_name, remark, bill_status, bill_types: Keyword arguments for IpdBillingPayDetail fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'ipd_bill_no': ipd_bill_no,
			'payable_amt': payable_amt,
			'paid_amt': paid_amt,
			'due_amt': due_amt,
			'advance_amt': advance_amt,
			'refund_amt': refund_amt,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'remark': remark,
			'bill_status': bill_status,
			'bill_types': bill_types,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IpdBillingPayDetailTempSerializer(data=data_create)
        serializer_live=IpdBillingPayDetailLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IpdBillingPayDetail'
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

def update_ipdbillingpaydetail_temp(code,type,receipt_no=None, uhid=None, admission_id=None, ipd_bill_no=None, payable_amt=None, paid_amt=None, due_amt=None, advance_amt=None, refund_amt=None, mode_type=None, bank_no=None, card_no=None, paid_by=None, ref_number=None, card_holder_name=None, remark=None, bill_status=None, bill_types=None):
    """
    Updates a IpdBillingPayDetail instance with the provided data.
    
    Args:
        ipdbillingpaydetail_id (int): ID of the IpdBillingPayDetail to update.
        receipt_no=None, uhid=None, admission_id=None, ipd_bill_no=None, payable_amt=None, paid_amt=None, due_amt=None, advance_amt=None, refund_amt=None, mode_type=None, bank_no=None, card_no=None, paid_by=None, ref_number=None, card_holder_name=None, remark=None, bill_status=None, bill_types=None: Keyword arguments for IpdBillingPayDetail fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IpdBillingPayDetail',code):

            existing_instance = IpdBillingPayDetailTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'ipd_bill_no': ipd_bill_no,
			'payable_amt': payable_amt,
			'paid_amt': paid_amt,
			'due_amt': due_amt,
			'advance_amt': advance_amt,
			'refund_amt': refund_amt,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'remark': remark,
			'bill_status': bill_status,
			'bill_types': bill_types,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IpdBillingPayDetailTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IpdBillingPayDetail'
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
                data={'receipt_no': receipt_no,
			'uhid': uhid,
			'admission_id': admission_id,
			'ipd_bill_no': ipd_bill_no,
			'payable_amt': payable_amt,
			'paid_amt': paid_amt,
			'due_amt': due_amt,
			'advance_amt': advance_amt,
			'refund_amt': refund_amt,
			'mode_type': mode_type,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'remark': remark,
			'bill_status': bill_status,
			'bill_types': bill_types,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IpdBillingPayDetailTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IpdBillingPayDetail'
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
     
    except  IpdBillingPayDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdbillingpaydetail(ipdbillingpaydetail_id=None):
    """
    Retrieves and serializes a IpdBillingPayDetail instance by its ID or all instances if ID is None.
    
    Args:
        IpdBillingPayDetail_id (int, optional): ID of the IpdBillingPayDetail to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdbillingpaydetail_id is not None:
            record = IpdBillingPayDetailTemp.objects.get(pk=ipdbillingpaydetail_id,branch_id=branch_id)
            serializer = IpdBillingPayDetailTempSerializer(record).data
        else:
            obj = IpdBillingPayDetailLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IpdBillingPayDetail')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IpdBillingPayDetail').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IpdBillingPayDetail')
            live_data = IpdBillingPayDetailLiveSerializer(obj, many=True).data
            temp_data = IpdBillingPayDetailTempSerializer(obj_pa, many=True).data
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


def view_ipdbillingpaydetail_single(code):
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

        record = IpdBillingPayDetailLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IpdBillingPayDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdbillingpaydetail(ipdbillingpaydetail_id,model_name):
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

        record = IpdBillingPayDetailTemp.objects.get(pk=ipdbillingpaydetail_id,branch_id=branch_id)
        serializer = IpdBillingPayDetailTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdbillingpaydetail':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdbillingpaydetail(ipdbillingpaydetail_id,model_name):
    """
    Deletes a IpdBillingPayDetail instance with the given ID.
    
    Args:
        ipdbillingpaydetail_id (int): ID of the IpdBillingPayDetail to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IpdBillingPayDetail', ipdbillingpaydetail_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdbillingpaydetail_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdbillingpaydetail_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IpdBillingPayDetailLive.objects.get(pk=ipdbillingpaydetail_id,branch_id=branch_id)
            serializer = IpdBillingPayDetailLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IpdBillingPayDetail', ipdbillingpaydetail_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IpdBillingPayDetail':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IpdBillingPayDetailLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdbillingpaydetail_tempdata(ipdbillingpaydetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IpdBillingPayDetailTemp.objects.get(code=ipdbillingpaydetail_id,branch_id=branch_id)
        serializer = IpdBillingPayDetailTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdbillingpaydetail_live(ipdbillingpaydetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IpdBillingPayDetailLive.objects.get(code=ipdbillingpaydetail_id,branch_id=branch_id)
        serializer = IpdBillingPayDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IpdBillingPayDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IpdBillingPayDetailTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IpdBillingPayDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IpdBillingPayDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IpdBillingPayDetailLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IpdBillingPayDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_ipdbillingsub(uhid, admission_id, ipd_bill_no, service_name, service_request_date, service_charge, discount, net_amt, payabl_amt, outstanding_amt, qty, requition, remark, bill_status, package_status):
    """
    Creates a IPDBillingSub instance with the provided data.
        Args:
        uhid, admission_id, ipd_bill_no, service_name, service_request_date, service_charge, discount, net_amt, payabl_amt, outstanding_amt, qty, requition, remark, bill_status, package_status: Keyword arguments for IPDBillingSub fields.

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
			'ipd_bill_no': ipd_bill_no,
			'service_name': service_name,
			'service_request_date': service_request_date,
			'service_charge': service_charge,
			'discount': discount,
			'net_amt': net_amt,
			'payabl_amt': payabl_amt,
			'outstanding_amt': outstanding_amt,
			'qty': qty,
			'requition': requition,
			'remark': remark,
			'bill_status': bill_status,
			'package_status': package_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IPDBillingSubTempSerializer(data=data_create)
        serializer_live=IPDBillingSubLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IPDBillingSub'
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

def update_ipdbillingsub_temp(code,type,uhid=None, admission_id=None, ipd_bill_no=None, service_name=None, service_request_date=None, service_charge=None, discount=None, net_amt=None, payabl_amt=None, outstanding_amt=None, qty=None, requition=None, remark=None, bill_status=None, package_status=None):
    """
    Updates a IPDBillingSub instance with the provided data.
    
    Args:
        ipdbillingsub_id (int): ID of the IPDBillingSub to update.
        uhid=None, admission_id=None, ipd_bill_no=None, service_name=None, service_request_date=None, service_charge=None, discount=None, net_amt=None, payabl_amt=None, outstanding_amt=None, qty=None, requition=None, remark=None, bill_status=None, package_status=None: Keyword arguments for IPDBillingSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IPDBillingSub',code):

            existing_instance = IPDBillingSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'ipd_bill_no': ipd_bill_no,
			'service_name': service_name,
			'service_request_date': service_request_date,
			'service_charge': service_charge,
			'discount': discount,
			'net_amt': net_amt,
			'payabl_amt': payabl_amt,
			'outstanding_amt': outstanding_amt,
			'qty': qty,
			'requition': requition,
			'remark': remark,
			'bill_status': bill_status,
			'package_status': package_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDBillingSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDBillingSub'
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
			'ipd_bill_no': ipd_bill_no,
			'service_name': service_name,
			'service_request_date': service_request_date,
			'service_charge': service_charge,
			'discount': discount,
			'net_amt': net_amt,
			'payabl_amt': payabl_amt,
			'outstanding_amt': outstanding_amt,
			'qty': qty,
			'requition': requition,
			'remark': remark,
			'bill_status': bill_status,
			'package_status': package_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDBillingSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDBillingSub'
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
     
    except  IPDBillingSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdbillingsub(ipdbillingsub_id=None):
    """
    Retrieves and serializes a IPDBillingSub instance by its ID or all instances if ID is None.
    
    Args:
        IPDBillingSub_id (int, optional): ID of the IPDBillingSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdbillingsub_id is not None:
            record = IPDBillingSubTemp.objects.get(pk=ipdbillingsub_id,branch_id=branch_id)
            serializer = IPDBillingSubTempSerializer(record).data
        else:
            obj = IPDBillingSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IPDBillingSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IPDBillingSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IPDBillingSub')
            live_data = IPDBillingSubLiveSerializer(obj, many=True).data
            temp_data = IPDBillingSubTempSerializer(obj_pa, many=True).data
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


def view_ipdbillingsub_single(code):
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

        record = IPDBillingSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IPDBillingSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdbillingsub(ipdbillingsub_id,model_name):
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

        record = IPDBillingSubTemp.objects.get(pk=ipdbillingsub_id,branch_id=branch_id)
        serializer = IPDBillingSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdbillingsub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdbillingsub(ipdbillingsub_id,model_name):
    """
    Deletes a IPDBillingSub instance with the given ID.
    
    Args:
        ipdbillingsub_id (int): ID of the IPDBillingSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IPDBillingSub', ipdbillingsub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdbillingsub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdbillingsub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IPDBillingSubLive.objects.get(pk=ipdbillingsub_id,branch_id=branch_id)
            serializer = IPDBillingSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IPDBillingSub', ipdbillingsub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IPDBillingSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IPDBillingSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdbillingsub_tempdata(ipdbillingsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDBillingSubTemp.objects.get(code=ipdbillingsub_id,branch_id=branch_id)
        serializer = IPDBillingSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdbillingsub_live(ipdbillingsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDBillingSubLive.objects.get(code=ipdbillingsub_id,branch_id=branch_id)
        serializer = IPDBillingSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IPDBillingSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDBillingSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IPDBillingSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IPDBillingSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDBillingSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IPDBillingSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




