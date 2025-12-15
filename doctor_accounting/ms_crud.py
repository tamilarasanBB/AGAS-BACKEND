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



from master.models import *


def create_doctoraccounting(service_name, service_rate, tariff_id, doctor_id, doctor_share, hospital_share, date):
    """
    Creates a DoctorAccounting instance with the provided data.
        Args:
        service_name, service_rate, tariff_id, doctor_id, doctor_share, hospital_share, date: Keyword arguments for DoctorAccounting fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'service_name': service_name,
			'service_rate': service_rate,
			'tariff_id': tariff_id,
			'doctor_id': doctor_id,
			'doctor_share': doctor_share,
			'hospital_share': hospital_share,
			'date': date,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DoctorAccountingTempSerializer(data=data_create)
        serializer_live=DoctorAccountingLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DoctorAccounting'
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

def update_doctoraccounting_temp(code,type,service_name=None, service_rate=None, tariff_id=None, doctor_id=None, doctor_share=None, hospital_share=None, date=None):
    """
    Updates a DoctorAccounting instance with the provided data.
    
    Args:
        doctoraccounting_id (int): ID of the DoctorAccounting to update.
        service_name=None, service_rate=None, tariff_id=None, doctor_id=None, doctor_share=None, hospital_share=None, date=None: Keyword arguments for DoctorAccounting fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DoctorAccounting',code):

            existing_instance = DoctorAccountingTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'service_name': service_name,
			'service_rate': service_rate,
			'tariff_id': tariff_id,
			'doctor_id': doctor_id,
			'doctor_share': doctor_share,
			'hospital_share': hospital_share,
			'date': date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorAccountingTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorAccounting'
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
                data={'service_name': service_name,
			'service_rate': service_rate,
			'tariff_id': tariff_id,
			'doctor_id': doctor_id,
			'doctor_share': doctor_share,
			'hospital_share': hospital_share,
			'date': date,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorAccountingTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorAccounting'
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
     
    except  DoctorAccountingTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_doctoraccounting(doctoraccounting_id=None):
    """
    Retrieves and serializes a DoctorAccounting instance by its ID or all instances if ID is None.
    
    Args:
        DoctorAccounting_id (int, optional): ID of the DoctorAccounting to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if doctoraccounting_id is not None:
            record = DoctorAccountingTemp.objects.get(pk=doctoraccounting_id,branch_id=branch_id)
            serializer = DoctorAccountingTempSerializer(record).data
        else:
            obj = DoctorAccountingLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DoctorAccounting')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DoctorAccounting').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DoctorAccounting')
            live_data = DoctorAccountingLiveSerializer(obj, many=True).data
            temp_data = DoctorAccountingTempSerializer(obj_pa, many=True).data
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


def view_doctoraccounting_single(code):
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

        record = DoctorAccountingLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DoctorAccountingLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_doctoraccounting(doctoraccounting_id,model_name):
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

        record = DoctorAccountingTemp.objects.get(pk=doctoraccounting_id,branch_id=branch_id)
        serializer = DoctorAccountingTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'doctoraccounting':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_doctoraccounting(doctoraccounting_id,model_name):
    """
    Deletes a DoctorAccounting instance with the given ID.
    
    Args:
        doctoraccounting_id (int): ID of the DoctorAccounting to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DoctorAccounting', doctoraccounting_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, doctoraccounting_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=doctoraccounting_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DoctorAccountingLive.objects.get(pk=doctoraccounting_id,branch_id=branch_id)
            serializer = DoctorAccountingLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DoctorAccounting', doctoraccounting_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DoctorAccounting':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DoctorAccountingLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_doctoraccounting_tempdata(doctoraccounting_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorAccountingTemp.objects.get(code=doctoraccounting_id,branch_id=branch_id)
        serializer = DoctorAccountingTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_doctoraccounting_live(doctoraccounting_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorAccountingLive.objects.get(code=doctoraccounting_id,branch_id=branch_id)
        serializer = DoctorAccountingLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DoctorAccounting(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorAccountingTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DoctorAccountingTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DoctorAccounting(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorAccountingLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DoctorAccountingTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_doctoraccountingtemp(uhid, doctor_share1, doctor_share2, doctor_share3, bill_no, bill_date, service_name, service_charge, doctor_share):
    """
    Creates a DoctorAccountingTemp instance with the provided data.
        Args:
        uhid, doctor_share1, doctor_share2, doctor_share3, bill_no, bill_date, service_name, service_charge, doctor_share: Keyword arguments for DoctorAccountingTemp fields.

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
			'doctor_share1': doctor_share1,
			'doctor_share2': doctor_share2,
			'doctor_share3': doctor_share3,
			'bill_no': bill_no,
			'bill_date': bill_date,
			'service_name': service_name,
			'service_charge': service_charge,
			'doctor_share': doctor_share,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DoctorAccountingTempTempSerializer(data=data_create)
        serializer_live=DoctorAccountingTempLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DoctorAccountingTemp'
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

def update_doctoraccountingtemp_temp(code,type,uhid=None, doctor_share1=None, doctor_share2=None, doctor_share3=None, bill_no=None, bill_date=None, service_name=None, service_charge=None, doctor_share=None):
    """
    Updates a DoctorAccountingTemp instance with the provided data.
    
    Args:
        doctoraccountingtemp_id (int): ID of the DoctorAccountingTemp to update.
        uhid=None, doctor_share1=None, doctor_share2=None, doctor_share3=None, bill_no=None, bill_date=None, service_name=None, service_charge=None, doctor_share=None: Keyword arguments for DoctorAccountingTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DoctorAccountingTemp',code):

            existing_instance = DoctorAccountingTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'doctor_share1': doctor_share1,
			'doctor_share2': doctor_share2,
			'doctor_share3': doctor_share3,
			'bill_no': bill_no,
			'bill_date': bill_date,
			'service_name': service_name,
			'service_charge': service_charge,
			'doctor_share': doctor_share,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorAccountingTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorAccountingTemp'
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
			'doctor_share1': doctor_share1,
			'doctor_share2': doctor_share2,
			'doctor_share3': doctor_share3,
			'bill_no': bill_no,
			'bill_date': bill_date,
			'service_name': service_name,
			'service_charge': service_charge,
			'doctor_share': doctor_share,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorAccountingTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorAccountingTemp'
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
     
    except  DoctorAccountingTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_doctoraccountingtemp(doctoraccountingtemp_id=None):
    """
    Retrieves and serializes a DoctorAccountingTemp instance by its ID or all instances if ID is None.
    
    Args:
        DoctorAccountingTemp_id (int, optional): ID of the DoctorAccountingTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if doctoraccountingtemp_id is not None:
            record = DoctorAccountingTempTemp.objects.get(pk=doctoraccountingtemp_id,branch_id=branch_id)
            serializer = DoctorAccountingTempTempSerializer(record).data
        else:
            obj = DoctorAccountingTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DoctorAccountingTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DoctorAccountingTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DoctorAccountingTemp')
            live_data = DoctorAccountingTempLiveSerializer(obj, many=True).data
            temp_data = DoctorAccountingTempTempSerializer(obj_pa, many=True).data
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


def view_doctoraccountingtemp_single(code):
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

        record = DoctorAccountingTempLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DoctorAccountingTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_doctoraccountingtemp(doctoraccountingtemp_id,model_name):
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

        record = DoctorAccountingTempTemp.objects.get(pk=doctoraccountingtemp_id,branch_id=branch_id)
        serializer = DoctorAccountingTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'doctoraccountingtemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_doctoraccountingtemp(doctoraccountingtemp_id,model_name):
    """
    Deletes a DoctorAccountingTemp instance with the given ID.
    
    Args:
        doctoraccountingtemp_id (int): ID of the DoctorAccountingTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DoctorAccountingTemp', doctoraccountingtemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, doctoraccountingtemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=doctoraccountingtemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DoctorAccountingTempLive.objects.get(pk=doctoraccountingtemp_id,branch_id=branch_id)
            serializer = DoctorAccountingTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DoctorAccountingTemp', doctoraccountingtemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DoctorAccountingTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DoctorAccountingTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_doctoraccountingtemp_tempdata(doctoraccountingtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorAccountingTempTemp.objects.get(code=doctoraccountingtemp_id,branch_id=branch_id)
        serializer = DoctorAccountingTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_doctoraccountingtemp_live(doctoraccountingtemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorAccountingTempLive.objects.get(code=doctoraccountingtemp_id,branch_id=branch_id)
        serializer = DoctorAccountingTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DoctorAccountingTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorAccountingTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DoctorAccountingTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DoctorAccountingTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorAccountingTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DoctorAccountingTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




