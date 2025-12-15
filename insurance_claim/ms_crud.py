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
from registration.models import *
from in_patient.models import *


def create_insurancepaymentdetailmain(receipt_no, pay_type, location_id, uhid, admission_id, patient_type, total_payable_amt, total_paid_amt):
    """
    Creates a InsurancePaymentDetailMain instance with the provided data.
        Args:
        receipt_no, pay_type, location_id, uhid, admission_id, patient_type, total_payable_amt, total_paid_amt: Keyword arguments for InsurancePaymentDetailMain fields.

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
			'pay_type': pay_type,
			'location_id': location_id,
			'uhid': uhid,
			'admission_id': admission_id,
			'patient_type': patient_type,
			'total_payable_amt': total_payable_amt,
			'total_paid_amt': total_paid_amt,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InsurancePaymentDetailMainTempSerializer(data=data_create)
        serializer_live=InsurancePaymentDetailMainLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InsurancePaymentDetailMain'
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

def update_insurancepaymentdetailmain_temp(code,type,receipt_no=None, pay_type=None, location_id=None, uhid=None, admission_id=None, patient_type=None, total_payable_amt=None, total_paid_amt=None):
    """
    Updates a InsurancePaymentDetailMain instance with the provided data.
    
    Args:
        insurancepaymentdetailmain_id (int): ID of the InsurancePaymentDetailMain to update.
        receipt_no=None, pay_type=None, location_id=None, uhid=None, admission_id=None, patient_type=None, total_payable_amt=None, total_paid_amt=None: Keyword arguments for InsurancePaymentDetailMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InsurancePaymentDetailMain',code):

            existing_instance = InsurancePaymentDetailMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'receipt_no': receipt_no,
			'pay_type': pay_type,
			'location_id': location_id,
			'uhid': uhid,
			'admission_id': admission_id,
			'patient_type': patient_type,
			'total_payable_amt': total_payable_amt,
			'total_paid_amt': total_paid_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsurancePaymentDetailMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsurancePaymentDetailMain'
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
			'pay_type': pay_type,
			'location_id': location_id,
			'uhid': uhid,
			'admission_id': admission_id,
			'patient_type': patient_type,
			'total_payable_amt': total_payable_amt,
			'total_paid_amt': total_paid_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsurancePaymentDetailMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsurancePaymentDetailMain'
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
     
    except  InsurancePaymentDetailMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_insurancepaymentdetailmain(insurancepaymentdetailmain_id=None):
    """
    Retrieves and serializes a InsurancePaymentDetailMain instance by its ID or all instances if ID is None.
    
    Args:
        InsurancePaymentDetailMain_id (int, optional): ID of the InsurancePaymentDetailMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if insurancepaymentdetailmain_id is not None:
            record = InsurancePaymentDetailMainTemp.objects.get(pk=insurancepaymentdetailmain_id,branch_id=branch_id)
            serializer = InsurancePaymentDetailMainTempSerializer(record).data
        else:
            obj = InsurancePaymentDetailMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InsurancePaymentDetailMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InsurancePaymentDetailMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InsurancePaymentDetailMain')
            live_data = InsurancePaymentDetailMainLiveSerializer(obj, many=True).data
            temp_data = InsurancePaymentDetailMainTempSerializer(obj_pa, many=True).data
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


def view_insurancepaymentdetailmain_single(code):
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

        record = InsurancePaymentDetailMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InsurancePaymentDetailMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_insurancepaymentdetailmain(insurancepaymentdetailmain_id,model_name):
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

        record = InsurancePaymentDetailMainTemp.objects.get(pk=insurancepaymentdetailmain_id,branch_id=branch_id)
        serializer = InsurancePaymentDetailMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'insurancepaymentdetailmain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_insurancepaymentdetailmain(insurancepaymentdetailmain_id,model_name):
    """
    Deletes a InsurancePaymentDetailMain instance with the given ID.
    
    Args:
        insurancepaymentdetailmain_id (int): ID of the InsurancePaymentDetailMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InsurancePaymentDetailMain', insurancepaymentdetailmain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, insurancepaymentdetailmain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=insurancepaymentdetailmain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InsurancePaymentDetailMainLive.objects.get(pk=insurancepaymentdetailmain_id,branch_id=branch_id)
            serializer = InsurancePaymentDetailMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InsurancePaymentDetailMain', insurancepaymentdetailmain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InsurancePaymentDetailMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InsurancePaymentDetailMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_insurancepaymentdetailmain_tempdata(insurancepaymentdetailmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsurancePaymentDetailMainTemp.objects.get(code=insurancepaymentdetailmain_id,branch_id=branch_id)
        serializer = InsurancePaymentDetailMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_insurancepaymentdetailmain_live(insurancepaymentdetailmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsurancePaymentDetailMainLive.objects.get(code=insurancepaymentdetailmain_id,branch_id=branch_id)
        serializer = InsurancePaymentDetailMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InsurancePaymentDetailMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsurancePaymentDetailMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InsurancePaymentDetailMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InsurancePaymentDetailMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsurancePaymentDetailMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InsurancePaymentDetailMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from in_patient.models import *


def create_ipdinsurancechecklistparent(checklist_no, checklist_date, bill_no):
    """
    Creates a IPDInsuranceChecklistParent instance with the provided data.
        Args:
        checklist_no, checklist_date, bill_no: Keyword arguments for IPDInsuranceChecklistParent fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'bill_no': bill_no,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IPDInsuranceChecklistParentTempSerializer(data=data_create)
        serializer_live=IPDInsuranceChecklistParentLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IPDInsuranceChecklistParent'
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

def update_ipdinsurancechecklistparent_temp(code,type,checklist_no=None, checklist_date=None, bill_no=None):
    """
    Updates a IPDInsuranceChecklistParent instance with the provided data.
    
    Args:
        ipdinsurancechecklistparent_id (int): ID of the IPDInsuranceChecklistParent to update.
        checklist_no=None, checklist_date=None, bill_no=None: Keyword arguments for IPDInsuranceChecklistParent fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IPDInsuranceChecklistParent',code):

            existing_instance = IPDInsuranceChecklistParentTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'bill_no': bill_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDInsuranceChecklistParentTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDInsuranceChecklistParent'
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
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'bill_no': bill_no,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDInsuranceChecklistParentTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDInsuranceChecklistParent'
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
     
    except  IPDInsuranceChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdinsurancechecklistparent(ipdinsurancechecklistparent_id=None):
    """
    Retrieves and serializes a IPDInsuranceChecklistParent instance by its ID or all instances if ID is None.
    
    Args:
        IPDInsuranceChecklistParent_id (int, optional): ID of the IPDInsuranceChecklistParent to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdinsurancechecklistparent_id is not None:
            record = IPDInsuranceChecklistParentTemp.objects.get(pk=ipdinsurancechecklistparent_id,branch_id=branch_id)
            serializer = IPDInsuranceChecklistParentTempSerializer(record).data
        else:
            obj = IPDInsuranceChecklistParentLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IPDInsuranceChecklistParent')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IPDInsuranceChecklistParent').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IPDInsuranceChecklistParent')
            live_data = IPDInsuranceChecklistParentLiveSerializer(obj, many=True).data
            temp_data = IPDInsuranceChecklistParentTempSerializer(obj_pa, many=True).data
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


def view_ipdinsurancechecklistparent_single(code):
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

        record = IPDInsuranceChecklistParentLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IPDInsuranceChecklistParentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdinsurancechecklistparent(ipdinsurancechecklistparent_id,model_name):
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

        record = IPDInsuranceChecklistParentTemp.objects.get(pk=ipdinsurancechecklistparent_id,branch_id=branch_id)
        serializer = IPDInsuranceChecklistParentTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdinsurancechecklistparent':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdinsurancechecklistparent(ipdinsurancechecklistparent_id,model_name):
    """
    Deletes a IPDInsuranceChecklistParent instance with the given ID.
    
    Args:
        ipdinsurancechecklistparent_id (int): ID of the IPDInsuranceChecklistParent to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IPDInsuranceChecklistParent', ipdinsurancechecklistparent_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdinsurancechecklistparent_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdinsurancechecklistparent_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IPDInsuranceChecklistParentLive.objects.get(pk=ipdinsurancechecklistparent_id,branch_id=branch_id)
            serializer = IPDInsuranceChecklistParentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IPDInsuranceChecklistParent', ipdinsurancechecklistparent_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IPDInsuranceChecklistParent':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IPDInsuranceChecklistParentLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdinsurancechecklistparent_tempdata(ipdinsurancechecklistparent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDInsuranceChecklistParentTemp.objects.get(code=ipdinsurancechecklistparent_id,branch_id=branch_id)
        serializer = IPDInsuranceChecklistParentTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdinsurancechecklistparent_live(ipdinsurancechecklistparent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDInsuranceChecklistParentLive.objects.get(code=ipdinsurancechecklistparent_id,branch_id=branch_id)
        serializer = IPDInsuranceChecklistParentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IPDInsuranceChecklistParent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDInsuranceChecklistParentTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IPDInsuranceChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IPDInsuranceChecklistParent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDInsuranceChecklistParentLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IPDInsuranceChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_insurancechecklistparent(checklist_no, checklist_date, bill_no, lou_no, claim_no, batch_no, bill_datetime, uhid, bill_amt, net_amt):
    """
    Creates a InsuranceChecklistParent instance with the provided data.
        Args:
        checklist_no, checklist_date, bill_no, lou_no, claim_no, batch_no, bill_datetime, uhid, bill_amt, net_amt: Keyword arguments for InsuranceChecklistParent fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'bill_no': bill_no,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'bill_datetime': bill_datetime,
			'uhid': uhid,
			'bill_amt': bill_amt,
			'net_amt': net_amt,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InsuranceChecklistParentTempSerializer(data=data_create)
        serializer_live=InsuranceChecklistParentLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InsuranceChecklistParent'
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

def update_insurancechecklistparent_temp(code,type,checklist_no=None, checklist_date=None, bill_no=None, lou_no=None, claim_no=None, batch_no=None, bill_datetime=None, uhid=None, bill_amt=None, net_amt=None):
    """
    Updates a InsuranceChecklistParent instance with the provided data.
    
    Args:
        insurancechecklistparent_id (int): ID of the InsuranceChecklistParent to update.
        checklist_no=None, checklist_date=None, bill_no=None, lou_no=None, claim_no=None, batch_no=None, bill_datetime=None, uhid=None, bill_amt=None, net_amt=None: Keyword arguments for InsuranceChecklistParent fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InsuranceChecklistParent',code):

            existing_instance = InsuranceChecklistParentTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'bill_no': bill_no,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'bill_datetime': bill_datetime,
			'uhid': uhid,
			'bill_amt': bill_amt,
			'net_amt': net_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceChecklistParentTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceChecklistParent'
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
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'bill_no': bill_no,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'bill_datetime': bill_datetime,
			'uhid': uhid,
			'bill_amt': bill_amt,
			'net_amt': net_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceChecklistParentTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceChecklistParent'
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
     
    except  InsuranceChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_insurancechecklistparent(insurancechecklistparent_id=None):
    """
    Retrieves and serializes a InsuranceChecklistParent instance by its ID or all instances if ID is None.
    
    Args:
        InsuranceChecklistParent_id (int, optional): ID of the InsuranceChecklistParent to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if insurancechecklistparent_id is not None:
            record = InsuranceChecklistParentTemp.objects.get(pk=insurancechecklistparent_id,branch_id=branch_id)
            serializer = InsuranceChecklistParentTempSerializer(record).data
        else:
            obj = InsuranceChecklistParentLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InsuranceChecklistParent')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InsuranceChecklistParent').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InsuranceChecklistParent')
            live_data = InsuranceChecklistParentLiveSerializer(obj, many=True).data
            temp_data = InsuranceChecklistParentTempSerializer(obj_pa, many=True).data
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


def view_insurancechecklistparent_single(code):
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

        record = InsuranceChecklistParentLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InsuranceChecklistParentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_insurancechecklistparent(insurancechecklistparent_id,model_name):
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

        record = InsuranceChecklistParentTemp.objects.get(pk=insurancechecklistparent_id,branch_id=branch_id)
        serializer = InsuranceChecklistParentTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'insurancechecklistparent':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_insurancechecklistparent(insurancechecklistparent_id,model_name):
    """
    Deletes a InsuranceChecklistParent instance with the given ID.
    
    Args:
        insurancechecklistparent_id (int): ID of the InsuranceChecklistParent to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InsuranceChecklistParent', insurancechecklistparent_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, insurancechecklistparent_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=insurancechecklistparent_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InsuranceChecklistParentLive.objects.get(pk=insurancechecklistparent_id,branch_id=branch_id)
            serializer = InsuranceChecklistParentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InsuranceChecklistParent', insurancechecklistparent_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InsuranceChecklistParent':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InsuranceChecklistParentLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_insurancechecklistparent_tempdata(insurancechecklistparent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceChecklistParentTemp.objects.get(code=insurancechecklistparent_id,branch_id=branch_id)
        serializer = InsuranceChecklistParentTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_insurancechecklistparent_live(insurancechecklistparent_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceChecklistParentLive.objects.get(code=insurancechecklistparent_id,branch_id=branch_id)
        serializer = InsuranceChecklistParentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InsuranceChecklistParent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceChecklistParentTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InsuranceChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InsuranceChecklistParent(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceChecklistParentLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InsuranceChecklistParentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_insuranceraisingqueries(bill_no, bill_datetime, uhid, bill_amt, net_amt, question, answer):
    """
    Creates a InsuranceRaisingQueries instance with the provided data.
        Args:
        bill_no, bill_datetime, uhid, bill_amt, net_amt, question, answer: Keyword arguments for InsuranceRaisingQueries fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'bill_no': bill_no,
			'bill_datetime': bill_datetime,
			'uhid': uhid,
			'bill_amt': bill_amt,
			'net_amt': net_amt,
			'question': question,
			'answer': answer,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InsuranceRaisingQueriesTempSerializer(data=data_create)
        serializer_live=InsuranceRaisingQueriesLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InsuranceRaisingQueries'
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

def update_insuranceraisingqueries_temp(code,type,bill_no=None, bill_datetime=None, uhid=None, bill_amt=None, net_amt=None, question=None, answer=None):
    """
    Updates a InsuranceRaisingQueries instance with the provided data.
    
    Args:
        insuranceraisingqueries_id (int): ID of the InsuranceRaisingQueries to update.
        bill_no=None, bill_datetime=None, uhid=None, bill_amt=None, net_amt=None, question=None, answer=None: Keyword arguments for InsuranceRaisingQueries fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InsuranceRaisingQueries',code):

            existing_instance = InsuranceRaisingQueriesTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'bill_no': bill_no,
			'bill_datetime': bill_datetime,
			'uhid': uhid,
			'bill_amt': bill_amt,
			'net_amt': net_amt,
			'question': question,
			'answer': answer,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceRaisingQueriesTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceRaisingQueries'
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
                data={'bill_no': bill_no,
			'bill_datetime': bill_datetime,
			'uhid': uhid,
			'bill_amt': bill_amt,
			'net_amt': net_amt,
			'question': question,
			'answer': answer,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceRaisingQueriesTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceRaisingQueries'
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
     
    except  InsuranceRaisingQueriesTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_insuranceraisingqueries(insuranceraisingqueries_id=None):
    """
    Retrieves and serializes a InsuranceRaisingQueries instance by its ID or all instances if ID is None.
    
    Args:
        InsuranceRaisingQueries_id (int, optional): ID of the InsuranceRaisingQueries to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if insuranceraisingqueries_id is not None:
            record = InsuranceRaisingQueriesTemp.objects.get(pk=insuranceraisingqueries_id,branch_id=branch_id)
            serializer = InsuranceRaisingQueriesTempSerializer(record).data
        else:
            obj = InsuranceRaisingQueriesLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InsuranceRaisingQueries')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InsuranceRaisingQueries').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InsuranceRaisingQueries')
            live_data = InsuranceRaisingQueriesLiveSerializer(obj, many=True).data
            temp_data = InsuranceRaisingQueriesTempSerializer(obj_pa, many=True).data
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


def view_insuranceraisingqueries_single(code):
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

        record = InsuranceRaisingQueriesLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InsuranceRaisingQueriesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_insuranceraisingqueries(insuranceraisingqueries_id,model_name):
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

        record = InsuranceRaisingQueriesTemp.objects.get(pk=insuranceraisingqueries_id,branch_id=branch_id)
        serializer = InsuranceRaisingQueriesTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'insuranceraisingqueries':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_insuranceraisingqueries(insuranceraisingqueries_id,model_name):
    """
    Deletes a InsuranceRaisingQueries instance with the given ID.
    
    Args:
        insuranceraisingqueries_id (int): ID of the InsuranceRaisingQueries to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InsuranceRaisingQueries', insuranceraisingqueries_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, insuranceraisingqueries_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=insuranceraisingqueries_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InsuranceRaisingQueriesLive.objects.get(pk=insuranceraisingqueries_id,branch_id=branch_id)
            serializer = InsuranceRaisingQueriesLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InsuranceRaisingQueries', insuranceraisingqueries_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InsuranceRaisingQueries':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InsuranceRaisingQueriesLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_insuranceraisingqueries_tempdata(insuranceraisingqueries_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceRaisingQueriesTemp.objects.get(code=insuranceraisingqueries_id,branch_id=branch_id)
        serializer = InsuranceRaisingQueriesTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_insuranceraisingqueries_live(insuranceraisingqueries_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceRaisingQueriesLive.objects.get(code=insuranceraisingqueries_id,branch_id=branch_id)
        serializer = InsuranceRaisingQueriesLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InsuranceRaisingQueries(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceRaisingQueriesTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InsuranceRaisingQueriesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InsuranceRaisingQueries(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceRaisingQueriesLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InsuranceRaisingQueriesTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_insurancepaymentbilldetail(receipt_no, bill_id, claim_amount, paid_amount):
    """
    Creates a InsurancePaymentBillDetail instance with the provided data.
        Args:
        receipt_no, bill_id, claim_amount, paid_amount: Keyword arguments for InsurancePaymentBillDetail fields.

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
			'bill_id': bill_id,
			'claim_amount': claim_amount,
			'paid_amount': paid_amount,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InsurancePaymentBillDetailTempSerializer(data=data_create)
        serializer_live=InsurancePaymentBillDetailLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InsurancePaymentBillDetail'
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

def update_insurancepaymentbilldetail_temp(code,type,receipt_no=None, bill_id=None, claim_amount=None, paid_amount=None):
    """
    Updates a InsurancePaymentBillDetail instance with the provided data.
    
    Args:
        insurancepaymentbilldetail_id (int): ID of the InsurancePaymentBillDetail to update.
        receipt_no=None, bill_id=None, claim_amount=None, paid_amount=None: Keyword arguments for InsurancePaymentBillDetail fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InsurancePaymentBillDetail',code):

            existing_instance = InsurancePaymentBillDetailTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'receipt_no': receipt_no,
			'bill_id': bill_id,
			'claim_amount': claim_amount,
			'paid_amount': paid_amount,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsurancePaymentBillDetailTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsurancePaymentBillDetail'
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
			'bill_id': bill_id,
			'claim_amount': claim_amount,
			'paid_amount': paid_amount,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsurancePaymentBillDetailTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsurancePaymentBillDetail'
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
     
    except  InsurancePaymentBillDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_insurancepaymentbilldetail(insurancepaymentbilldetail_id=None):
    """
    Retrieves and serializes a InsurancePaymentBillDetail instance by its ID or all instances if ID is None.
    
    Args:
        InsurancePaymentBillDetail_id (int, optional): ID of the InsurancePaymentBillDetail to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if insurancepaymentbilldetail_id is not None:
            record = InsurancePaymentBillDetailTemp.objects.get(pk=insurancepaymentbilldetail_id,branch_id=branch_id)
            serializer = InsurancePaymentBillDetailTempSerializer(record).data
        else:
            obj = InsurancePaymentBillDetailLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InsurancePaymentBillDetail')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InsurancePaymentBillDetail').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InsurancePaymentBillDetail')
            live_data = InsurancePaymentBillDetailLiveSerializer(obj, many=True).data
            temp_data = InsurancePaymentBillDetailTempSerializer(obj_pa, many=True).data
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


def view_insurancepaymentbilldetail_single(code):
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

        record = InsurancePaymentBillDetailLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InsurancePaymentBillDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_insurancepaymentbilldetail(insurancepaymentbilldetail_id,model_name):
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

        record = InsurancePaymentBillDetailTemp.objects.get(pk=insurancepaymentbilldetail_id,branch_id=branch_id)
        serializer = InsurancePaymentBillDetailTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'insurancepaymentbilldetail':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_insurancepaymentbilldetail(insurancepaymentbilldetail_id,model_name):
    """
    Deletes a InsurancePaymentBillDetail instance with the given ID.
    
    Args:
        insurancepaymentbilldetail_id (int): ID of the InsurancePaymentBillDetail to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InsurancePaymentBillDetail', insurancepaymentbilldetail_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, insurancepaymentbilldetail_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=insurancepaymentbilldetail_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InsurancePaymentBillDetailLive.objects.get(pk=insurancepaymentbilldetail_id,branch_id=branch_id)
            serializer = InsurancePaymentBillDetailLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InsurancePaymentBillDetail', insurancepaymentbilldetail_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InsurancePaymentBillDetail':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InsurancePaymentBillDetailLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_insurancepaymentbilldetail_tempdata(insurancepaymentbilldetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsurancePaymentBillDetailTemp.objects.get(code=insurancepaymentbilldetail_id,branch_id=branch_id)
        serializer = InsurancePaymentBillDetailTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_insurancepaymentbilldetail_live(insurancepaymentbilldetail_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsurancePaymentBillDetailLive.objects.get(code=insurancepaymentbilldetail_id,branch_id=branch_id)
        serializer = InsurancePaymentBillDetailLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InsurancePaymentBillDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsurancePaymentBillDetailTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InsurancePaymentBillDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InsurancePaymentBillDetail(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsurancePaymentBillDetailLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InsurancePaymentBillDetailTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_insurancechecklistmaster(checklist_name, description):
    """
    Creates a InsuranceCheckListMaster instance with the provided data.
        Args:
        checklist_name, description: Keyword arguments for InsuranceCheckListMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'checklist_name': checklist_name,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InsuranceCheckListMasterTempSerializer(data=data_create)
        serializer_live=InsuranceCheckListMasterLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InsuranceCheckListMaster'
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

def update_insurancechecklistmaster_temp(code,type,checklist_name=None, description=None):
    """
    Updates a InsuranceCheckListMaster instance with the provided data.
    
    Args:
        insurancechecklistmaster_id (int): ID of the InsuranceCheckListMaster to update.
        checklist_name=None, description=None: Keyword arguments for InsuranceCheckListMaster fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InsuranceCheckListMaster',code):

            existing_instance = InsuranceCheckListMasterTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'checklist_name': checklist_name,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceCheckListMasterTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceCheckListMaster'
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
                data={'checklist_name': checklist_name,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceCheckListMasterTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceCheckListMaster'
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
     
    except  InsuranceCheckListMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_insurancechecklistmaster(insurancechecklistmaster_id=None):
    """
    Retrieves and serializes a InsuranceCheckListMaster instance by its ID or all instances if ID is None.
    
    Args:
        InsuranceCheckListMaster_id (int, optional): ID of the InsuranceCheckListMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if insurancechecklistmaster_id is not None:
            record = InsuranceCheckListMasterTemp.objects.get(pk=insurancechecklistmaster_id,branch_id=branch_id)
            serializer = InsuranceCheckListMasterTempSerializer(record).data
        else:
            obj = InsuranceCheckListMasterLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InsuranceCheckListMaster')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InsuranceCheckListMaster').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InsuranceCheckListMaster')
            live_data = InsuranceCheckListMasterLiveSerializer(obj, many=True).data
            temp_data = InsuranceCheckListMasterTempSerializer(obj_pa, many=True).data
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


def view_insurancechecklistmaster_single(code):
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

        record = InsuranceCheckListMasterLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InsuranceCheckListMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_insurancechecklistmaster(insurancechecklistmaster_id,model_name):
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

        record = InsuranceCheckListMasterTemp.objects.get(pk=insurancechecklistmaster_id,branch_id=branch_id)
        serializer = InsuranceCheckListMasterTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'insurancechecklistmaster':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_insurancechecklistmaster(insurancechecklistmaster_id,model_name):
    """
    Deletes a InsuranceCheckListMaster instance with the given ID.
    
    Args:
        insurancechecklistmaster_id (int): ID of the InsuranceCheckListMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InsuranceCheckListMaster', insurancechecklistmaster_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, insurancechecklistmaster_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=insurancechecklistmaster_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InsuranceCheckListMasterLive.objects.get(pk=insurancechecklistmaster_id,branch_id=branch_id)
            serializer = InsuranceCheckListMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InsuranceCheckListMaster', insurancechecklistmaster_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InsuranceCheckListMaster':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InsuranceCheckListMasterLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_insurancechecklistmaster_tempdata(insurancechecklistmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceCheckListMasterTemp.objects.get(code=insurancechecklistmaster_id,branch_id=branch_id)
        serializer = InsuranceCheckListMasterTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_insurancechecklistmaster_live(insurancechecklistmaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceCheckListMasterLive.objects.get(code=insurancechecklistmaster_id,branch_id=branch_id)
        serializer = InsuranceCheckListMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InsuranceCheckListMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceCheckListMasterTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InsuranceCheckListMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InsuranceCheckListMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceCheckListMasterLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InsuranceCheckListMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_ipdinsurancechecklistchild(checklist_no, checklist_date, document_name, prepare_status):
    """
    Creates a IPDInsuranceChecklistChild instance with the provided data.
        Args:
        checklist_no, checklist_date, document_name, prepare_status: Keyword arguments for IPDInsuranceChecklistChild fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'document_name': document_name,
			'prepare_status': prepare_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IPDInsuranceChecklistChildTempSerializer(data=data_create)
        serializer_live=IPDInsuranceChecklistChildLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IPDInsuranceChecklistChild'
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

def update_ipdinsurancechecklistchild_temp(code,type,checklist_no=None, checklist_date=None, document_name=None, prepare_status=None):
    """
    Updates a IPDInsuranceChecklistChild instance with the provided data.
    
    Args:
        ipdinsurancechecklistchild_id (int): ID of the IPDInsuranceChecklistChild to update.
        checklist_no=None, checklist_date=None, document_name=None, prepare_status=None: Keyword arguments for IPDInsuranceChecklistChild fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IPDInsuranceChecklistChild',code):

            existing_instance = IPDInsuranceChecklistChildTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'document_name': document_name,
			'prepare_status': prepare_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDInsuranceChecklistChildTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDInsuranceChecklistChild'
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
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'document_name': document_name,
			'prepare_status': prepare_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IPDInsuranceChecklistChildTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IPDInsuranceChecklistChild'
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
     
    except  IPDInsuranceChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_ipdinsurancechecklistchild(ipdinsurancechecklistchild_id=None):
    """
    Retrieves and serializes a IPDInsuranceChecklistChild instance by its ID or all instances if ID is None.
    
    Args:
        IPDInsuranceChecklistChild_id (int, optional): ID of the IPDInsuranceChecklistChild to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if ipdinsurancechecklistchild_id is not None:
            record = IPDInsuranceChecklistChildTemp.objects.get(pk=ipdinsurancechecklistchild_id,branch_id=branch_id)
            serializer = IPDInsuranceChecklistChildTempSerializer(record).data
        else:
            obj = IPDInsuranceChecklistChildLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IPDInsuranceChecklistChild')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IPDInsuranceChecklistChild').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IPDInsuranceChecklistChild')
            live_data = IPDInsuranceChecklistChildLiveSerializer(obj, many=True).data
            temp_data = IPDInsuranceChecklistChildTempSerializer(obj_pa, many=True).data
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


def view_ipdinsurancechecklistchild_single(code):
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

        record = IPDInsuranceChecklistChildLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IPDInsuranceChecklistChildLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_ipdinsurancechecklistchild(ipdinsurancechecklistchild_id,model_name):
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

        record = IPDInsuranceChecklistChildTemp.objects.get(pk=ipdinsurancechecklistchild_id,branch_id=branch_id)
        serializer = IPDInsuranceChecklistChildTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'ipdinsurancechecklistchild':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_ipdinsurancechecklistchild(ipdinsurancechecklistchild_id,model_name):
    """
    Deletes a IPDInsuranceChecklistChild instance with the given ID.
    
    Args:
        ipdinsurancechecklistchild_id (int): ID of the IPDInsuranceChecklistChild to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IPDInsuranceChecklistChild', ipdinsurancechecklistchild_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, ipdinsurancechecklistchild_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=ipdinsurancechecklistchild_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IPDInsuranceChecklistChildLive.objects.get(pk=ipdinsurancechecklistchild_id,branch_id=branch_id)
            serializer = IPDInsuranceChecklistChildLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IPDInsuranceChecklistChild', ipdinsurancechecklistchild_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IPDInsuranceChecklistChild':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IPDInsuranceChecklistChildLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_ipdinsurancechecklistchild_tempdata(ipdinsurancechecklistchild_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDInsuranceChecklistChildTemp.objects.get(code=ipdinsurancechecklistchild_id,branch_id=branch_id)
        serializer = IPDInsuranceChecklistChildTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_ipdinsurancechecklistchild_live(ipdinsurancechecklistchild_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IPDInsuranceChecklistChildLive.objects.get(code=ipdinsurancechecklistchild_id,branch_id=branch_id)
        serializer = IPDInsuranceChecklistChildLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IPDInsuranceChecklistChild(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDInsuranceChecklistChildTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IPDInsuranceChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IPDInsuranceChecklistChild(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IPDInsuranceChecklistChildLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IPDInsuranceChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_insurancechecklistchild(checklist_no, checklist_date, document_name, prepare_status):
    """
    Creates a InsuranceChecklistChild instance with the provided data.
        Args:
        checklist_no, checklist_date, document_name, prepare_status: Keyword arguments for InsuranceChecklistChild fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'document_name': document_name,
			'prepare_status': prepare_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = InsuranceChecklistChildTempSerializer(data=data_create)
        serializer_live=InsuranceChecklistChildLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='InsuranceChecklistChild'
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

def update_insurancechecklistchild_temp(code,type,checklist_no=None, checklist_date=None, document_name=None, prepare_status=None):
    """
    Updates a InsuranceChecklistChild instance with the provided data.
    
    Args:
        insurancechecklistchild_id (int): ID of the InsuranceChecklistChild to update.
        checklist_no=None, checklist_date=None, document_name=None, prepare_status=None: Keyword arguments for InsuranceChecklistChild fields to update.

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

        if  is_have_permission(request,APP_NAME, 'InsuranceChecklistChild',code):

            existing_instance = InsuranceChecklistChildTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'document_name': document_name,
			'prepare_status': prepare_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceChecklistChildTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceChecklistChild'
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
                data={'checklist_no': checklist_no,
			'checklist_date': checklist_date,
			'document_name': document_name,
			'prepare_status': prepare_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = InsuranceChecklistChildTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='InsuranceChecklistChild'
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
     
    except  InsuranceChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_insurancechecklistchild(insurancechecklistchild_id=None):
    """
    Retrieves and serializes a InsuranceChecklistChild instance by its ID or all instances if ID is None.
    
    Args:
        InsuranceChecklistChild_id (int, optional): ID of the InsuranceChecklistChild to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if insurancechecklistchild_id is not None:
            record = InsuranceChecklistChildTemp.objects.get(pk=insurancechecklistchild_id,branch_id=branch_id)
            serializer = InsuranceChecklistChildTempSerializer(record).data
        else:
            obj = InsuranceChecklistChildLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='InsuranceChecklistChild')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'InsuranceChecklistChild').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'InsuranceChecklistChild')
            live_data = InsuranceChecklistChildLiveSerializer(obj, many=True).data
            temp_data = InsuranceChecklistChildTempSerializer(obj_pa, many=True).data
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


def view_insurancechecklistchild_single(code):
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

        record = InsuranceChecklistChildLive.objects.get(pk=code,branch_id=branch_id)
        serializer = InsuranceChecklistChildLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_insurancechecklistchild(insurancechecklistchild_id,model_name):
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

        record = InsuranceChecklistChildTemp.objects.get(pk=insurancechecklistchild_id,branch_id=branch_id)
        serializer = InsuranceChecklistChildTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'insurancechecklistchild':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_insurancechecklistchild(insurancechecklistchild_id,model_name):
    """
    Deletes a InsuranceChecklistChild instance with the given ID.
    
    Args:
        insurancechecklistchild_id (int): ID of the InsuranceChecklistChild to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'InsuranceChecklistChild', insurancechecklistchild_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, insurancechecklistchild_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=insurancechecklistchild_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = InsuranceChecklistChildLive.objects.get(pk=insurancechecklistchild_id,branch_id=branch_id)
            serializer = InsuranceChecklistChildLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'InsuranceChecklistChild', insurancechecklistchild_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'InsuranceChecklistChild':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except InsuranceChecklistChildLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_insurancechecklistchild_tempdata(insurancechecklistchild_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceChecklistChildTemp.objects.get(code=insurancechecklistchild_id,branch_id=branch_id)
        serializer = InsuranceChecklistChildTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_insurancechecklistchild_live(insurancechecklistchild_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = InsuranceChecklistChildLive.objects.get(code=insurancechecklistchild_id,branch_id=branch_id)
        serializer = InsuranceChecklistChildLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_InsuranceChecklistChild(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceChecklistChildTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except InsuranceChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_InsuranceChecklistChild(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=InsuranceChecklistChildLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except InsuranceChecklistChildTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")



