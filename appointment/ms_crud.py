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


def create_bookedappointments(admin, patient_id, first_name, middle_name, last_name, patient_gender, patient_appointment_date, patient_appointment_id, patient_age, patient_mobile_number, patient_email_id, patient_schedule_date_and_time, patient_scheduled_id, patient_payment_mode, doctor_name):
    """
    Creates a BookedAppointments instance with the provided data.
        Args:
        admin, patient_id, first_name, middle_name, last_name, patient_gender, patient_appointment_date, patient_appointment_id, patient_age, patient_mobile_number, patient_email_id, patient_schedule_date_and_time, patient_scheduled_id, patient_payment_mode, doctor_name: Keyword arguments for BookedAppointments fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'admin': admin,
			'patient_id': patient_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'patient_gender': patient_gender,
			'patient_appointment_date': patient_appointment_date,
			'patient_appointment_id': patient_appointment_id,
			'patient_age': patient_age,
			'patient_mobile_number': patient_mobile_number,
			'patient_email_id': patient_email_id,
			'patient_schedule_date_and_time': patient_schedule_date_and_time,
			'patient_scheduled_id': patient_scheduled_id,
			'patient_payment_mode': patient_payment_mode,
			'doctor_name': doctor_name,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = BookedAppointmentsTempSerializer(data=data_create)
        serializer_live=BookedAppointmentsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='BookedAppointments'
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

def update_bookedappointments_temp(code,type,admin=None, patient_id=None, first_name=None, middle_name=None, last_name=None, patient_gender=None, patient_appointment_date=None, patient_appointment_id=None, patient_age=None, patient_mobile_number=None, patient_email_id=None, patient_schedule_date_and_time=None, patient_scheduled_id=None, patient_payment_mode=None, doctor_name=None):
    """
    Updates a BookedAppointments instance with the provided data.
    
    Args:
        bookedappointments_id (int): ID of the BookedAppointments to update.
        admin=None, patient_id=None, first_name=None, middle_name=None, last_name=None, patient_gender=None, patient_appointment_date=None, patient_appointment_id=None, patient_age=None, patient_mobile_number=None, patient_email_id=None, patient_schedule_date_and_time=None, patient_scheduled_id=None, patient_payment_mode=None, doctor_name=None: Keyword arguments for BookedAppointments fields to update.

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

        if  is_have_permission(request,APP_NAME, 'BookedAppointments',code):

            existing_instance = BookedAppointmentsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'admin': admin,
			'patient_id': patient_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'patient_gender': patient_gender,
			'patient_appointment_date': patient_appointment_date,
			'patient_appointment_id': patient_appointment_id,
			'patient_age': patient_age,
			'patient_mobile_number': patient_mobile_number,
			'patient_email_id': patient_email_id,
			'patient_schedule_date_and_time': patient_schedule_date_and_time,
			'patient_scheduled_id': patient_scheduled_id,
			'patient_payment_mode': patient_payment_mode,
			'doctor_name': doctor_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BookedAppointmentsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BookedAppointments'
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
                data={'admin': admin,
			'patient_id': patient_id,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'patient_gender': patient_gender,
			'patient_appointment_date': patient_appointment_date,
			'patient_appointment_id': patient_appointment_id,
			'patient_age': patient_age,
			'patient_mobile_number': patient_mobile_number,
			'patient_email_id': patient_email_id,
			'patient_schedule_date_and_time': patient_schedule_date_and_time,
			'patient_scheduled_id': patient_scheduled_id,
			'patient_payment_mode': patient_payment_mode,
			'doctor_name': doctor_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = BookedAppointmentsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='BookedAppointments'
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
     
    except  BookedAppointmentsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_bookedappointments(bookedappointments_id=None):
    """
    Retrieves and serializes a BookedAppointments instance by its ID or all instances if ID is None.
    
    Args:
        BookedAppointments_id (int, optional): ID of the BookedAppointments to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if bookedappointments_id is not None:
            record = BookedAppointmentsTemp.objects.get(pk=bookedappointments_id,branch_id=branch_id)
            serializer = BookedAppointmentsTempSerializer(record).data
        else:
            obj = BookedAppointmentsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='BookedAppointments')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'BookedAppointments').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'BookedAppointments')
            live_data = BookedAppointmentsLiveSerializer(obj, many=True).data
            temp_data = BookedAppointmentsTempSerializer(obj_pa, many=True).data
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


def view_bookedappointments_single(code):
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

        record = BookedAppointmentsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = BookedAppointmentsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_bookedappointments(bookedappointments_id,model_name):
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

        record = BookedAppointmentsTemp.objects.get(pk=bookedappointments_id,branch_id=branch_id)
        serializer = BookedAppointmentsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'bookedappointments':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_bookedappointments(bookedappointments_id,model_name):
    """
    Deletes a BookedAppointments instance with the given ID.
    
    Args:
        bookedappointments_id (int): ID of the BookedAppointments to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'BookedAppointments', bookedappointments_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, bookedappointments_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=bookedappointments_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = BookedAppointmentsLive.objects.get(pk=bookedappointments_id,branch_id=branch_id)
            serializer = BookedAppointmentsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'BookedAppointments', bookedappointments_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'BookedAppointments':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except BookedAppointmentsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_bookedappointments_tempdata(bookedappointments_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BookedAppointmentsTemp.objects.get(code=bookedappointments_id,branch_id=branch_id)
        serializer = BookedAppointmentsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_bookedappointments_live(bookedappointments_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = BookedAppointmentsLive.objects.get(code=bookedappointments_id,branch_id=branch_id)
        serializer = BookedAppointmentsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_BookedAppointments(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BookedAppointmentsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except BookedAppointmentsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_BookedAppointments(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=BookedAppointmentsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except BookedAppointmentsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from appointment.models import *


def create_appointmentprescription(prescrib_id, appoint_id, arrival, examination, completion, condition_arrival, examination_general, examination_systemic, pallor_condition, chief_complaints, drug_allergy, working_diagnosis, treatment_given, treatment_advised):
    """
    Creates a AppointmentPrescription instance with the provided data.
        Args:
        prescrib_id, appoint_id, arrival, examination, completion, condition_arrival, examination_general, examination_systemic, pallor_condition, chief_complaints, drug_allergy, working_diagnosis, treatment_given, treatment_advised: Keyword arguments for AppointmentPrescription fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'prescrib_id': prescrib_id,
			'appoint_id': appoint_id,
			'arrival': arrival,
			'examination': examination,
			'completion': completion,
			'condition_arrival': condition_arrival,
			'examination_general': examination_general,
			'examination_systemic': examination_systemic,
			'pallor_condition': pallor_condition,
			'chief_complaints': chief_complaints,
			'drug_allergy': drug_allergy,
			'working_diagnosis': working_diagnosis,
			'treatment_given': treatment_given,
			'treatment_advised': treatment_advised,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AppointmentPrescriptionTempSerializer(data=data_create)
        serializer_live=AppointmentPrescriptionLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AppointmentPrescription'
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

def update_appointmentprescription_temp(code,type,prescrib_id=None, appoint_id=None, arrival=None, examination=None, completion=None, condition_arrival=None, examination_general=None, examination_systemic=None, pallor_condition=None, chief_complaints=None, drug_allergy=None, working_diagnosis=None, treatment_given=None, treatment_advised=None):
    """
    Updates a AppointmentPrescription instance with the provided data.
    
    Args:
        appointmentprescription_id (int): ID of the AppointmentPrescription to update.
        prescrib_id=None, appoint_id=None, arrival=None, examination=None, completion=None, condition_arrival=None, examination_general=None, examination_systemic=None, pallor_condition=None, chief_complaints=None, drug_allergy=None, working_diagnosis=None, treatment_given=None, treatment_advised=None: Keyword arguments for AppointmentPrescription fields to update.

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

        if  is_have_permission(request,APP_NAME, 'AppointmentPrescription',code):

            existing_instance = AppointmentPrescriptionTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'prescrib_id': prescrib_id,
			'appoint_id': appoint_id,
			'arrival': arrival,
			'examination': examination,
			'completion': completion,
			'condition_arrival': condition_arrival,
			'examination_general': examination_general,
			'examination_systemic': examination_systemic,
			'pallor_condition': pallor_condition,
			'chief_complaints': chief_complaints,
			'drug_allergy': drug_allergy,
			'working_diagnosis': working_diagnosis,
			'treatment_given': treatment_given,
			'treatment_advised': treatment_advised,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AppointmentPrescriptionTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AppointmentPrescription'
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
                data={'prescrib_id': prescrib_id,
			'appoint_id': appoint_id,
			'arrival': arrival,
			'examination': examination,
			'completion': completion,
			'condition_arrival': condition_arrival,
			'examination_general': examination_general,
			'examination_systemic': examination_systemic,
			'pallor_condition': pallor_condition,
			'chief_complaints': chief_complaints,
			'drug_allergy': drug_allergy,
			'working_diagnosis': working_diagnosis,
			'treatment_given': treatment_given,
			'treatment_advised': treatment_advised,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AppointmentPrescriptionTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AppointmentPrescription'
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
     
    except  AppointmentPrescriptionTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_appointmentprescription(appointmentprescription_id=None):
    """
    Retrieves and serializes a AppointmentPrescription instance by its ID or all instances if ID is None.
    
    Args:
        AppointmentPrescription_id (int, optional): ID of the AppointmentPrescription to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if appointmentprescription_id is not None:
            record = AppointmentPrescriptionTemp.objects.get(pk=appointmentprescription_id,branch_id=branch_id)
            serializer = AppointmentPrescriptionTempSerializer(record).data
        else:
            obj = AppointmentPrescriptionLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AppointmentPrescription')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AppointmentPrescription').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AppointmentPrescription')
            live_data = AppointmentPrescriptionLiveSerializer(obj, many=True).data
            temp_data = AppointmentPrescriptionTempSerializer(obj_pa, many=True).data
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


def view_appointmentprescription_single(code):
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

        record = AppointmentPrescriptionLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AppointmentPrescriptionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_appointmentprescription(appointmentprescription_id,model_name):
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

        record = AppointmentPrescriptionTemp.objects.get(pk=appointmentprescription_id,branch_id=branch_id)
        serializer = AppointmentPrescriptionTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'appointmentprescription':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_appointmentprescription(appointmentprescription_id,model_name):
    """
    Deletes a AppointmentPrescription instance with the given ID.
    
    Args:
        appointmentprescription_id (int): ID of the AppointmentPrescription to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AppointmentPrescription', appointmentprescription_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, appointmentprescription_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=appointmentprescription_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AppointmentPrescriptionLive.objects.get(pk=appointmentprescription_id,branch_id=branch_id)
            serializer = AppointmentPrescriptionLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AppointmentPrescription', appointmentprescription_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AppointmentPrescription':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AppointmentPrescriptionLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_appointmentprescription_tempdata(appointmentprescription_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AppointmentPrescriptionTemp.objects.get(code=appointmentprescription_id,branch_id=branch_id)
        serializer = AppointmentPrescriptionTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_appointmentprescription_live(appointmentprescription_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AppointmentPrescriptionLive.objects.get(code=appointmentprescription_id,branch_id=branch_id)
        serializer = AppointmentPrescriptionLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AppointmentPrescription(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AppointmentPrescriptionTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AppointmentPrescriptionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AppointmentPrescription(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AppointmentPrescriptionLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AppointmentPrescriptionTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_filerequestmrd(filerequest_id, admission_id, uhid, patient_name, requester_department, sending_date, received_date, requester_name, doctor_name, request_reason, cancel_reason, file_status):
    """
    Creates a FileRequestMRD instance with the provided data.
        Args:
        filerequest_id, admission_id, uhid, patient_name, requester_department, sending_date, received_date, requester_name, doctor_name, request_reason, cancel_reason, file_status: Keyword arguments for FileRequestMRD fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'filerequest_id': filerequest_id,
			'admission_id': admission_id,
			'uhid': uhid,
			'patient_name': patient_name,
			'requester_department': requester_department,
			'sending_date': sending_date,
			'received_date': received_date,
			'requester_name': requester_name,
			'doctor_name': doctor_name,
			'request_reason': request_reason,
			'cancel_reason': cancel_reason,
			'file_status': file_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = FileRequestMRDTempSerializer(data=data_create)
        serializer_live=FileRequestMRDLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='FileRequestMRD'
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

def update_filerequestmrd_temp(code,type,filerequest_id=None, admission_id=None, uhid=None, patient_name=None, requester_department=None, sending_date=None, received_date=None, requester_name=None, doctor_name=None, request_reason=None, cancel_reason=None, file_status=None):
    """
    Updates a FileRequestMRD instance with the provided data.
    
    Args:
        filerequestmrd_id (int): ID of the FileRequestMRD to update.
        filerequest_id=None, admission_id=None, uhid=None, patient_name=None, requester_department=None, sending_date=None, received_date=None, requester_name=None, doctor_name=None, request_reason=None, cancel_reason=None, file_status=None: Keyword arguments for FileRequestMRD fields to update.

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

        if  is_have_permission(request,APP_NAME, 'FileRequestMRD',code):

            existing_instance = FileRequestMRDTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'filerequest_id': filerequest_id,
			'admission_id': admission_id,
			'uhid': uhid,
			'patient_name': patient_name,
			'requester_department': requester_department,
			'sending_date': sending_date,
			'received_date': received_date,
			'requester_name': requester_name,
			'doctor_name': doctor_name,
			'request_reason': request_reason,
			'cancel_reason': cancel_reason,
			'file_status': file_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileRequestMRDTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileRequestMRD'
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
                data={'filerequest_id': filerequest_id,
			'admission_id': admission_id,
			'uhid': uhid,
			'patient_name': patient_name,
			'requester_department': requester_department,
			'sending_date': sending_date,
			'received_date': received_date,
			'requester_name': requester_name,
			'doctor_name': doctor_name,
			'request_reason': request_reason,
			'cancel_reason': cancel_reason,
			'file_status': file_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = FileRequestMRDTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='FileRequestMRD'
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
     
    except  FileRequestMRDTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_filerequestmrd(filerequestmrd_id=None):
    """
    Retrieves and serializes a FileRequestMRD instance by its ID or all instances if ID is None.
    
    Args:
        FileRequestMRD_id (int, optional): ID of the FileRequestMRD to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if filerequestmrd_id is not None:
            record = FileRequestMRDTemp.objects.get(pk=filerequestmrd_id,branch_id=branch_id)
            serializer = FileRequestMRDTempSerializer(record).data
        else:
            obj = FileRequestMRDLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='FileRequestMRD')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'FileRequestMRD').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'FileRequestMRD')
            live_data = FileRequestMRDLiveSerializer(obj, many=True).data
            temp_data = FileRequestMRDTempSerializer(obj_pa, many=True).data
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


def view_filerequestmrd_single(code):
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

        record = FileRequestMRDLive.objects.get(pk=code,branch_id=branch_id)
        serializer = FileRequestMRDLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_filerequestmrd(filerequestmrd_id,model_name):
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

        record = FileRequestMRDTemp.objects.get(pk=filerequestmrd_id,branch_id=branch_id)
        serializer = FileRequestMRDTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'filerequestmrd':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_filerequestmrd(filerequestmrd_id,model_name):
    """
    Deletes a FileRequestMRD instance with the given ID.
    
    Args:
        filerequestmrd_id (int): ID of the FileRequestMRD to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'FileRequestMRD', filerequestmrd_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, filerequestmrd_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=filerequestmrd_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = FileRequestMRDLive.objects.get(pk=filerequestmrd_id,branch_id=branch_id)
            serializer = FileRequestMRDLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'FileRequestMRD', filerequestmrd_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'FileRequestMRD':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except FileRequestMRDLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_filerequestmrd_tempdata(filerequestmrd_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileRequestMRDTemp.objects.get(code=filerequestmrd_id,branch_id=branch_id)
        serializer = FileRequestMRDTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_filerequestmrd_live(filerequestmrd_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = FileRequestMRDLive.objects.get(code=filerequestmrd_id,branch_id=branch_id)
        serializer = FileRequestMRDLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_FileRequestMRD(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileRequestMRDTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except FileRequestMRDTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_FileRequestMRD(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=FileRequestMRDLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except FileRequestMRDTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





#add foreign key import model.


def create_availabilityintradayschedulemaster(time_slot_id, time_slot_start_time, time_slot_end_time, doctor_id):
    """
    Creates a AvailabilityIntradayScheduleMaster instance with the provided data.
        Args:
        time_slot_id, time_slot_start_time, time_slot_end_time, doctor_id: Keyword arguments for AvailabilityIntradayScheduleMaster fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'time_slot_id': time_slot_id,
			'time_slot_start_time': time_slot_start_time,
			'time_slot_end_time': time_slot_end_time,
			'doctor_id': doctor_id,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = AvailabilityIntradayScheduleMasterTempSerializer(data=data_create)
        serializer_live=AvailabilityIntradayScheduleMasterLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='AvailabilityIntradayScheduleMaster'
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

def update_availabilityintradayschedulemaster_temp(code,type,time_slot_id=None, time_slot_start_time=None, time_slot_end_time=None, doctor_id=None):
    """
    Updates a AvailabilityIntradayScheduleMaster instance with the provided data.
    
    Args:
        availabilityintradayschedulemaster_id (int): ID of the AvailabilityIntradayScheduleMaster to update.
        time_slot_id=None, time_slot_start_time=None, time_slot_end_time=None, doctor_id=None: Keyword arguments for AvailabilityIntradayScheduleMaster fields to update.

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

        if  is_have_permission(request,APP_NAME, 'AvailabilityIntradayScheduleMaster',code):

            existing_instance = AvailabilityIntradayScheduleMasterTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'time_slot_id': time_slot_id,
			'time_slot_start_time': time_slot_start_time,
			'time_slot_end_time': time_slot_end_time,
			'doctor_id': doctor_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AvailabilityIntradayScheduleMasterTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AvailabilityIntradayScheduleMaster'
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
                data={'time_slot_id': time_slot_id,
			'time_slot_start_time': time_slot_start_time,
			'time_slot_end_time': time_slot_end_time,
			'doctor_id': doctor_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = AvailabilityIntradayScheduleMasterTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='AvailabilityIntradayScheduleMaster'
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
     
    except  AvailabilityIntradayScheduleMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_availabilityintradayschedulemaster(availabilityintradayschedulemaster_id=None):
    """
    Retrieves and serializes a AvailabilityIntradayScheduleMaster instance by its ID or all instances if ID is None.
    
    Args:
        AvailabilityIntradayScheduleMaster_id (int, optional): ID of the AvailabilityIntradayScheduleMaster to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if availabilityintradayschedulemaster_id is not None:
            record = AvailabilityIntradayScheduleMasterTemp.objects.get(pk=availabilityintradayschedulemaster_id,branch_id=branch_id)
            serializer = AvailabilityIntradayScheduleMasterTempSerializer(record).data
        else:
            obj = AvailabilityIntradayScheduleMasterLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='AvailabilityIntradayScheduleMaster')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'AvailabilityIntradayScheduleMaster').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'AvailabilityIntradayScheduleMaster')
            live_data = AvailabilityIntradayScheduleMasterLiveSerializer(obj, many=True).data
            temp_data = AvailabilityIntradayScheduleMasterTempSerializer(obj_pa, many=True).data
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


def view_availabilityintradayschedulemaster_single(code):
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

        record = AvailabilityIntradayScheduleMasterLive.objects.get(pk=code,branch_id=branch_id)
        serializer = AvailabilityIntradayScheduleMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_availabilityintradayschedulemaster(availabilityintradayschedulemaster_id,model_name):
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

        record = AvailabilityIntradayScheduleMasterTemp.objects.get(pk=availabilityintradayschedulemaster_id,branch_id=branch_id)
        serializer = AvailabilityIntradayScheduleMasterTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'availabilityintradayschedulemaster':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_availabilityintradayschedulemaster(availabilityintradayschedulemaster_id,model_name):
    """
    Deletes a AvailabilityIntradayScheduleMaster instance with the given ID.
    
    Args:
        availabilityintradayschedulemaster_id (int): ID of the AvailabilityIntradayScheduleMaster to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'AvailabilityIntradayScheduleMaster', availabilityintradayschedulemaster_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, availabilityintradayschedulemaster_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=availabilityintradayschedulemaster_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = AvailabilityIntradayScheduleMasterLive.objects.get(pk=availabilityintradayschedulemaster_id,branch_id=branch_id)
            serializer = AvailabilityIntradayScheduleMasterLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'AvailabilityIntradayScheduleMaster', availabilityintradayschedulemaster_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'AvailabilityIntradayScheduleMaster':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except AvailabilityIntradayScheduleMasterLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_availabilityintradayschedulemaster_tempdata(availabilityintradayschedulemaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AvailabilityIntradayScheduleMasterTemp.objects.get(code=availabilityintradayschedulemaster_id,branch_id=branch_id)
        serializer = AvailabilityIntradayScheduleMasterTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_availabilityintradayschedulemaster_live(availabilityintradayschedulemaster_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = AvailabilityIntradayScheduleMasterLive.objects.get(code=availabilityintradayschedulemaster_id,branch_id=branch_id)
        serializer = AvailabilityIntradayScheduleMasterLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_AvailabilityIntradayScheduleMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AvailabilityIntradayScheduleMasterTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except AvailabilityIntradayScheduleMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_AvailabilityIntradayScheduleMaster(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=AvailabilityIntradayScheduleMasterLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except AvailabilityIntradayScheduleMasterTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




