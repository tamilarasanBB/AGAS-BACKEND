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


def create_dietfoods(diettype, food_time, dietfood, food_type, protein, fats, carbohydrate, calories, measure, status, description):
    """
    Creates a DietFoods instance with the provided data.
        Args:
        diettype, food_time, dietfood, food_type, protein, fats, carbohydrate, calories, measure, status, description: Keyword arguments for DietFoods fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'diettype': diettype,
			'food_time': food_time,
			'dietfood': dietfood,
			'food_type': food_type,
			'protein': protein,
			'fats': fats,
			'carbohydrate': carbohydrate,
			'calories': calories,
			'measure': measure,
			'status': status,
			'description': description,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DietFoodsTempSerializer(data=data_create)
        serializer_live=DietFoodsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DietFoods'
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

def update_dietfoods_temp(code,type,diettype=None, food_time=None, dietfood=None, food_type=None, protein=None, fats=None, carbohydrate=None, calories=None, measure=None, status=None, description=None):
    """
    Updates a DietFoods instance with the provided data.
    
    Args:
        dietfoods_id (int): ID of the DietFoods to update.
        diettype=None, food_time=None, dietfood=None, food_type=None, protein=None, fats=None, carbohydrate=None, calories=None, measure=None, status=None, description=None: Keyword arguments for DietFoods fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DietFoods',code):

            existing_instance = DietFoodsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'diettype': diettype,
			'food_time': food_time,
			'dietfood': dietfood,
			'food_type': food_type,
			'protein': protein,
			'fats': fats,
			'carbohydrate': carbohydrate,
			'calories': calories,
			'measure': measure,
			'status': status,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DietFoodsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DietFoods'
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
                data={'diettype': diettype,
			'food_time': food_time,
			'dietfood': dietfood,
			'food_type': food_type,
			'protein': protein,
			'fats': fats,
			'carbohydrate': carbohydrate,
			'calories': calories,
			'measure': measure,
			'status': status,
			'description': description,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DietFoodsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DietFoods'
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
     
    except  DietFoodsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_dietfoods(dietfoods_id=None):
    """
    Retrieves and serializes a DietFoods instance by its ID or all instances if ID is None.
    
    Args:
        DietFoods_id (int, optional): ID of the DietFoods to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if dietfoods_id is not None:
            record = DietFoodsTemp.objects.get(pk=dietfoods_id,branch_id=branch_id)
            serializer = DietFoodsTempSerializer(record).data
        else:
            obj = DietFoodsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DietFoods')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DietFoods').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DietFoods')
            live_data = DietFoodsLiveSerializer(obj, many=True).data
            temp_data = DietFoodsTempSerializer(obj_pa, many=True).data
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


def view_dietfoods_single(code):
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

        record = DietFoodsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DietFoodsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_dietfoods(dietfoods_id,model_name):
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

        record = DietFoodsTemp.objects.get(pk=dietfoods_id,branch_id=branch_id)
        serializer = DietFoodsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'dietfoods':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_dietfoods(dietfoods_id,model_name):
    """
    Deletes a DietFoods instance with the given ID.
    
    Args:
        dietfoods_id (int): ID of the DietFoods to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DietFoods', dietfoods_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, dietfoods_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=dietfoods_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DietFoodsLive.objects.get(pk=dietfoods_id,branch_id=branch_id)
            serializer = DietFoodsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DietFoods', dietfoods_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DietFoods':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DietFoodsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_dietfoods_tempdata(dietfoods_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DietFoodsTemp.objects.get(code=dietfoods_id,branch_id=branch_id)
        serializer = DietFoodsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_dietfoods_live(dietfoods_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DietFoodsLive.objects.get(code=dietfoods_id,branch_id=branch_id)
        serializer = DietFoodsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DietFoods(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DietFoodsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DietFoodsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DietFoods(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DietFoodsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DietFoodsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from master.models import *


def create_doctorprescription(uhid, admission_id, consultant, patient_weight, patient_height, bmi, food_prefer_type, allergy_there, allergy_foods, from_date, to_date, no_date, patient_type, diet_type, lifestyle, adjust_weight, protein_requirement, body_type, health, goals):
    """
    Creates a DoctorPrescription instance with the provided data.
        Args:
        uhid, admission_id, consultant, patient_weight, patient_height, bmi, food_prefer_type, allergy_there, allergy_foods, from_date, to_date, no_date, patient_type, diet_type, lifestyle, adjust_weight, protein_requirement, body_type, health, goals: Keyword arguments for DoctorPrescription fields.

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
			'consultant': consultant,
			'patient_weight': patient_weight,
			'patient_height': patient_height,
			'bmi': bmi,
			'food_prefer_type': food_prefer_type,
			'allergy_there': allergy_there,
			'allergy_foods': allergy_foods,
			'from_date': from_date,
			'to_date': to_date,
			'no_date': no_date,
			'patient_type': patient_type,
			'diet_type': diet_type,
			'lifestyle': lifestyle,
			'adjust_weight': adjust_weight,
			'protein_requirement': protein_requirement,
			'body_type': body_type,
			'health': health,
			'goals': goals,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = DoctorPrescriptionTempSerializer(data=data_create)
        serializer_live=DoctorPrescriptionLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='DoctorPrescription'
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

def update_doctorprescription_temp(code,type,uhid=None, admission_id=None, consultant=None, patient_weight=None, patient_height=None, bmi=None, food_prefer_type=None, allergy_there=None, allergy_foods=None, from_date=None, to_date=None, no_date=None, patient_type=None, diet_type=None, lifestyle=None, adjust_weight=None, protein_requirement=None, body_type=None, health=None, goals=None):
    """
    Updates a DoctorPrescription instance with the provided data.
    
    Args:
        doctorprescription_id (int): ID of the DoctorPrescription to update.
        uhid=None, admission_id=None, consultant=None, patient_weight=None, patient_height=None, bmi=None, food_prefer_type=None, allergy_there=None, allergy_foods=None, from_date=None, to_date=None, no_date=None, patient_type=None, diet_type=None, lifestyle=None, adjust_weight=None, protein_requirement=None, body_type=None, health=None, goals=None: Keyword arguments for DoctorPrescription fields to update.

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

        if  is_have_permission(request,APP_NAME, 'DoctorPrescription',code):

            existing_instance = DoctorPrescriptionTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'consultant': consultant,
			'patient_weight': patient_weight,
			'patient_height': patient_height,
			'bmi': bmi,
			'food_prefer_type': food_prefer_type,
			'allergy_there': allergy_there,
			'allergy_foods': allergy_foods,
			'from_date': from_date,
			'to_date': to_date,
			'no_date': no_date,
			'patient_type': patient_type,
			'diet_type': diet_type,
			'lifestyle': lifestyle,
			'adjust_weight': adjust_weight,
			'protein_requirement': protein_requirement,
			'body_type': body_type,
			'health': health,
			'goals': goals,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorPrescriptionTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorPrescription'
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
			'consultant': consultant,
			'patient_weight': patient_weight,
			'patient_height': patient_height,
			'bmi': bmi,
			'food_prefer_type': food_prefer_type,
			'allergy_there': allergy_there,
			'allergy_foods': allergy_foods,
			'from_date': from_date,
			'to_date': to_date,
			'no_date': no_date,
			'patient_type': patient_type,
			'diet_type': diet_type,
			'lifestyle': lifestyle,
			'adjust_weight': adjust_weight,
			'protein_requirement': protein_requirement,
			'body_type': body_type,
			'health': health,
			'goals': goals,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = DoctorPrescriptionTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='DoctorPrescription'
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
     
    except  DoctorPrescriptionTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_doctorprescription(doctorprescription_id=None):
    """
    Retrieves and serializes a DoctorPrescription instance by its ID or all instances if ID is None.
    
    Args:
        DoctorPrescription_id (int, optional): ID of the DoctorPrescription to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if doctorprescription_id is not None:
            record = DoctorPrescriptionTemp.objects.get(pk=doctorprescription_id,branch_id=branch_id)
            serializer = DoctorPrescriptionTempSerializer(record).data
        else:
            obj = DoctorPrescriptionLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='DoctorPrescription')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'DoctorPrescription').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'DoctorPrescription')
            live_data = DoctorPrescriptionLiveSerializer(obj, many=True).data
            temp_data = DoctorPrescriptionTempSerializer(obj_pa, many=True).data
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


def view_doctorprescription_single(code):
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

        record = DoctorPrescriptionLive.objects.get(pk=code,branch_id=branch_id)
        serializer = DoctorPrescriptionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_doctorprescription(doctorprescription_id,model_name):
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

        record = DoctorPrescriptionTemp.objects.get(pk=doctorprescription_id,branch_id=branch_id)
        serializer = DoctorPrescriptionTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'doctorprescription':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_doctorprescription(doctorprescription_id,model_name):
    """
    Deletes a DoctorPrescription instance with the given ID.
    
    Args:
        doctorprescription_id (int): ID of the DoctorPrescription to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'DoctorPrescription', doctorprescription_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, doctorprescription_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=doctorprescription_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = DoctorPrescriptionLive.objects.get(pk=doctorprescription_id,branch_id=branch_id)
            serializer = DoctorPrescriptionLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'DoctorPrescription', doctorprescription_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'DoctorPrescription':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except DoctorPrescriptionLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_doctorprescription_tempdata(doctorprescription_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorPrescriptionTemp.objects.get(code=doctorprescription_id,branch_id=branch_id)
        serializer = DoctorPrescriptionTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_doctorprescription_live(doctorprescription_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = DoctorPrescriptionLive.objects.get(code=doctorprescription_id,branch_id=branch_id)
        serializer = DoctorPrescriptionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_DoctorPrescription(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorPrescriptionTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except DoctorPrescriptionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_DoctorPrescription(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=DoctorPrescriptionLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except DoctorPrescriptionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from in_patient.models import *
from diet.models import *


def create_foodchart(uhid, admission_id, date, dietician_name, timing, food, measure, protein, fats, carbohydrate, calories, total, description, status):
    """
    Creates a FoodChart instance with the provided data.
        Args:
        uhid, admission_id, date, dietician_name, timing, food, measure, protein, fats, carbohydrate, calories, total, description, status: Keyword arguments for FoodChart fields.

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
			'date': date,
			'dietician_name': dietician_name,
			'timing': timing,
			'food': food,
			'measure': measure,
			'protein': protein,
			'fats': fats,
			'carbohydrate': carbohydrate,
			'calories': calories,
			'total': total,
			'description': description,
			'status': status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = FoodChartTempSerializer(data=data_create)
        serializer_live=FoodChartLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='FoodChart'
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

def update_foodchart_temp(code,type,uhid=None, admission_id=None, date=None, dietician_name=None, timing=None, food=None, measure=None, protein=None, fats=None, carbohydrate=None, calories=None, total=None, description=None, status=None):
    """
    Updates a FoodChart instance with the provided data.
    
    Args:
        foodchart_id (int): ID of the FoodChart to update.
        uhid=None, admission_id=None, date=None, dietician_name=None, timing=None, food=None, measure=None, protein=None, fats=None, carbohydrate=None, calories=None, total=None, description=None, status=None: Keyword arguments for FoodChart fields to update.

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

        if  is_have_permission(request,APP_NAME, 'FoodChart',code):

            existing_instance = FoodChartTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'admission_id': admission_id,
			'date': date,
			'dietician_name': dietician_name,
			'timing': timing,
			'food': food,
			'measure': measure,
			'protein': protein,
			'fats': fats,
			'carbohydrate': carbohydrate,
			'calories': calories,
			'total': total,
			'description': description,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FoodChartTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FoodChart'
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
			'date': date,
			'dietician_name': dietician_name,
			'timing': timing,
			'food': food,
			'measure': measure,
			'protein': protein,
			'fats': fats,
			'carbohydrate': carbohydrate,
			'calories': calories,
			'total': total,
			'description': description,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FoodChartTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FoodChart'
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
     
    except  FoodChartTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_foodchart(foodchart_id=None):
    """
    Retrieves and serializes a FoodChart instance by its ID or all instances if ID is None.
    
    Args:
        FoodChart_id (int, optional): ID of the FoodChart to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if foodchart_id is not None:
            record = FoodChartTemp.objects.get(pk=foodchart_id,branch_id=branch_id)
            serializer = FoodChartTempSerializer(record).data
        else:
            obj = FoodChartLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='FoodChart')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'FoodChart').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'FoodChart')
            live_data = FoodChartLiveSerializer(obj, many=True).data
            temp_data = FoodChartTempSerializer(obj_pa, many=True).data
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


def view_foodchart_single(code):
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

        record = FoodChartLive.objects.get(pk=code,branch_id=branch_id)
        serializer = FoodChartLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_foodchart(foodchart_id,model_name):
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

        record = FoodChartTemp.objects.get(pk=foodchart_id,branch_id=branch_id)
        serializer = FoodChartTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'foodchart':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_foodchart(foodchart_id,model_name):
    """
    Deletes a FoodChart instance with the given ID.
    
    Args:
        foodchart_id (int): ID of the FoodChart to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'FoodChart', foodchart_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, foodchart_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=foodchart_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = FoodChartLive.objects.get(pk=foodchart_id,branch_id=branch_id)
            serializer = FoodChartLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'FoodChart', foodchart_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'FoodChart':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except FoodChartLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_foodchart_tempdata(foodchart_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FoodChartTemp.objects.get(code=foodchart_id,branch_id=branch_id)
        serializer = FoodChartTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_foodchart_live(foodchart_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FoodChartLive.objects.get(code=foodchart_id,branch_id=branch_id)
        serializer = FoodChartLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_FoodChart(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FoodChartTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except FoodChartTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_FoodChart(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FoodChartLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except FoodChartTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    
def update_discharge_status(code=None,uhid_code=None, admission_id_code=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        print('=====================',uhid_code, admission_id_code)
        uhid=PatientsRegistrationsAllInOneLive.objects.get(pk=uhid_code,branch_id=branch_id)
        # admission = get_object_or_404(AdmissionInfos, uhid_code=uhid_code, admission_id_code=admission_id_code)
        admission= AdmissionInfosLive.objects.get(uhid=uhid,code=admission_id_code,branch_id=branch_id)
        print('=====================',admission)
        admission.is_discharged = True  # Add this field to your model
        admission.save()
        return success("Discharge status updated successfully.")

    except Exception as e:
        return error(f"An error occurred: {e}")


