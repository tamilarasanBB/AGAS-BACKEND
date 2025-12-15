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
from registration.serializers import *

APP_NAME = __name__.split('.')[0]



#add foreign key import model.


def create_accesssiteinfection(access_site_infection, description):
    """
    Creates a AccessSiteInfection instance with the provided data.
        Args:
        access_site_infection, description: Keyword arguments for AccessSiteInfection fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'access_site_infection': access_site_infection,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AccessSiteInfectionTempSerializer(data=data_create)
        serializer_live=AccessSiteInfectionLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AccessSiteInfection'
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

def update_accesssiteinfection_temp(code,type,access_site_infection=None, description=None):
    """
    Updates a AccessSiteInfection instance with the provided data.
    
    Args:
        accesssiteinfection_id (int): ID of the AccessSiteInfection to update.
        access_site_infection=None, description=None: Keyword arguments for AccessSiteInfection fields to update.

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

        if  is_have_permission(request,APP_NAME, 'AccessSiteInfection',code):

            existing_instance = AccessSiteInfectionTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'access_site_infection': access_site_infection,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AccessSiteInfectionTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AccessSiteInfection'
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
                data={'access_site_infection': access_site_infection,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AccessSiteInfectionTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AccessSiteInfection'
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
     
    except  AccessSiteInfectionTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_accesssiteinfection(accesssiteinfection_id=None):
    """
    Retrieves and serializes a AccessSiteInfection instance by its ID or all instances if ID is None.
    
    Args:
        AccessSiteInfection_id (int, optional): ID of the AccessSiteInfection to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if accesssiteinfection_id is not None:
            record = AccessSiteInfectionTemp.objects.get(pk=accesssiteinfection_id,branch_id=branch_id)
            serializer = AccessSiteInfectionTempSerializer(record).data
        else:
            obj = AccessSiteInfectionLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AccessSiteInfection')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AccessSiteInfection').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AccessSiteInfection')
            live_data = AccessSiteInfectionLiveSerializer(obj, many=True).data
            temp_data = AccessSiteInfectionTempSerializer(obj_pa, many=True).data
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


def view_accesssiteinfection_single(code):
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

        record = AccessSiteInfectionLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AccessSiteInfectionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_accesssiteinfection(accesssiteinfection_id,model_name):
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

        record = AccessSiteInfectionTemp.objects.get(pk=accesssiteinfection_id,branch_id=branch_id)
        serializer = AccessSiteInfectionTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'accesssiteinfection':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_accesssiteinfection(accesssiteinfection_id,model_name):
    """
    Deletes a AccessSiteInfection instance with the given ID.
    
    Args:
        accesssiteinfection_id (int): ID of the AccessSiteInfection to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AccessSiteInfection', accesssiteinfection_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, accesssiteinfection_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=accesssiteinfection_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AccessSiteInfectionLive.objects.get(pk=accesssiteinfection_id,branch_id=branch_id)
            serializer = AccessSiteInfectionLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AccessSiteInfection', accesssiteinfection_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AccessSiteInfection':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AccessSiteInfectionLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_accesssiteinfection_tempdata(accesssiteinfection_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AccessSiteInfectionTemp.objects.get(code=accesssiteinfection_id,branch_id=branch_id)
        serializer = AccessSiteInfectionTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_accesssiteinfection_live(accesssiteinfection_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AccessSiteInfectionLive.objects.get(code=accesssiteinfection_id,branch_id=branch_id)
        serializer = AccessSiteInfectionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AccessSiteInfection(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AccessSiteInfectionTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AccessSiteInfectionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AccessSiteInfection(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AccessSiteInfectionLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AccessSiteInfectionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_adddrugsdialysis(uhid, visit_id, medicine_name, rout, dosage_pr_adm, remark, batch_no, expiry_date, quantity, administered_by, doctor):
    """
    Creates a AddDrugsDialysis instance with the provided data.
        Args:
        uhid, visit_id, medicine_name, rout, dosage_pr_adm, remark, batch_no, expiry_date, quantity, administered_by, doctor: Keyword arguments for AddDrugsDialysis fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        
        data={'uhid': record.code,
			'visit_id': record1.code,
			'medicine_name': medicine_name,
			'rout': rout,
			'dosage_pr_adm': dosage_pr_adm,
			'remark': remark,
			'batch_no': batch_no,
			'expiry_date': expiry_date,
			'quantity': quantity,
			'administered_by': administered_by,
			'doctor': doctor,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AddDrugsDialysisTempSerializer(data=data_create)
        serializer_live=AddDrugsDialysisLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AddDrugsDialysis'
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

def update_adddrugsdialysis_temp(code,type,uhid=None, visit_id=None, medicine_name=None, rout=None, dosage_pr_adm=None, remark=None, batch_no=None, expiry_date=None, quantity=None, administered_by=None, doctor=None):
    """
    Updates a AddDrugsDialysis instance with the provided data.
    
    Args:
        adddrugsdialysis_id (int): ID of the AddDrugsDialysis to update.
        uhid=None, visit_id=None, medicine_name=None, rout=None, dosage_pr_adm=None, remark=None, batch_no=None, expiry_date=None, quantity=None, administered_by=None, doctor=None: Keyword arguments for AddDrugsDialysis fields to update.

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

        if  is_have_permission(request,APP_NAME, 'AddDrugsDialysis',code):

            existing_instance = AddDrugsDialysisTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'medicine_name': medicine_name,
			'rout': rout,
			'dosage_pr_adm': dosage_pr_adm,
			'remark': remark,
			'batch_no': batch_no,
			'expiry_date': expiry_date,
			'quantity': quantity,
			'administered_by': administered_by,
			'doctor': doctor,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AddDrugsDialysisTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AddDrugsDialysis'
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
			'medicine_name': medicine_name,
			'rout': rout,
			'dosage_pr_adm': dosage_pr_adm,
			'remark': remark,
			'batch_no': batch_no,
			'expiry_date': expiry_date,
			'quantity': quantity,
			'administered_by': administered_by,
			'doctor': doctor,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AddDrugsDialysisTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AddDrugsDialysis'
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
     
    except  AddDrugsDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_adddrugsdialysis(adddrugsdialysis_id=None,uhid=None,visit_id=None):
    """
    Retrieves and serializes a AddDrugsDialysis instance by its ID or all instances if ID is None.
    
    Args:
        AddDrugsDialysis_id (int, optional): ID of the AddDrugsDialysis to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id




        if adddrugsdialysis_id is not None:
            record = AddDrugsDialysisTemp.objects.get(pk=adddrugsdialysis_id,branch_id=branch_id)
            serializer = AddDrugsDialysisTempSerializer(record).data
        elif uhid is not None and visit_id is not None:
            record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
            record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
            record = AddDrugsDialysisLive.objects.filter(uhid=record.code,visit_id=record1.code,branch_id=branch_id)
            print("recorddddddddd",record)
            serializer = AddDrugsDialysisLiveViewSerializer(record,many=True).data
            print('serialall',serializer)
        else:
            obj = AddDrugsDialysisLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AddDrugsDialysis')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AddDrugsDialysis').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AddDrugsDialysis')
            live_data = AddDrugsDialysisLiveViewSerializer(obj, many=True).data
            temp_data = AddDrugsDialysisTempSerializer(obj_pa, many=True).data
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


def view_adddrugsdialysis_single(code=None,uhid=None,visit_id=None):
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
        
        record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)

        record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        if uhid and visit_id is not None:
            record = AddDrugsDialysisLive.objects.filter(uhid=record2.code,visit_id=record3.code,branch_id=branch_id).last()
            print("recorddd==============",record)
            serializer = AddDrugsDialysisLiveSerializer(record).data
            print("serializer============",serializer)

            return success(serializer)
        else:
            record = AddDrugsDialysisLive.objects.get(pk=code,branch_id=branch_id)
            serializer = AddDrugsDialysisLiveSerializer(record).data   
            return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    
############################################################not_reg


def pa_adddrugsdialysis(adddrugsdialysis_id,model_name):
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

        record = AddDrugsDialysisTemp.objects.get(pk=adddrugsdialysis_id,branch_id=branch_id)
        serializer = AddDrugsDialysisTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'adddrugsdialysis':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_adddrugsdialysis(adddrugsdialysis_id,model_name):
    """
    Deletes a AddDrugsDialysis instance with the given ID.
    
    Args:
        adddrugsdialysis_id (int): ID of the AddDrugsDialysis to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AddDrugsDialysis', adddrugsdialysis_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, adddrugsdialysis_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=adddrugsdialysis_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AddDrugsDialysisLive.objects.get(pk=adddrugsdialysis_id,branch_id=branch_id)
            serializer = AddDrugsDialysisLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AddDrugsDialysis', adddrugsdialysis_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AddDrugsDialysis':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AddDrugsDialysisLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_adddrugsdialysis_tempdata(adddrugsdialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AddDrugsDialysisTemp.objects.get(code=adddrugsdialysis_id,branch_id=branch_id)
        serializer = AddDrugsDialysisTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_adddrugsdialysis_live(adddrugsdialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AddDrugsDialysisLive.objects.get(code=adddrugsdialysis_id,branch_id=branch_id)
        serializer = AddDrugsDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AddDrugsDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AddDrugsDialysisTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AddDrugsDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AddDrugsDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AddDrugsDialysisLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AddDrugsDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_intradialysisperhourinput(uhid, visit_id, time, bp_mmhg1, bp_mmhg2, bp_time, pulse, total_uf_removal, uf_rate, blood_pump_flow_rate, heparine_pump_infusion_rate, dialysate_temp, conductivity, venus_pressure, dialysate_pressure, tmp, dialysis_time, dialysis_flow_rate, remark, sign):
    """
    Creates a IntraDialysisPerHourInput instance with the provided data.
        Args:
        uhid, visit_id, time, bp_mmhg1, bp_mmhg2, bp_time, pulse, total_uf_removal, uf_rate, blood_pump_flow_rate, heparine_pump_infusion_rate, dialysate_temp, conductivity, venus_pressure, dialysate_pressure, tmp, dialysis_time, dialysis_flow_rate, remark, sign: Keyword arguments for IntraDialysisPerHourInput fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        

        data={'uhid': record.code,
			'visit_id': record1.code,
            'time': time,
			'bp_mmhg1': bp_mmhg1,
			'bp_mmhg2': bp_mmhg2,
			'bp_time': bp_time,
			'pulse': pulse,
			'total_uf_removal': total_uf_removal,
			'uf_rate': uf_rate,
			'blood_pump_flow_rate': blood_pump_flow_rate,
			'heparine_pump_infusion_rate': heparine_pump_infusion_rate,
			'dialysate_temp': dialysate_temp,
			'conductivity': conductivity,
			'venus_pressure': venus_pressure,
			'dialysate_pressure': dialysate_pressure,
			'tmp': tmp,
			'dialysis_time': dialysis_time,
			'dialysis_flow_rate': dialysis_flow_rate,
			'remark': remark,
			'sign': sign,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IntraDialysisPerHourInputTempSerializer(data=data_create)
        serializer_live=IntraDialysisPerHourInputLiveSerializer(data=data)
        
        # Validate and save the serializer data
        print("-----------------------------serializer_live.is_valid()",serializer_live.is_valid())
        print("-----------------------------serializer_temp.is_valid()",serializer_temp.is_valid())

        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='IntraDialysisPerHourInput'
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

def update_intradialysisperhourinput_temp(code,type,uhid=None, visit_id=None, time=None, bp_mmhg1=None, bp_mmhg2=None, bp_time=None, pulse=None, total_uf_removal=None, uf_rate=None, blood_pump_flow_rate=None, heparine_pump_infusion_rate=None, dialysate_temp=None, conductivity=None, venus_pressure=None, dialysate_pressure=None, tmp=None, dialysis_time=None, dialysis_flow_rate=None, remark=None, sign=None):
    """
    Updates a IntraDialysisPerHourInput instance with the provided data.
    
    Args:
        intradialysisperhourinput_id (int): ID of the IntraDialysisPerHourInput to update.
        uhid=None, visit_id=None, time=None, bp_mmhg1=None, bp_mmhg2=None, bp_time=None, pulse=None, total_uf_removal=None, uf_rate=None, blood_pump_flow_rate=None, heparine_pump_infusion_rate=None, dialysate_temp=None, conductivity=None, venus_pressure=None, dialysate_pressure=None, tmp=None, dialysis_time=None, dialysis_flow_rate=None, remark=None, sign=None: Keyword arguments for IntraDialysisPerHourInput fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IntraDialysisPerHourInput',code):

            existing_instance = IntraDialysisPerHourInputTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'time': time,
			'bp_mmhg1': bp_mmhg1,
			'bp_mmhg2': bp_mmhg2,
			'bp_time': bp_time,
			'pulse': pulse,
			'total_uf_removal': total_uf_removal,
			'uf_rate': uf_rate,
			'blood_pump_flow_rate': blood_pump_flow_rate,
			'heparine_pump_infusion_rate': heparine_pump_infusion_rate,
			'dialysate_temp': dialysate_temp,
			'conductivity': conductivity,
			'venus_pressure': venus_pressure,
			'dialysate_pressure': dialysate_pressure,
			'tmp': tmp,
			'dialysis_time': dialysis_time,
			'dialysis_flow_rate': dialysis_flow_rate,
			'remark': remark,
			'sign': sign,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IntraDialysisPerHourInputTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IntraDialysisPerHourInput'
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
			'time': time,
			'bp_mmhg1': bp_mmhg1,
			'bp_mmhg2': bp_mmhg2,
			'bp_time': bp_time,
			'pulse': pulse,
			'total_uf_removal': total_uf_removal,
			'uf_rate': uf_rate,
			'blood_pump_flow_rate': blood_pump_flow_rate,
			'heparine_pump_infusion_rate': heparine_pump_infusion_rate,
			'dialysate_temp': dialysate_temp,
			'conductivity': conductivity,
			'venus_pressure': venus_pressure,
			'dialysate_pressure': dialysate_pressure,
			'tmp': tmp,
			'dialysis_time': dialysis_time,
			'dialysis_flow_rate': dialysis_flow_rate,
			'remark': remark,
			'sign': sign,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IntraDialysisPerHourInputTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IntraDialysisPerHourInput'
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
     
    except  IntraDialysisPerHourInputTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_intradialysisperhourinput(intradialysisperhourinput_id=None,uhid=None,visit_id=None):
    """
    Retrieves and serializes a IntraDialysisPerHourInput instance by its ID or all instances if ID is None.
    
    Args:
        IntraDialysisPerHourInput_id (int, optional): ID of the IntraDialysisPerHourInput to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        uh = PatientsRegistrationsAllInOneLive.objects.filter(uhid=uhid,branch_id=branch_id).last()
        vis = PatientVisitMainsLive.objects.filter(visit_id=visit_id,branch_id=branch_id).last()

        if intradialysisperhourinput_id is not None:
            record = IntraDialysisPerHourInputTemp.objects.get(pk=intradialysisperhourinput_id,branch_id=branch_id)
            serializer = IntraDialysisPerHourInputTempSerializer(record).data
        elif uhid is not None and visit_id is not None:
            record = IntraDialysisPerHourInputLive.objects.filter(uhid=uh.code,visit_id=vis.code,is_deactivate=False,branch_id=branch_id)
            print('objjjjjjjjjjjj',record)
            serializer = IntraDialysisPerHourInputLiveSerializer(record, many=True).data
        else:
            obj = IntraDialysisPerHourInputLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IntraDialysisPerHourInput')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IntraDialysisPerHourInput').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IntraDialysisPerHourInput')
            live_data = IntraDialysisPerHourInputLiveSerializer(obj, many=True).data
            temp_data = IntraDialysisPerHourInputTempSerializer(obj_pa, many=True).data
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


def view_intradialysisperhourinput_single(code=None,uhid=None,visit_id=None):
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
        record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        if uhid and visit_id is not None:
            record = IntraDialysisPerHourInputLive.objects.filter(uhid=record2.code,visit_id=record3.code,branch_id=branch_id).last()
            print("recorddd==============",record)
            serializer = IntraDialysisPerHourInputLiveSerializer(record).data
            print("serializer============",serializer)

            return success(serializer)
        else:
            record = IntraDialysisPerHourInputLive.objects.get(pk=code,branch_id=branch_id)
            serializer = IntraDialysisPerHourInputLiveSerializer(record).data
            return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_intradialysisperhourinput(intradialysisperhourinput_id,model_name):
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

        record = IntraDialysisPerHourInputTemp.objects.get(pk=intradialysisperhourinput_id,branch_id=branch_id)
        serializer = IntraDialysisPerHourInputTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'intradialysisperhourinput':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_intradialysisperhourinput(intradialysisperhourinput_id,model_name):
    """
    Deletes a IntraDialysisPerHourInput instance with the given ID.
    
    Args:
        intradialysisperhourinput_id (int): ID of the IntraDialysisPerHourInput to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IntraDialysisPerHourInput', intradialysisperhourinput_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, intradialysisperhourinput_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=intradialysisperhourinput_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IntraDialysisPerHourInputLive.objects.get(pk=intradialysisperhourinput_id,branch_id=branch_id)
            serializer = IntraDialysisPerHourInputLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IntraDialysisPerHourInput', intradialysisperhourinput_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IntraDialysisPerHourInput':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IntraDialysisPerHourInputLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_intradialysisperhourinput_tempdata(intradialysisperhourinput_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IntraDialysisPerHourInputTemp.objects.get(code=intradialysisperhourinput_id,branch_id=branch_id)
        serializer = IntraDialysisPerHourInputTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_intradialysisperhourinput_live(intradialysisperhourinput_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IntraDialysisPerHourInputLive.objects.get(code=intradialysisperhourinput_id,branch_id=branch_id)
        serializer = IntraDialysisPerHourInputLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IntraDialysisPerHourInput(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IntraDialysisPerHourInputTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IntraDialysisPerHourInputTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IntraDialysisPerHourInput(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IntraDialysisPerHourInputLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IntraDialysisPerHourInputTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_permanentaccess(uhid, visit_id, prim_aces, date_initiation, doctor_name, access_site, date_failure, remark, hospital_name):
    """
    Creates a PermanentAccess instance with the provided data.
        Args:
        uhid, visit_id, prim_aces, date_initiation, doctor_name, access_site, date_failure, remark, hospital_name: Keyword arguments for PermanentAccess fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)

        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        data={'uhid': record.code,
			'visit_id': record1.code,
			'prim_aces': prim_aces,
			'date_initiation': date_initiation,
			'doctor_name': doctor_name,
			'access_site': access_site,
			'date_failure': date_failure,
			'remark': remark,
			'hospital_name': hospital_name,
            }
        data['code'] = generate_random_id('ABC')
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PermanentAccessTempSerializer(data=data_create)
        serializer_live=PermanentAccessLiveSerializer(data=data)
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PermanentAccess'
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

def update_permanentaccess_temp(code,type,uhid=None, visit_id=None, prim_aces=None, date_initiation=None, doctor_name=None, access_site=None, date_failure=None, remark=None, hospital_name=None):
    """
    Updates a PermanentAccess instance with the provided data.
    
    Args:
        permanentaccess_id (int): ID of the PermanentAccess to update.
        uhid=None, visit_id=None, prim_aces=None, date_initiation=None, doctor_name=None, access_site=None, date_failure=None, remark=None, hospital_name=None: Keyword arguments for PermanentAccess fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PermanentAccess',code):

            existing_instance = PermanentAccessTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'prim_aces': prim_aces,
			'date_initiation': date_initiation,
			'doctor_name': doctor_name,
			'access_site': access_site,
			'date_failure': date_failure,
			'remark': remark,
			'hospital_name': hospital_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PermanentAccessTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PermanentAccess'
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
			'prim_aces': prim_aces,
			'date_initiation': date_initiation,
			'doctor_name': doctor_name,
			'access_site': access_site,
			'date_failure': date_failure,
			'remark': remark,
			'hospital_name': hospital_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PermanentAccessTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PermanentAccess'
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
     
    except  PermanentAccessTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_permanentaccess(permanentaccess_id=None,uhid=None,visit_id=None):
    """
    Retrieves and serializes a PermanentAccess instance by its ID or all instances if ID is None.
    
    Args:
        PermanentAccess_id (int, optional): ID of the PermanentAccess to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if permanentaccess_id is not None:
            record = PermanentAccessTemp.objects.get(pk=permanentaccess_id,branch_id=branch_id)
            serializer = PermanentAccessTempSerializer(record).data
        elif uhid is not None and visit_id is not None:
            record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
            record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
            record = PermanentAccessLive.objects.filter(uhid=record.code,visit_id=record1.code,branch_id=branch_id)
            live_data = PermanentAccessLiveSerializer(record,many=True).data
            serializer={
                'obj1':live_data,}
        else:
            obj = PermanentAccessLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PermanentAccess')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PermanentAccess').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PermanentAccess')
            live_data = PermanentAccessLiveSerializer(obj, many=True).data
            temp_data = PermanentAccessTempSerializer(obj_pa, many=True).data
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


def view_permanentaccess_single(code):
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

        record = PermanentAccessLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PermanentAccessLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_permanentaccess(permanentaccess_id,model_name):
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

        record = PermanentAccessTemp.objects.get(pk=permanentaccess_id,branch_id=branch_id)
        serializer = PermanentAccessTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'permanentaccess':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_permanentaccess(permanentaccess_id,model_name):
    """
    Deletes a PermanentAccess instance with the given ID.
    
    Args:
        permanentaccess_id (int): ID of the PermanentAccess to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PermanentAccess', permanentaccess_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, permanentaccess_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=permanentaccess_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PermanentAccessLive.objects.get(pk=permanentaccess_id,branch_id=branch_id)
            serializer = PermanentAccessLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PermanentAccess', permanentaccess_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PermanentAccess':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PermanentAccessLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_permanentaccess_tempdata(permanentaccess_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PermanentAccessTemp.objects.get(code=permanentaccess_id,branch_id=branch_id)
        serializer = PermanentAccessTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_permanentaccess_live(permanentaccess_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PermanentAccessLive.objects.get(code=permanentaccess_id,branch_id=branch_id)
        serializer = PermanentAccessLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PermanentAccess(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PermanentAccessTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PermanentAccessTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PermanentAccess(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PermanentAccessLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PermanentAccessTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_postdialysisdetails(uhid, visit_id, status, closing_attendent, completion_status, end_time, duration, next_day_dialysis, shift, bp_sitting_max, bp_sitting_min, bp_standing_max, bp_standing_min, respiration, pulse_sitting, pulse_standing, temperature, measured_wt, wheelchair_wt, prosthetic_wt, condition_assessment, prolonged_bleeding_at_punctured_sites, weight_lost, fluid_removed, uf_rate, heparin_left, total_heparin_infused, dialyzer_rating, bruit_thrill, minimum_bp_max, minimum_bp_min, minimum_bp_time, dialysis_odometer_end_eating, completion_notes, next_pre_dialysis_notes):
    """
    Creates a PostDialysisDetails instance with the provided data.
        Args:
        uhid, visit_id, status, closing_attendent, completion_status, end_time, duration, next_day_dialysis, shift, bp_sitting_max, bp_sitting_min, bp_standing_max, bp_standing_min, respiration, pulse_sitting, pulse_standing, temperature, measured_wt, wheelchair_wt, prosthetic_wt, condition_assessment, prolonged_bleeding_at_punctured_sites, weight_lost, fluid_removed, uf_rate, heparin_left, total_heparin_infused, dialyzer_rating, bruit_thrill, minimum_bp_max, minimum_bp_min, minimum_bp_time, dialysis_odometer_end_eating, completion_notes, next_pre_dialysis_notes: Keyword arguments for PostDialysisDetails fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        data={'uhid': record.code,
			'visit_id': record1.code,
			'status': status,
			'closing_attendent': closing_attendent,
			'completion_status': completion_status,
			'end_time': end_time,
			'duration': duration,
			'next_day_dialysis': next_day_dialysis,
			'shift': shift,
			'bp_sitting_max': bp_sitting_max,
			'bp_sitting_min': bp_sitting_min,
			'bp_standing_max': bp_standing_max,
			'bp_standing_min': bp_standing_min,
			'respiration': respiration,
			'pulse_sitting': pulse_sitting,
			'pulse_standing': pulse_standing,
			'temperature': temperature,
			'measured_wt': measured_wt,
			'wheelchair_wt': wheelchair_wt,
			'prosthetic_wt': prosthetic_wt,
			'condition_assessment': condition_assessment,
			'prolonged_bleeding_at_punctured_sites': prolonged_bleeding_at_punctured_sites,
			'weight_lost': weight_lost,
			'fluid_removed': fluid_removed,
			'uf_rate': uf_rate,
			'heparin_left': heparin_left,
			'total_heparin_infused': total_heparin_infused,
			'dialyzer_rating': dialyzer_rating,
			'bruit_thrill': bruit_thrill,
			'minimum_bp_max': minimum_bp_max,
			'minimum_bp_min': minimum_bp_min,
			'minimum_bp_time': minimum_bp_time,
			'dialysis_odometer_end_eating': dialysis_odometer_end_eating,
			'completion_notes': completion_notes,
			'next_pre_dialysis_notes': next_pre_dialysis_notes,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PostDialysisDetailsTempSerializer(data=data_create)
        serializer_live=PostDialysisDetailsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PostDialysisDetails'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                status=PatientVisitMainsLive.objects.get(branch_id=branch_id,visit_id=visit_id)
                status.dialysis_status="Closed"
                status.save()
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

def update_postdialysisdetails_temp(code,type,uhid=None, visit_id=None, status=None, closing_attendent=None, completion_status=None, end_time=None, duration=None, next_day_dialysis=None, shift=None, bp_sitting_max=None, bp_sitting_min=None, bp_standing_max=None, bp_standing_min=None, respiration=None, pulse_sitting=None, pulse_standing=None, temperature=None, measured_wt=None, wheelchair_wt=None, prosthetic_wt=None, condition_assessment=None, prolonged_bleeding_at_punctured_sites=None, weight_lost=None, fluid_removed=None, uf_rate=None, heparin_left=None, total_heparin_infused=None, dialyzer_rating=None, bruit_thrill=None, minimum_bp_max=None, minimum_bp_min=None, minimum_bp_time=None, dialysis_odometer_end_eating=None, completion_notes=None, next_pre_dialysis_notes=None):
    """
    Updates a PostDialysisDetails instance with the provided data.
    
    Args:
        postdialysisdetails_id (int): ID of the PostDialysisDetails to update.
        uhid=None, visit_id=None, status=None, closing_attendent=None, completion_status=None, end_time=None, duration=None, next_day_dialysis=None, shift=None, bp_sitting_max=None, bp_sitting_min=None, bp_standing_max=None, bp_standing_min=None, respiration=None, pulse_sitting=None, pulse_standing=None, temperature=None, measured_wt=None, wheelchair_wt=None, prosthetic_wt=None, condition_assessment=None, prolonged_bleeding_at_punctured_sites=None, weight_lost=None, fluid_removed=None, uf_rate=None, heparin_left=None, total_heparin_infused=None, dialyzer_rating=None, bruit_thrill=None, minimum_bp_max=None, minimum_bp_min=None, minimum_bp_time=None, dialysis_odometer_end_eating=None, completion_notes=None, next_pre_dialysis_notes=None: Keyword arguments for PostDialysisDetails fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PostDialysisDetails',code):

            existing_instance = PostDialysisDetailsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'status': status,
			'closing_attendent': closing_attendent,
			'completion_status': completion_status,
			'end_time': end_time,
			'duration': duration,
			'next_day_dialysis': next_day_dialysis,
			'shift': shift,
			'bp_sitting_max': bp_sitting_max,
			'bp_sitting_min': bp_sitting_min,
			'bp_standing_max': bp_standing_max,
			'bp_standing_min': bp_standing_min,
			'respiration': respiration,
			'pulse_sitting': pulse_sitting,
			'pulse_standing': pulse_standing,
			'temperature': temperature,
			'measured_wt': measured_wt,
			'wheelchair_wt': wheelchair_wt,
			'prosthetic_wt': prosthetic_wt,
			'condition_assessment': condition_assessment,
			'prolonged_bleeding_at_punctured_sites': prolonged_bleeding_at_punctured_sites,
			'weight_lost': weight_lost,
			'fluid_removed': fluid_removed,
			'uf_rate': uf_rate,
			'heparin_left': heparin_left,
			'total_heparin_infused': total_heparin_infused,
			'dialyzer_rating': dialyzer_rating,
			'bruit_thrill': bruit_thrill,
			'minimum_bp_max': minimum_bp_max,
			'minimum_bp_min': minimum_bp_min,
			'minimum_bp_time': minimum_bp_time,
			'dialysis_odometer_end_eating': dialysis_odometer_end_eating,
			'completion_notes': completion_notes,
			'next_pre_dialysis_notes': next_pre_dialysis_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PostDialysisDetailsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PostDialysisDetails'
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
			'status': status,
			'closing_attendent': closing_attendent,
			'completion_status': completion_status,
			'end_time': end_time,
			'duration': duration,
			'next_day_dialysis': next_day_dialysis,
			'shift': shift,
			'bp_sitting_max': bp_sitting_max,
			'bp_sitting_min': bp_sitting_min,
			'bp_standing_max': bp_standing_max,
			'bp_standing_min': bp_standing_min,
			'respiration': respiration,
			'pulse_sitting': pulse_sitting,
			'pulse_standing': pulse_standing,
			'temperature': temperature,
			'measured_wt': measured_wt,
			'wheelchair_wt': wheelchair_wt,
			'prosthetic_wt': prosthetic_wt,
			'condition_assessment': condition_assessment,
			'prolonged_bleeding_at_punctured_sites': prolonged_bleeding_at_punctured_sites,
			'weight_lost': weight_lost,
			'fluid_removed': fluid_removed,
			'uf_rate': uf_rate,
			'heparin_left': heparin_left,
			'total_heparin_infused': total_heparin_infused,
			'dialyzer_rating': dialyzer_rating,
			'bruit_thrill': bruit_thrill,
			'minimum_bp_max': minimum_bp_max,
			'minimum_bp_min': minimum_bp_min,
			'minimum_bp_time': minimum_bp_time,
			'dialysis_odometer_end_eating': dialysis_odometer_end_eating,
			'completion_notes': completion_notes,
			'next_pre_dialysis_notes': next_pre_dialysis_notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PostDialysisDetailsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PostDialysisDetails'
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
     
    except  PostDialysisDetailsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_postdialysisdetails(postdialysisdetails_id=None,uhid=None,visit_id=None):
    """
    Retrieves and serializes a PostDialysisDetails instance by its ID or all instances if ID is None.
    
    Args:
        PostDialysisDetails_id (int, optional): ID of the PostDialysisDetails to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if postdialysisdetails_id is not None:
            record = PostDialysisDetailsTemp.objects.get(pk=postdialysisdetails_id,branch_id=branch_id)
            serializer = PostDialysisDetailsTempSerializer(record).data
        else:
            obj = PostDialysisDetailsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PostDialysisDetails')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PostDialysisDetails').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PostDialysisDetails')
            live_data = PostDialysisDetailsLiveSerializer(obj, many=True).data
            temp_data = PostDialysisDetailsTempSerializer(obj_pa, many=True).data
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


def view_postdialysisdetails_single(code=None,uhid=None,visit_id=None):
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
        record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        if uhid and visit_id is not None:
            record = PostDialysisDetailsLive.objects.filter(uhid=record2.code,visit_id=record3.code,branch_id=branch_id).last()
            print("recorddd==============",record)
            serializer = PostDialysisDetailsLiveSerializer(record).data
            print("serializer============",serializer)

            return success(serializer)
        else:
            record = PostDialysisDetailsLive.objects.get(pk=code,branch_id=branch_id)
            serializer = PostDialysisDetailsLiveSerializer(record).data
            return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_postdialysisdetails(postdialysisdetails_id,model_name):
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

        record = PostDialysisDetailsTemp.objects.get(pk=postdialysisdetails_id,branch_id=branch_id)
        serializer = PostDialysisDetailsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'postdialysisdetails':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_postdialysisdetails(postdialysisdetails_id,model_name):
    """
    Deletes a PostDialysisDetails instance with the given ID.
    
    Args:
        postdialysisdetails_id (int): ID of the PostDialysisDetails to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PostDialysisDetails', postdialysisdetails_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, postdialysisdetails_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=postdialysisdetails_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PostDialysisDetailsLive.objects.get(pk=postdialysisdetails_id,branch_id=branch_id)
            serializer = PostDialysisDetailsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PostDialysisDetails', postdialysisdetails_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PostDialysisDetails':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PostDialysisDetailsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_postdialysisdetails_tempdata(postdialysisdetails_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostDialysisDetailsTemp.objects.get(code=postdialysisdetails_id,branch_id=branch_id)
        serializer = PostDialysisDetailsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_postdialysisdetails_live(postdialysisdetails_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostDialysisDetailsLive.objects.get(code=postdialysisdetails_id,branch_id=branch_id)
        serializer = PostDialysisDetailsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PostDialysisDetails(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PostDialysisDetailsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PostDialysisDetailsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PostDialysisDetails(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PostDialysisDetailsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PostDialysisDetailsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_postdialysisdischargesheet(uhid, visit_id, cause_esrd, duration_of_dialysis, coexisting_comorbidities, access, status, duration, bp, kt_v, acc_qb, outcome, recommendations, tca, nephrologist):
    """
    Creates a PostDialysisDischargeSheet instance with the provided data.
        Args:
        uhid, visit_id, cause_esrd, duration_of_dialysis, coexisting_comorbidities, access, status, duration, bp, kt_v, acc_qb, outcome, recommendations, tca, nephrologist: Keyword arguments for PostDialysisDischargeSheet fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.filter(uhid=uhid,branch_id=branch_id).last()
        record1 = PatientVisitMainsLive.objects.filter(visit_id=visit_id,branch_id=branch_id).last()
        data={'uhid': record.code,
			'visit_id': record1.code,
			'cause_esrd': cause_esrd,
			'duration_of_dialysis': duration_of_dialysis,
			'coexisting_comorbidities': coexisting_comorbidities,
			'access': access,
			'status': status,
			'duration': duration,
			'bp': bp,
			'kt_v': kt_v,
			'acc_qb': acc_qb,
			'outcome': outcome,
			'recommendations': recommendations,
			'tca': tca,
			'nephrologist': nephrologist,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PostDialysisDischargeSheetTempSerializer(data=data_create)
        serializer_live=PostDialysisDischargeSheetLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PostDialysisDischargeSheet'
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

def update_postdialysisdischargesheet_temp(code,type,uhid=None, visit_id=None, cause_esrd=None, duration_of_dialysis=None, coexisting_comorbidities=None, access=None, status=None, duration=None, bp=None, kt_v=None, acc_qb=None, outcome=None, recommendations=None, tca=None, nephrologist=None):
    """
    Updates a PostDialysisDischargeSheet instance with the provided data.
    
    Args:
        postdialysisdischargesheet_id (int): ID of the PostDialysisDischargeSheet to update.
        uhid=None, visit_id=None, cause_esrd=None, duration_of_dialysis=None, coexisting_comorbidities=None, access=None, status=None, duration=None, bp=None, kt_v=None, acc_qb=None, outcome=None, recommendations=None, tca=None, nephrologist=None: Keyword arguments for PostDialysisDischargeSheet fields to update.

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
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        if  is_have_permission(request,APP_NAME, 'PostDialysisDischargeSheet',code):

            existing_instance = PostDialysisDischargeSheetTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': record.code,
			'visit_id': record1.code,
			'cause_esrd': cause_esrd,
			'duration_of_dialysis': duration_of_dialysis,
			'coexisting_comorbidities': coexisting_comorbidities,
			'access': access,
			'status': status,
			'duration': duration,
			'bp': bp,
			'kt_v': kt_v,
			'acc_qb': acc_qb,
			'outcome': outcome,
			'recommendations': recommendations,
			'tca': tca,
			'nephrologist': nephrologist,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PostDialysisDischargeSheetTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PostDialysisDischargeSheet'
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
                data={'uhid': record.code,
			'visit_id': record1.code,
			'cause_esrd': cause_esrd,
			'duration_of_dialysis': duration_of_dialysis,
			'coexisting_comorbidities': coexisting_comorbidities,
			'access': access,
			'status': status,
			'duration': duration,
			'bp': bp,
			'kt_v': kt_v,
			'acc_qb': acc_qb,
			'outcome': outcome,
			'recommendations': recommendations,
			'tca': tca,
			'nephrologist': nephrologist,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PostDialysisDischargeSheetTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PostDialysisDischargeSheet'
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
     
    except  PostDialysisDischargeSheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_postdialysisdischargesheet(postdialysisdischargesheet_id=None,uhid=None,visit_id=None):
    """
    Retrieves and serializes a PostDialysisDischargeSheet instance by its ID or all instances if ID is None.
    
    Args:
        PostDialysisDischargeSheet_id (int, optional): ID of the PostDialysisDischargeSheet to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if postdialysisdischargesheet_id is not None:
            record = PostDialysisDischargeSheetTemp.objects.get(pk=postdialysisdischargesheet_id,branch_id=branch_id)
            serializer = PostDialysisDischargeSheetTempSerializer(record).data
        elif uhid is not None and visit_id is not None:
            record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
            record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
            record = PostDialysisDischargeSheetLive.objects.filter(uhid=record2.code,visit_id=record3.code,branch_id=branch_id).last()
            serializer = PostDialysisDischargeSheetLiveViewSerializer(record).data
        else:
            obj = PostDialysisDischargeSheetLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PostDialysisDischargeSheet')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PostDialysisDischargeSheet').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PostDialysisDischargeSheet')
            live_data = PostDialysisDischargeSheetLiveViewSerializer(obj, many=True).data
            temp_data = PostDialysisDischargeSheetTempSerializer(obj_pa, many=True).data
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


def view_postdialysisdischargesheet_single(code=None,uhid=None,visit_id=None):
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
        record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        if uhid and visit_id is not None:
            record = PostDialysisDischargeSheetLive.objects.filter(uhid=record2.code,visit_id=record3.code,branch_id=branch_id).last()
            print("recorddd==============",record)
            serializer = PostDialysisDischargeSheetLiveSerializer(record).data
            print("serializer============",serializer)
            return success(serializer)
        else:
            record = PostDialysisDischargeSheetLive.objects.get(pk=code,branch_id=branch_id)
            serializer = PostDialysisDischargeSheetLiveSerializer(record).data  
            return success(serializer if serializer else None)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_postdialysisdischargesheet(postdialysisdischargesheet_id,model_name):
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

        record = PostDialysisDischargeSheetTemp.objects.get(pk=postdialysisdischargesheet_id,branch_id=branch_id)
        serializer = PostDialysisDischargeSheetTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'postdialysisdischargesheet':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_postdialysisdischargesheet(postdialysisdischargesheet_id,model_name):
    """
    Deletes a PostDialysisDischargeSheet instance with the given ID.
    
    Args:
        postdialysisdischargesheet_id (int): ID of the PostDialysisDischargeSheet to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PostDialysisDischargeSheet', postdialysisdischargesheet_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, postdialysisdischargesheet_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=postdialysisdischargesheet_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PostDialysisDischargeSheetLive.objects.get(pk=postdialysisdischargesheet_id,branch_id=branch_id)
            serializer = PostDialysisDischargeSheetLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PostDialysisDischargeSheet', postdialysisdischargesheet_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PostDialysisDischargeSheet':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PostDialysisDischargeSheetLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_postdialysisdischargesheet_tempdata(postdialysisdischargesheet_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostDialysisDischargeSheetTemp.objects.get(code=postdialysisdischargesheet_id,branch_id=branch_id)
        serializer = PostDialysisDischargeSheetTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_postdialysisdischargesheet_live(postdialysisdischargesheet_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PostDialysisDischargeSheetLive.objects.get(code=postdialysisdischargesheet_id,branch_id=branch_id)
        serializer = PostDialysisDischargeSheetLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PostDialysisDischargeSheet(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PostDialysisDischargeSheetTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PostDialysisDischargeSheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PostDialysisDischargeSheet(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PostDialysisDischargeSheetLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PostDialysisDischargeSheetTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_predialysisassessment(uhid, visit_id, chest_auscultation_clear, peripheral_edema, pressure_limit_set, physical_chest_pain_discompfort, recent_surgery_injuries_trauma_bleeding, intra_dialysis, breakfast):
    """
    Creates a PreDialysisAssessment instance with the provided data.
        Args:
        uhid, visit_id, chest_auscultation_clear, peripheral_edema, pressure_limit_set, physical_chest_pain_discompfort, recent_surgery_injuries_trauma_bleeding, intra_dialysis, breakfast: Keyword arguments for PreDialysisAssessment fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        data={'uhid': record.code,
			'visit_id': record1.code,
			'chest_auscultation_clear': chest_auscultation_clear,
			'peripheral_edema': peripheral_edema,
			'pressure_limit_set': pressure_limit_set,
			'physical_chest_pain_discompfort': physical_chest_pain_discompfort,
			'recent_surgery_injuries_trauma_bleeding': recent_surgery_injuries_trauma_bleeding,
			'intra_dialysis': intra_dialysis,
			'breakfast': breakfast,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        print("data_create",data)
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PreDialysisAssessmentTempSerializer(data=data_create)
        serializer_live=PreDialysisAssessmentLiveSerializer(data=data)
        
        # Validate and save the serializer data
        print("serializer_live",serializer_live.is_valid())
        print("serializer_temp",serializer_temp.is_valid())
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PreDialysisAssessment'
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

def update_predialysisassessment_temp(code,type,uhid=None, visit_id=None, chest_auscultation_clear=None, peripheral_edema=None, pressure_limit_set=None, physical_chest_pain_discompfort=None, recent_surgery_injuries_trauma_bleeding=None, intra_dialysis=None, breakfast=None):
    """
    Updates a PreDialysisAssessment instance with the provided data.
    
    Args:
        predialysisassessment_id (int): ID of the PreDialysisAssessment to update.
        uhid=None, visit_id=None, chest_auscultation_clear=None, peripheral_edema=None, pressure_limit_set=None, physical_chest_pain_discompfort=None, recent_surgery_injuries_trauma_bleeding=None, intra_dialysis=None, breakfast=None: Keyword arguments for PreDialysisAssessment fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PreDialysisAssessment',code):

            existing_instance = PreDialysisAssessmentTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'chest_auscultation_clear': chest_auscultation_clear,
			'peripheral_edema': peripheral_edema,
			'pressure_limit_set': pressure_limit_set,
			'physical_chest_pain_discompfort': physical_chest_pain_discompfort,
			'recent_surgery_injuries_trauma_bleeding': recent_surgery_injuries_trauma_bleeding,
			'intra_dialysis': intra_dialysis,
			'breakfast': breakfast,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreDialysisAssessmentTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreDialysisAssessment'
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
			'chest_auscultation_clear': chest_auscultation_clear,
			'peripheral_edema': peripheral_edema,
			'pressure_limit_set': pressure_limit_set,
			'physical_chest_pain_discompfort': physical_chest_pain_discompfort,
			'recent_surgery_injuries_trauma_bleeding': recent_surgery_injuries_trauma_bleeding,
			'intra_dialysis': intra_dialysis,
			'breakfast': breakfast,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreDialysisAssessmentTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreDialysisAssessment'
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
     
    except  PreDialysisAssessmentTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_predialysisassessment(predialysisassessment_id=None):
    """
    Retrieves and serializes a PreDialysisAssessment instance by its ID or all instances if ID is None.
    
    Args:
        PreDialysisAssessment_id (int, optional): ID of the PreDialysisAssessment to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if predialysisassessment_id is not None:
            record = PreDialysisAssessmentTemp.objects.get(pk=predialysisassessment_id,branch_id=branch_id)
            serializer = PreDialysisAssessmentTempSerializer(record).data
        else:
            obj = PreDialysisAssessmentLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PreDialysisAssessment')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PreDialysisAssessment').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PreDialysisAssessment')
            live_data = PreDialysisAssessmentLiveSerializer(obj, many=True).data
            temp_data = PreDialysisAssessmentTempSerializer(obj_pa, many=True).data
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


def view_predialysisassessment_single(code=None,uhid=None,visit_id=None):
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
        record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        if uhid and visit_id is not None:
            record = PreDialysisAssessmentLive.objects.filter(uhid=record2.code,visit_id=record3.code,branch_id=branch_id).last()
            print("recorddd==============",record)
            serializer = PreDialysisAssessmentLiveSerializer(record).data
            print("serializer============",serializer)
            return success(serializer)
        else:
            record = PreDialysisAssessmentLive.objects.get(pk=code,branch_id=branch_id)
            serializer = PreDialysisAssessmentLiveSerializer(record).data
            return success(serializer)
    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_predialysisassessment(predialysisassessment_id,model_name):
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

        record = PreDialysisAssessmentTemp.objects.get(pk=predialysisassessment_id,branch_id=branch_id)
        serializer = PreDialysisAssessmentTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'predialysisassessment':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_predialysisassessment(predialysisassessment_id,model_name):
    """
    Deletes a PreDialysisAssessment instance with the given ID.
    
    Args:
        predialysisassessment_id (int): ID of the PreDialysisAssessment to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreDialysisAssessment', predialysisassessment_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, predialysisassessment_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=predialysisassessment_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PreDialysisAssessmentLive.objects.get(pk=predialysisassessment_id,branch_id=branch_id)
            serializer = PreDialysisAssessmentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PreDialysisAssessment', predialysisassessment_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PreDialysisAssessment':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PreDialysisAssessmentLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_predialysisassessment_tempdata(predialysisassessment_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreDialysisAssessmentTemp.objects.get(code=predialysisassessment_id,branch_id=branch_id)
        serializer = PreDialysisAssessmentTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_predialysisassessment_live(predialysisassessment_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreDialysisAssessmentLive.objects.get(code=predialysisassessment_id,branch_id=branch_id)
        serializer = PreDialysisAssessmentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PreDialysisAssessment(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreDialysisAssessmentTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PreDialysisAssessmentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PreDialysisAssessment(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreDialysisAssessmentLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PreDialysisAssessmentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *
from nephrology.models import *


def create_predialysisdetails(uhid, visit_id, pre_post_dialysis, status, physian, primary_dialysis_theraphy, secondry_dialysis_theraphy, password, cannulation_nurse, location, machine_name, asset_type, bruit_thrill, access_site, access_site_infection, iso_uf, dialysis_type, other_staff, completion_status, needle_type, dialyser, bundle_volume, reprocess_number, reprocessed_date, rating, single_used_dialyzer, bp_sitting_max, bp_sitting_min, bp_standing_max, bp_standing_min, respiration, pulse_sitting, pulse_standing, tempreture, measured_wt, wheelchair_wt, prosthetic_wt, condition_assessment, assessment, current_wt, previous_wt, weight_change, dry_wt_date, target_wt, excess, duration, target_uf_vol_kg, target_ufr_vol_kg_hr, anticoagulation, heparin_type, initial_dose, interim_dose, total_heparin_bolus, hourly, unit_in_syringe, dialysis_odometer_str_reading, pre_dialysis_assessment, notes_pre_dialysis_session, fluids_volume_ml):
    """
    Creates a PreDialysisDetails instance with the provided data.
        Args:
        uhid, visit_id, pre_post_dialysis, status, physian, primary_dialysis_theraphy, secondry_dialysis_theraphy, password, cannulation_nurse, location, machine_name, asset_type, bruit_thrill, access_site, access_site_infection, iso_uf, dialysis_type, other_staff, completion_status, needle_type, dialyser, bundle_volume, reprocess_number, reprocessed_date, rating, single_used_dialyzer, bp_sitting_max, bp_sitting_min, bp_standing_max, bp_standing_min, respiration, pulse_sitting, pulse_standing, tempreture, measured_wt, wheelchair_wt, prosthetic_wt, condition_assessment, assessment, current_wt, previous_wt, weight_change, dry_wt_date, target_wt, excess, duration, target_uf_vol_kg, target_ufr_vol_kg_hr, anticoagulation, heparin_type, initial_dose, interim_dose, total_heparin_bolus, hourly, unit_in_syringe, dialysis_odometer_str_reading, pre_dialysis_assessment, notes_pre_dialysis_session, fluids_volume_ml: Keyword arguments for PreDialysisDetails fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        data={'uhid': record.code,
			'visit_id': record1.code,
			'pre_post_dialysis': pre_post_dialysis,
			'status': status,
			'physian': physian,
			'primary_dialysis_theraphy': primary_dialysis_theraphy,
			'secondry_dialysis_theraphy': secondry_dialysis_theraphy,
			'password': password,
			'cannulation_nurse': cannulation_nurse,
			'location': location,
			'machine_name': machine_name,
			'asset_type': asset_type,
			'bruit_thrill': bruit_thrill,
			'access_site': access_site,
			'access_site_infection': access_site_infection,
			'iso_uf': iso_uf,
			'dialysis_type': dialysis_type,
			'other_staff': other_staff,
			'completion_status': completion_status,
			'needle_type': needle_type,
			'dialyser': dialyser,
			'bundle_volume': bundle_volume,
			'reprocess_number': reprocess_number,
			'reprocessed_date': reprocessed_date,
			'rating': rating,
			'single_used_dialyzer': single_used_dialyzer,
			'bp_sitting_max': bp_sitting_max,
			'bp_sitting_min': bp_sitting_min,
			'bp_standing_max': bp_standing_max,
			'bp_standing_min': bp_standing_min,
			'respiration': respiration,
			'pulse_sitting': pulse_sitting,
			'pulse_standing': pulse_standing,
			'tempreture': tempreture,
			'measured_wt': measured_wt,
			'wheelchair_wt': wheelchair_wt,
			'prosthetic_wt': prosthetic_wt,
			'condition_assessment': condition_assessment,
			'assessment': assessment,
			'current_wt': current_wt,
			'previous_wt': previous_wt,
			'weight_change': weight_change,
			'dry_wt_date': dry_wt_date,
			'target_wt': target_wt,
			'excess': excess,
			'duration': duration,
			'target_uf_vol_kg': target_uf_vol_kg,
			'target_ufr_vol_kg_hr': target_ufr_vol_kg_hr,
			'anticoagulation': anticoagulation,
			'heparin_type': heparin_type,
			'initial_dose': initial_dose,
			'interim_dose': interim_dose,
			'total_heparin_bolus': total_heparin_bolus,
			'hourly': hourly,
			'unit_in_syringe': unit_in_syringe,
			'dialysis_odometer_str_reading': dialysis_odometer_str_reading,
			'pre_dialysis_assessment': pre_dialysis_assessment,
			'notes_pre_dialysis_session': notes_pre_dialysis_session,
			'fluids_volume_ml': fluids_volume_ml,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PreDialysisDetailsTempSerializer(data=data_create)
        serializer_live=PreDialysisDetailsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PreDialysisDetails'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                status=PatientVisitMainsLive.objects.get(branch_id=branch_id,visit_id=visit_id)
                status.dialysis_status="In Progress"
                status.save()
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

def update_predialysisdetails_temp(code,type,uhid=None, visit_id=None, pre_post_dialysis=None, status=None, physian=None, primary_dialysis_theraphy=None, secondry_dialysis_theraphy=None, password=None, cannulation_nurse=None, location=None, machine_name=None, asset_type=None, bruit_thrill=None, access_site=None, access_site_infection=None, iso_uf=None, dialysis_type=None, other_staff=None, completion_status=None, needle_type=None, dialyser=None, bundle_volume=None, reprocess_number=None, reprocessed_date=None, rating=None, single_used_dialyzer=None, bp_sitting_max=None, bp_sitting_min=None, bp_standing_max=None, bp_standing_min=None, respiration=None, pulse_sitting=None, pulse_standing=None, tempreture=None, measured_wt=None, wheelchair_wt=None, prosthetic_wt=None, condition_assessment=None, assessment=None, current_wt=None, previous_wt=None, weight_change=None, dry_wt_date=None, target_wt=None, excess=None, duration=None, target_uf_vol_kg=None, target_ufr_vol_kg_hr=None, anticoagulation=None, heparin_type=None, initial_dose=None, interim_dose=None, total_heparin_bolus=None, hourly=None, unit_in_syringe=None, dialysis_odometer_str_reading=None, pre_dialysis_assessment=None, notes_pre_dialysis_session=None, fluids_volume_ml=None):
    """
    Updates a PreDialysisDetails instance with the provided data.
    
    Args:
        predialysisdetails_id (int): ID of the PreDialysisDetails to update.
        uhid=None, visit_id=None, pre_post_dialysis=None, status=None, physian=None, primary_dialysis_theraphy=None, secondry_dialysis_theraphy=None, password=None, cannulation_nurse=None, location=None, machine_name=None, asset_type=None, bruit_thrill=None, access_site=None, access_site_infection=None, iso_uf=None, dialysis_type=None, other_staff=None, completion_status=None, needle_type=None, dialyser=None, bundle_volume=None, reprocess_number=None, reprocessed_date=None, rating=None, single_used_dialyzer=None, bp_sitting_max=None, bp_sitting_min=None, bp_standing_max=None, bp_standing_min=None, respiration=None, pulse_sitting=None, pulse_standing=None, tempreture=None, measured_wt=None, wheelchair_wt=None, prosthetic_wt=None, condition_assessment=None, assessment=None, current_wt=None, previous_wt=None, weight_change=None, dry_wt_date=None, target_wt=None, excess=None, duration=None, target_uf_vol_kg=None, target_ufr_vol_kg_hr=None, anticoagulation=None, heparin_type=None, initial_dose=None, interim_dose=None, total_heparin_bolus=None, hourly=None, unit_in_syringe=None, dialysis_odometer_str_reading=None, pre_dialysis_assessment=None, notes_pre_dialysis_session=None, fluids_volume_ml=None: Keyword arguments for PreDialysisDetails fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PreDialysisDetails',code):

            existing_instance = PreDialysisDetailsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'pre_post_dialysis': pre_post_dialysis,
			'status': status,
			'physian': physian,
			'primary_dialysis_theraphy': primary_dialysis_theraphy,
			'secondry_dialysis_theraphy': secondry_dialysis_theraphy,
			'password': password,
			'cannulation_nurse': cannulation_nurse,
			'location': location,
			'machine_name': machine_name,
			'asset_type': asset_type,
			'bruit_thrill': bruit_thrill,
			'access_site': access_site,
			'access_site_infection': access_site_infection,
			'iso_uf': iso_uf,
			'dialysis_type': dialysis_type,
			'other_staff': other_staff,
			'completion_status': completion_status,
			'needle_type': needle_type,
			'dialyser': dialyser,
			'bundle_volume': bundle_volume,
			'reprocess_number': reprocess_number,
			'reprocessed_date': reprocessed_date,
			'rating': rating,
			'single_used_dialyzer': single_used_dialyzer,
			'bp_sitting_max': bp_sitting_max,
			'bp_sitting_min': bp_sitting_min,
			'bp_standing_max': bp_standing_max,
			'bp_standing_min': bp_standing_min,
			'respiration': respiration,
			'pulse_sitting': pulse_sitting,
			'pulse_standing': pulse_standing,
			'tempreture': tempreture,
			'measured_wt': measured_wt,
			'wheelchair_wt': wheelchair_wt,
			'prosthetic_wt': prosthetic_wt,
			'condition_assessment': condition_assessment,
			'assessment': assessment,
			'current_wt': current_wt,
			'previous_wt': previous_wt,
			'weight_change': weight_change,
			'dry_wt_date': dry_wt_date,
			'target_wt': target_wt,
			'excess': excess,
			'duration': duration,
			'target_uf_vol_kg': target_uf_vol_kg,
			'target_ufr_vol_kg_hr': target_ufr_vol_kg_hr,
			'anticoagulation': anticoagulation,
			'heparin_type': heparin_type,
			'initial_dose': initial_dose,
			'interim_dose': interim_dose,
			'total_heparin_bolus': total_heparin_bolus,
			'hourly': hourly,
			'unit_in_syringe': unit_in_syringe,
			'dialysis_odometer_str_reading': dialysis_odometer_str_reading,
			'pre_dialysis_assessment': pre_dialysis_assessment,
			'notes_pre_dialysis_session': notes_pre_dialysis_session,
			'fluids_volume_ml': fluids_volume_ml,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreDialysisDetailsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreDialysisDetails'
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
			'pre_post_dialysis': pre_post_dialysis,
			'status': status,
			'physian': physian,
			'primary_dialysis_theraphy': primary_dialysis_theraphy,
			'secondry_dialysis_theraphy': secondry_dialysis_theraphy,
			'password': password,
			'cannulation_nurse': cannulation_nurse,
			'location': location,
			'machine_name': machine_name,
			'asset_type': asset_type,
			'bruit_thrill': bruit_thrill,
			'access_site': access_site,
			'access_site_infection': access_site_infection,
			'iso_uf': iso_uf,
			'dialysis_type': dialysis_type,
			'other_staff': other_staff,
			'completion_status': completion_status,
			'needle_type': needle_type,
			'dialyser': dialyser,
			'bundle_volume': bundle_volume,
			'reprocess_number': reprocess_number,
			'reprocessed_date': reprocessed_date,
			'rating': rating,
			'single_used_dialyzer': single_used_dialyzer,
			'bp_sitting_max': bp_sitting_max,
			'bp_sitting_min': bp_sitting_min,
			'bp_standing_max': bp_standing_max,
			'bp_standing_min': bp_standing_min,
			'respiration': respiration,
			'pulse_sitting': pulse_sitting,
			'pulse_standing': pulse_standing,
			'tempreture': tempreture,
			'measured_wt': measured_wt,
			'wheelchair_wt': wheelchair_wt,
			'prosthetic_wt': prosthetic_wt,
			'condition_assessment': condition_assessment,
			'assessment': assessment,
			'current_wt': current_wt,
			'previous_wt': previous_wt,
			'weight_change': weight_change,
			'dry_wt_date': dry_wt_date,
			'target_wt': target_wt,
			'excess': excess,
			'duration': duration,
			'target_uf_vol_kg': target_uf_vol_kg,
			'target_ufr_vol_kg_hr': target_ufr_vol_kg_hr,
			'anticoagulation': anticoagulation,
			'heparin_type': heparin_type,
			'initial_dose': initial_dose,
			'interim_dose': interim_dose,
			'total_heparin_bolus': total_heparin_bolus,
			'hourly': hourly,
			'unit_in_syringe': unit_in_syringe,
			'dialysis_odometer_str_reading': dialysis_odometer_str_reading,
			'pre_dialysis_assessment': pre_dialysis_assessment,
			'notes_pre_dialysis_session': notes_pre_dialysis_session,
			'fluids_volume_ml': fluids_volume_ml,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreDialysisDetailsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreDialysisDetails'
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
     
    except  PreDialysisDetailsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_predialysisdetails(predialysisdetails_id=None):
    """
    Retrieves and serializes a PreDialysisDetails instance by its ID or all instances if ID is None.
    
    Args:
        PreDialysisDetails_id (int, optional): ID of the PreDialysisDetails to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if predialysisdetails_id is not None:
            record = PreDialysisDetailsTemp.objects.get(pk=predialysisdetails_id,branch_id=branch_id)
            serializer = PreDialysisDetailsTempSerializer(record).data
        else:
            obj = PreDialysisDetailsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PreDialysisDetails')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PreDialysisDetails').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PreDialysisDetails')
            live_data = PreDialysisDetailsLiveSerializer(obj, many=True).data
            temp_data = PreDialysisDetailsTempSerializer(obj_pa, many=True).data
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


def view_predialysisdetails_single(code=None,uhid=None,visit_id=None):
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
        record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        
        if uhid and visit_id is not None:
            record = PreDialysisDetailsLive.objects.get(uhid=record2.code,visit_id=record3.code,branch_id=branch_id)
            print("recorddd==============",record)
            serializer = PreDialysisDetailsLiveSerializer(record).data
            print("serializer============",serializer)

            return success(serializer)
        else:
            record = PreDialysisDetailsLive.objects.get(pk=code,branch_id=branch_id)
            serializer = PreDialysisDetailsLiveSerializer(record).data
            
            return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_predialysisdetails(predialysisdetails_id,model_name):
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

        record = PreDialysisDetailsTemp.objects.get(pk=predialysisdetails_id,branch_id=branch_id)
        serializer = PreDialysisDetailsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'predialysisdetails':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_predialysisdetails(predialysisdetails_id,model_name):
    """
    Deletes a PreDialysisDetails instance with the given ID.
    
    Args:
        predialysisdetails_id (int): ID of the PreDialysisDetails to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreDialysisDetails', predialysisdetails_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, predialysisdetails_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=predialysisdetails_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PreDialysisDetailsLive.objects.get(pk=predialysisdetails_id,branch_id=branch_id)
            serializer = PreDialysisDetailsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PreDialysisDetails', predialysisdetails_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PreDialysisDetails':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PreDialysisDetailsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_predialysisdetails_tempdata(predialysisdetails_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreDialysisDetailsTemp.objects.get(code=predialysisdetails_id,branch_id=branch_id)
        serializer = PreDialysisDetailsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_predialysisdetails_live(predialysisdetails_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreDialysisDetailsLive.objects.get(code=predialysisdetails_id,branch_id=branch_id)
        serializer = PreDialysisDetailsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PreDialysisDetails(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreDialysisDetailsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PreDialysisDetailsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PreDialysisDetails(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreDialysisDetailsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PreDialysisDetailsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def pre_check(uhid,visit_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch.id 
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        data = PreEquipPreparationPreDialysisLive.objects.filter(uhid=record.code,visit_id=record1.code,branch_id=branch_id).last()
        print("dataaaaaaaaaaaaaaaaaa",data)
        if data is None:
            return success("True")
        else:
            return success(data.code)
    except Exception as e:
        return error(f"An error occurred: {e}")



def create_preequippreparationpredialysis(uhid, visit_id, pre_equip_name):
    """
    Creates a PreEquipPreparationPreDialysis instance with the provided data.
        Args:
        uhid, visit_id, pre_equip_name: Keyword arguments for PreEquipPreparationPreDialysis fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        data={'uhid': record.code,
			'visit_id': record1.code,
			'pre_equip_name': pre_equip_name,}
        data['code'] = generate_random_id('ABC')
        

        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PreEquipPreparationPreDialysisTempSerializer(data=data_create)
        serializer_live=PreEquipPreparationPreDialysisLiveSerializer(data=data)
        
        # Validate and save the serializer data
        print("serializer_live.is_valid()",serializer_live.is_valid())
        print("serializer_temp.is_valid()",serializer_temp.is_valid())
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PreEquipPreparationPreDialysis'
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

def update_preequippreparationpredialysis_temp(code,type,uhid=None, visit_id=None, pre_equip_name=None):
    """
    Updates a PreEquipPreparationPreDialysis instance with the provided data.
    
    Args:
        preequippreparationpredialysis_id (int): ID of the PreEquipPreparationPreDialysis to update.
        uhid=None, visit_id=None, pre_equip_name=None: Keyword arguments for PreEquipPreparationPreDialysis fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PreEquipPreparationPreDialysis',code):

            existing_instance = PreEquipPreparationPreDialysisTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'pre_equip_name': pre_equip_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreEquipPreparationPreDialysisTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreEquipPreparationPreDialysis'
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
			'pre_equip_name': pre_equip_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PreEquipPreparationPreDialysisTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PreEquipPreparationPreDialysis'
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
     
    except  PreEquipPreparationPreDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_preequippreparationpredialysis(preequippreparationpredialysis_id=None):
    """
    Retrieves and serializes a PreEquipPreparationPreDialysis instance by its ID or all instances if ID is None.
    Args:
        PreEquipPreparationPreDialysis_id (int, optional): ID of the PreEquipPreparationPreDialysis to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if preequippreparationpredialysis_id is not None:
            record = PreEquipPreparationPreDialysisTemp.objects.get(pk=preequippreparationpredialysis_id,branch_id=branch_id)
            serializer = PreEquipPreparationPreDialysisTempSerializer(record).data
        else:
            obj = PreEquipPreparationPreDialysisLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PreEquipPreparationPreDialysis')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PreEquipPreparationPreDialysis').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PreEquipPreparationPreDialysis')
            live_data = PreEquipPreparationPreDialysisLiveSerializer(obj, many=True).data
            temp_data = PreEquipPreparationPreDialysisTempSerializer(obj_pa, many=True).data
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


def view_preequippreparationpredialysis_single(code=None,uhid=None,visit_id=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch.id
        record2 = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record3 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        if uhid and visit_id is not None:
            record = PreEquipPreparationPreDialysisLive.objects.filter(uhid=record2.code,visit_id=record3.code,branch_id=branch_id).last()
            print("recorddd==============",record)
            serializer = PreEquipPreparationPreDialysisLiveViewSerializer(record).data
            print("serializer============",serializer)
            return success(serializer)
        else:
            record = PreEquipPreparationPreDialysisLive.objects.get(pk=code,branch_id=branch_id)
            serializer = PreEquipPreparationPreDialysisLiveViewSerializer(record).data
            return success(serializer)
    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_preequippreparationpredialysis(preequippreparationpredialysis_id,model_name):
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

        record = PreEquipPreparationPreDialysisTemp.objects.get(pk=preequippreparationpredialysis_id,branch_id=branch_id)
        serializer = PreEquipPreparationPreDialysisTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'preequippreparationpredialysis':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_preequippreparationpredialysis(preequippreparationpredialysis_id,model_name):
    """
    Deletes a PreEquipPreparationPreDialysis instance with the given ID.
    
    Args:
        preequippreparationpredialysis_id (int): ID of the PreEquipPreparationPreDialysis to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PreEquipPreparationPreDialysis', preequippreparationpredialysis_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, preequippreparationpredialysis_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=preequippreparationpredialysis_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PreEquipPreparationPreDialysisLive.objects.get(pk=preequippreparationpredialysis_id,branch_id=branch_id)
            serializer = PreEquipPreparationPreDialysisLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PreEquipPreparationPreDialysis', preequippreparationpredialysis_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PreEquipPreparationPreDialysis':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PreEquipPreparationPreDialysisLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_preequippreparationpredialysis_tempdata(preequippreparationpredialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreEquipPreparationPreDialysisTemp.objects.get(code=preequippreparationpredialysis_id,branch_id=branch_id)
        serializer = PreEquipPreparationPreDialysisTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_preequippreparationpredialysis_live(preequippreparationpredialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PreEquipPreparationPreDialysisLive.objects.get(code=preequippreparationpredialysis_id,branch_id=branch_id)
        serializer = PreEquipPreparationPreDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PreEquipPreparationPreDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreEquipPreparationPreDialysisTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PreEquipPreparationPreDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PreEquipPreparationPreDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PreEquipPreparationPreDialysisLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PreEquipPreparationPreDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_prescriptiondialysis(uhid, visit_id, dr_name, prescription_date, s_date, e_date, dry_weight, dry_weight_date, diagnosis, day1, shift1, duration, day2, weekly_frequency, shift2, day3, shift3, dialysis_membrane, day4, shift4, day5, shift5, dialysis_type, dialyzer, dialysate_temperature, k_meql, ca_meal, mg_meal, glucose, target_bvp, dialysate_flow, profile1, blood_flow, profile2, bicarb, profile3, na_meql, profile4, uf_rate, ufr_profile, heparin_type, initial_dose, interim_dose, total_heparin_bolus, hourly, cut_off_time, heparin_profile, comments, notes):
    """
    Creates a PrescriptionDialysis instance with the provided data.
        Args:
        uhid, visit_id, dr_name, prescription_date, s_date, e_date, dry_weight, dry_weight_date, diagnosis, day1, shift1, duration, day2, weekly_frequency, shift2, day3, shift3, dialysis_membrane, day4, shift4, day5, shift5, dialysis_type, dialyzer, dialysate_temperature, k_meql, ca_meal, mg_meal, glucose, target_bvp, dialysate_flow, profile1, blood_flow, profile2, bicarb, profile3, na_meql, profile4, uf_rate, ufr_profile, heparin_type, initial_dose, interim_dose, total_heparin_bolus, hourly, cut_off_time, heparin_profile, comments, notes: Keyword arguments for PrescriptionDialysis fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        
        data={'uhid': record.code,
			'visit_id': record1.code,
			'dr_name': dr_name,
			'prescription_date': prescription_date,
			's_date': s_date,
			'e_date': e_date,
			'dry_weight': dry_weight,
			'dry_weight_date': dry_weight_date,
			'diagnosis': diagnosis,
			'day1': day1,
			'shift1': shift1,
			'duration': duration,
			'day2': day2,
			'weekly_frequency': weekly_frequency,
			'shift2': shift2,
			'day3': day3,
			'shift3': shift3,
			'dialysis_membrane': dialysis_membrane,
			'day4': day4,
			'shift4': shift4,
			'day5': day5,
			'shift5': shift5,
			'dialysis_type': dialysis_type,
			'dialyzer': dialyzer,
			'dialysate_temperature': dialysate_temperature,
			'k_meql': k_meql,
			'ca_meal': ca_meal,
			'mg_meal': mg_meal,
			'glucose': glucose,
			'target_bvp': target_bvp,
			'dialysate_flow': dialysate_flow,
			'profile1': profile1,
			'blood_flow': blood_flow,
			'profile2': profile2,
			'bicarb': bicarb,
			'profile3': profile3,
			'na_meql': na_meql,
			'profile4': profile4,
			'uf_rate': uf_rate,
			'ufr_profile': ufr_profile,
			'heparin_type': heparin_type,
			'initial_dose': initial_dose,
			'interim_dose': interim_dose,
			'total_heparin_bolus': total_heparin_bolus,
			'hourly': hourly,
			'cut_off_time': cut_off_time,
			'heparin_profile': heparin_profile,
			'comments': comments,
			'notes': notes,}
        
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PrescriptionDialysisTempSerializer(data=data_create)
        serializer_live=PrescriptionDialysisLiveSerializer(data=data)
        
        # Validate and save the serializer data


        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PrescriptionDialysis'
            record_id=temp_instance.pk


            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                status=PatientVisitMainsLive.objects.get(branch_id=branch_id,visit_id=visit_id)
                status.dialysis_status="Prepared"
                status.save()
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

def update_prescriptiondialysis_temp(code,type,uhid=None, visit_id=None, dr_name=None, prescription_date=None, s_date=None, e_date=None, dry_weight=None, dry_weight_date=None, diagnosis=None, day1=None, shift1=None, duration=None, day2=None, weekly_frequency=None, shift2=None, day3=None, shift3=None, dialysis_membrane=None, day4=None, shift4=None, day5=None, shift5=None, dialysis_type=None, dialyzer=None, dialysate_temperature=None, k_meql=None, ca_meal=None, mg_meal=None, glucose=None, target_bvp=None, dialysate_flow=None, profile1=None, blood_flow=None, profile2=None, bicarb=None, profile3=None, na_meql=None, profile4=None, uf_rate=None, ufr_profile=None, heparin_type=None, initial_dose=None, interim_dose=None, total_heparin_bolus=None, hourly=None, cut_off_time=None, heparin_profile=None, comments=None, notes=None):
    """
    Updates a PrescriptionDialysis instance with the provided data.
    
    Args:
        prescriptiondialysis_id (int): ID of the PrescriptionDialysis to update.
        uhid=None, visit_id=None, dr_name=None, prescription_date=None, s_date=None, e_date=None, dry_weight=None, dry_weight_date=None, diagnosis=None, day1=None, shift1=None, duration=None, day2=None, weekly_frequency=None, shift2=None, day3=None, shift3=None, dialysis_membrane=None, day4=None, shift4=None, day5=None, shift5=None, dialysis_type=None, dialyzer=None, dialysate_temperature=None, k_meql=None, ca_meal=None, mg_meal=None, glucose=None, target_bvp=None, dialysate_flow=None, profile1=None, blood_flow=None, profile2=None, bicarb=None, profile3=None, na_meql=None, profile4=None, uf_rate=None, ufr_profile=None, heparin_type=None, initial_dose=None, interim_dose=None, total_heparin_bolus=None, hourly=None, cut_off_time=None, heparin_profile=None, comments=None, notes=None: Keyword arguments for PrescriptionDialysis fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PrescriptionDialysis',code):

            existing_instance = PrescriptionDialysisTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'dr_name': dr_name,
			'prescription_date': prescription_date,
			's_date': s_date,
			'e_date': e_date,
			'dry_weight': dry_weight,
			'dry_weight_date': dry_weight_date,
			'diagnosis': diagnosis,
			'day1': day1,
			'shift1': shift1,
			'duration': duration,
			'day2': day2,
			'weekly_frequency': weekly_frequency,
			'shift2': shift2,
			'day3': day3,
			'shift3': shift3,
			'dialysis_membrane': dialysis_membrane,
			'day4': day4,
			'shift4': shift4,
			'day5': day5,
			'shift5': shift5,
			'dialysis_type': dialysis_type,
			'dialyzer': dialyzer,
			'dialysate_temperature': dialysate_temperature,
			'k_meql': k_meql,
			'ca_meal': ca_meal,
			'mg_meal': mg_meal,
			'glucose': glucose,
			'target_bvp': target_bvp,
			'dialysate_flow': dialysate_flow,
			'profile1': profile1,
			'blood_flow': blood_flow,
			'profile2': profile2,
			'bicarb': bicarb,
			'profile3': profile3,
			'na_meql': na_meql,
			'profile4': profile4,
			'uf_rate': uf_rate,
			'ufr_profile': ufr_profile,
			'heparin_type': heparin_type,
			'initial_dose': initial_dose,
			'interim_dose': interim_dose,
			'total_heparin_bolus': total_heparin_bolus,
			'hourly': hourly,
			'cut_off_time': cut_off_time,
			'heparin_profile': heparin_profile,
			'comments': comments,
			'notes': notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PrescriptionDialysisTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PrescriptionDialysis'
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
			'dr_name': dr_name,
			'prescription_date': prescription_date,
			's_date': s_date,
			'e_date': e_date,
			'dry_weight': dry_weight,
			'dry_weight_date': dry_weight_date,
			'diagnosis': diagnosis,
			'day1': day1,
			'shift1': shift1,
			'duration': duration,
			'day2': day2,
			'weekly_frequency': weekly_frequency,
			'shift2': shift2,
			'day3': day3,
			'shift3': shift3,
			'dialysis_membrane': dialysis_membrane,
			'day4': day4,
			'shift4': shift4,
			'day5': day5,
			'shift5': shift5,
			'dialysis_type': dialysis_type,
			'dialyzer': dialyzer,
			'dialysate_temperature': dialysate_temperature,
			'k_meql': k_meql,
			'ca_meal': ca_meal,
			'mg_meal': mg_meal,
			'glucose': glucose,
			'target_bvp': target_bvp,
			'dialysate_flow': dialysate_flow,
			'profile1': profile1,
			'blood_flow': blood_flow,
			'profile2': profile2,
			'bicarb': bicarb,
			'profile3': profile3,
			'na_meql': na_meql,
			'profile4': profile4,
			'uf_rate': uf_rate,
			'ufr_profile': ufr_profile,
			'heparin_type': heparin_type,
			'initial_dose': initial_dose,
			'interim_dose': interim_dose,
			'total_heparin_bolus': total_heparin_bolus,
			'hourly': hourly,
			'cut_off_time': cut_off_time,
			'heparin_profile': heparin_profile,
			'comments': comments,
			'notes': notes,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PrescriptionDialysisTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PrescriptionDialysis'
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
     
    except  PrescriptionDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_prescriptiondialysis(prescriptiondialysis_id=None):
    """
    Retrieves and serializes a PrescriptionDialysis instance by its ID or all instances if ID is None.
    
    Args:
        PrescriptionDialysis_id (int, optional): ID of the PrescriptionDialysis to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if prescriptiondialysis_id is not None:
            record = PrescriptionDialysisTemp.objects.get(pk=prescriptiondialysis_id,branch_id=branch_id)
            serializer = PrescriptionDialysisTempSerializer(record).data
        else:
            obj = PrescriptionDialysisLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PrescriptionDialysis')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PrescriptionDialysis').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PrescriptionDialysis')
            live_data = PrescriptionDialysisLiveSerializer(obj, many=True).data
            temp_data = PrescriptionDialysisTempSerializer(obj_pa, many=True).data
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


def view_prescriptiondialysis_single(code):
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

        record = PrescriptionDialysisLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PrescriptionDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_prescriptiondialysis(prescriptiondialysis_id,model_name):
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

        record = PrescriptionDialysisTemp.objects.get(pk=prescriptiondialysis_id,branch_id=branch_id)
        serializer = PrescriptionDialysisTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'prescriptiondialysis':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_prescriptiondialysis(prescriptiondialysis_id,model_name):
    """
    Deletes a PrescriptionDialysis instance with the given ID.
    
    Args:
        prescriptiondialysis_id (int): ID of the PrescriptionDialysis to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PrescriptionDialysis', prescriptiondialysis_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, prescriptiondialysis_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=prescriptiondialysis_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PrescriptionDialysisLive.objects.get(pk=prescriptiondialysis_id,branch_id=branch_id)
            serializer = PrescriptionDialysisLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PrescriptionDialysis', prescriptiondialysis_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PrescriptionDialysis':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PrescriptionDialysisLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_prescriptiondialysis_tempdata(prescriptiondialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PrescriptionDialysisTemp.objects.get(code=prescriptiondialysis_id,branch_id=branch_id)
        serializer = PrescriptionDialysisTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_prescriptiondialysis_live(prescriptiondialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PrescriptionDialysisLive.objects.get(code=prescriptiondialysis_id,branch_id=branch_id)
        serializer = PrescriptionDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PrescriptionDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PrescriptionDialysisTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PrescriptionDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PrescriptionDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PrescriptionDialysisLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PrescriptionDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_intradialysis(uhid, visit_id, status, completion_status):
    """
    Creates a IntraDialysis instance with the provided data.
        Args:
        uhid, visit_id, status, completion_status: Keyword arguments for IntraDialysis fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        data={'uhid': record.code,
			'visit_id': record1.code,
			'status': status,
			'completion_status': completion_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = IntraDialysisTempSerializer(data=data_create)
        serializer_live=IntraDialysisLiveSerializer(data=data)
        print("hloooooooooooooooo")
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type                 

            model_name='IntraDialysis'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                status=PatientVisitMainsLive.objects.filter(branch_id=branch_id,visit_id=visit_id).last()
                status.dialysis_status="Completed"
                status.save()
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

def update_intradialysis_temp(code,type,uhid=None, visit_id=None, status=None, completion_status=None):
    """
    Updates a IntraDialysis instance with the provided data.
    
    Args:
        intradialysis_id (int): ID of the IntraDialysis to update.
        uhid=None, visit_id=None, status=None, completion_status=None: Keyword arguments for IntraDialysis fields to update.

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

        if  is_have_permission(request,APP_NAME, 'IntraDialysis',code):

            existing_instance = IntraDialysisTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'status': status,
			'completion_status': completion_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IntraDialysisTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IntraDialysis'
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
			'status': status,
			'completion_status': completion_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = IntraDialysisTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='IntraDialysis'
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
     
    except  IntraDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_intradialysis(intradialysis_id=None):
    """
    Retrieves and serializes a IntraDialysis instance by its ID or all instances if ID is None.
    
    Args:
        IntraDialysis_id (int, optional): ID of the IntraDialysis to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if intradialysis_id is not None:
            record = IntraDialysisTemp.objects.get(pk=intradialysis_id,branch_id=branch_id)
            serializer = IntraDialysisTempSerializer(record).data
        else:
            obj = IntraDialysisLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='IntraDialysis')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'IntraDialysis').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'IntraDialysis')
            live_data = IntraDialysisLiveSerializer(obj, many=True).data
            temp_data = IntraDialysisTempSerializer(obj_pa, many=True).data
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


def view_intradialysis_single(code):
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

        record = IntraDialysisLive.objects.get(pk=code,branch_id=branch_id)
        serializer = IntraDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_intradialysis(intradialysis_id,model_name):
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

        record = IntraDialysisTemp.objects.get(pk=intradialysis_id,branch_id=branch_id)
        serializer = IntraDialysisTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'intradialysis':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_intradialysis(intradialysis_id,model_name):
    """
    Deletes a IntraDialysis instance with the given ID.
    
    Args:
        intradialysis_id (int): ID of the IntraDialysis to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'IntraDialysis', intradialysis_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, intradialysis_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=intradialysis_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = IntraDialysisLive.objects.get(pk=intradialysis_id,branch_id=branch_id)
            serializer = IntraDialysisLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'IntraDialysis', intradialysis_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'IntraDialysis':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except IntraDialysisLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_intradialysis_tempdata(intradialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IntraDialysisTemp.objects.get(code=intradialysis_id,branch_id=branch_id)
        serializer = IntraDialysisTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_intradialysis_live(intradialysis_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = IntraDialysisLive.objects.get(code=intradialysis_id,branch_id=branch_id)
        serializer = IntraDialysisLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_IntraDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IntraDialysisTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except IntraDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_IntraDialysis(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=IntraDialysisLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except IntraDialysisTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


import platform

def all_dialysis_pat():
    from registration.serializers import PatientVisitMainsLiveSerializer
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required') 
        
        branch_id = request.user.branch.id
        records = PatientVisitMainsLive.objects.filter(
            is_deactivate=False, 
            branch_id=branch_id, 
            clinical_department__clinical_department='Nephrology'
        )
        
        result = []
        
        for record in records:
            patient = record.uhid  
            
            if not patient:
                continue

            patient_name = f"{patient.first_name} {getattr(patient, 'middle_name', '')} {patient.last_name}".strip()
            patient_age = str(getattr(patient, 'age', 'N/A'))
            patient_phone = str(getattr(patient, 'patient_phone', 'N/A'))
            patient_gender = str(getattr(patient.gender, 'gender', 'Unknown'))
            
            visit_date_time = getattr(record, 'visit_date_time', None)
            if visit_date_time:
                if platform.system() == "Windows":
                    visit_date_time = visit_date_time.strftime("%b. %d, %Y, %#I:%M %p").lower()
                else:
                    visit_date_time = visit_date_time.strftime("%b. %d, %Y, %-I:%M %p").lower()
            else:
                visit_date_time = "N/A"
            
            record_data = PatientVisitMainsLiveSerializer(record).data
            record_data.update({
                'patient_name': patient_name,
                'patient_age': patient_age,
                'patient_phone': patient_phone,
                'patient_gender': patient_gender,
                'visit_date_time': visit_date_time,
            })
            
            result.append(record_data)
        
        serializer = {'PatientVisitMain': result}                    
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def status_updating_dialysis(uhid, visit_id, dialysis_status):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required') 
        branch_id = request.user.branch.id
        record=PatientVisitMainsLive.objects.filter(uhid=uhid,branch=branch_id,visit_id=visit_id)
        if record:
            record.dialysis_status=dialysis_status
            return success('Status updated successfully')
        else:
            return error('Record not found')
    except Exception as e:
        return error(f"An error occurred: {e}")
    


#mani


from registration.models import *
from master.models import *


def create_temporaryaccess(uhid, visit_id, temp_aces, date_initiation, doctor_name, access_site, date_failure, remark, hospital_name):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)

        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
        data={'uhid': record.code,
			'visit_id': record1.code,
			'temp_aces': temp_aces,
			'date_initiation': date_initiation,
			'doctor_name': doctor_name,
			'access_site': access_site,
			'date_failure': date_failure,
			'remark': remark,
			'hospital_name': hospital_name,
            }
        data['code'] = generate_random_id('ABC')
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = TemporaryAccessTempSerializer(data=data_create)
        serializer_live=TemporaryAccessLiveSerializer(data=data)
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='TemporaryAccess'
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

def update_temporaryaccess_temp(code,type,uhid=None, visit_id=None, temp_aces=None, date_initiation=None, doctor_name=None, access_site=None, date_failure=None, remark=None, hospital_name=None):
    try:
        #Get the current request
        request = get_current_request()

        # Check if the user is authenticated
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'TemporaryAccess',code):

            existing_instance = TemporaryAccessTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'temp_aces': temp_aces,
			'date_initiation': date_initiation,
			'doctor_name': doctor_name,
			'access_site': access_site,
			'date_failure': date_failure,
			'remark': remark,
			'hospital_name': hospital_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = TemporaryAccessTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='TemporaryAccess'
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
			'temp_aces': temp_aces,
			'date_initiation': date_initiation,
			'doctor_name': doctor_name,
			'access_site': access_site,
			'date_failure': date_failure,
			'remark': remark,
			'hospital_name': hospital_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = TemporaryAccessTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='TemporaryAccess'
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
     
    except  TemporaryAccessTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_temporaryaccess(temporaryaccess_id=None,uhid=None,visit_id=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if temporaryaccess_id is not None:
            record = TemporaryAccessTemp.objects.get(pk=temporaryaccess_id,branch_id=branch_id)
            serializer = TemporaryAccessTempSerializer(record).data
        elif uhid is not None and visit_id is not None:
            record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
            record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)
            record = TemporaryAccessLive.objects.filter(uhid=record.code,visit_id=record1.code,branch_id=branch_id)
            live_data = TemporaryAccessLiveSerializer(record,many=True).data
            serializer={
                'obj1':live_data,}
        else:
            obj = TemporaryAccessLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='TemporaryAccess')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'TemporaryAccess').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'TemporaryAccess')
            live_data = TemporaryAccessLiveSerializer(obj, many=True).data
            temp_data = TemporaryAccessTempSerializer(obj_pa, many=True).data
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


def view_temporaryaccess_single(code):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TemporaryAccessLive.objects.get(pk=code,branch_id=branch_id)
        serializer = TemporaryAccessLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_temporaryaccess(temporaryaccess_id,model_name):    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TemporaryAccessTemp.objects.get(pk=temporaryaccess_id,branch_id=branch_id)
        serializer = TemporaryAccessTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'temporaryaccess':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_temporaryaccess(temporaryaccess_id,model_name):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'TemporaryAccess', temporaryaccess_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, temporaryaccess_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=temporaryaccess_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = TemporaryAccessLive.objects.get(pk=temporaryaccess_id,branch_id=branch_id)
            serializer = TemporaryAccessLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'TemporaryAccess', temporaryaccess_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'temporaryAccess':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except TemporaryAccessLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_temporaryaccess_tempdata(temporaryaccess_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TemporaryAccessTemp.objects.get(code=temporaryaccess_id,branch_id=branch_id)
        serializer = TemporaryAccessTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_temporaryaccess_live(temporaryaccess_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = TemporaryAccessLive.objects.get(code=temporaryaccess_id,branch_id=branch_id)
        serializer = TemporaryAccessLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_temporaryAccess(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=TemporaryAccessTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except TemporaryAccessTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_temporaryAccess(table_name,approval_user_id,pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=TemporaryAccessLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except TemporaryAccessTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




def create_sessionnote(uhid, visit_id, time, plan, intervention, evalution):
    """
    Creates a SessionNote instance with the provided data.
        Args:
        uhid, visit_id, time, plan, intervention, evalution: Keyword arguments for SessionNote fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        record = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid,branch_id=branch_id)
        record1 = PatientVisitMainsLive.objects.get(visit_id=visit_id,branch_id=branch_id)

        data={'uhid': record.code,
			'visit_id': record1.code,
			'time': time,
			'plan': plan,
			'intervention': intervention,
			'evalution': evalution,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = SessionNoteTempSerializer(data=data_create)
        serializer_live=SessionNoteLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='SessionNote'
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

def update_sessionnote_temp(code,type,uhid=None, visit_id=None, time=None, plan=None, intervention=None, evalution=None):
    """
    Updates a SessionNote instance with the provided data.
    
    Args:
        sessionnote_id (int): ID of the SessionNote to update.
        uhid=None, visit_id=None, time=None, plan=None, intervention=None, evalution=None: Keyword arguments for SessionNote fields to update.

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

        if  is_have_permission(request,APP_NAME, 'SessionNote',code):

            existing_instance = SessionNoteTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id,
			'time': time,
			'plan': plan,
			'intervention': intervention,
			'evalution': evalution,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = SessionNoteTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='SessionNote'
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
			'time': time,
			'plan': plan,
			'intervention': intervention,
			'evalution': evalution,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = SessionNoteTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='SessionNote'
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
     
    except  SessionNoteTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_sessionnote(sessionnote_id=None):
    """
    Retrieves and serializes a SessionNote instance by its ID or all instances if ID is None.
    
    Args:
        SessionNote_id (int, optional): ID of the SessionNote to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if sessionnote_id is not None:
            record = SessionNoteTemp.objects.get(pk=sessionnote_id,branch_id=branch_id)
            serializer = SessionNoteTempSerializer(record).data
        else:
            obj = SessionNoteLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='SessionNote')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'SessionNote').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'SessionNote')
            live_data = SessionNoteLiveSerializer(obj, many=True).data
            temp_data = SessionNoteTempSerializer(obj_pa, many=True).data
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


def view_sessionnote_single(code):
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

        record = SessionNoteLive.objects.get(pk=code,branch_id=branch_id)
        serializer = SessionNoteLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_sessionnote(sessionnote_id,model_name):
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

        record = SessionNoteTemp.objects.get(pk=sessionnote_id,branch_id=branch_id)
        serializer = SessionNoteTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'sessionnote':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_sessionnote(sessionnote_id,model_name):
    """
    Deletes a SessionNote instance with the given ID.
    
    Args:
        sessionnote_id (int): ID of the SessionNote to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'SessionNote', sessionnote_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, sessionnote_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=sessionnote_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = SessionNoteLive.objects.get(pk=sessionnote_id,branch_id=branch_id)
            serializer = SessionNoteLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'SessionNote', sessionnote_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'SessionNote':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except SessionNoteLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_sessionnote_tempdata(sessionnote_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SessionNoteTemp.objects.get(code=sessionnote_id,branch_id=branch_id)
        serializer = SessionNoteTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_sessionnote_live(sessionnote_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = SessionNoteLive.objects.get(code=sessionnote_id,branch_id=branch_id)
        serializer = SessionNoteLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_SessionNote(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=SessionNoteTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except SessionNoteTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_SessionNote(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=SessionNoteLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except SessionNoteTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

