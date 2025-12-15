from django.core.exceptions import ValidationError
from django.apps import apps
from .models import *
from .serializers import *
from mainapp.middleware import get_current_request
from mainapp.scripts import *
from mainapp.serializers import *
from django.contrib.auth.hashers import make_password
from mainapp.ms_crud import *
from mainapp.id_configure import *
from .registration_scripts import *
from .validations import *
from master.models import *
from mainapp.emails import *
from django.utils.timezone import now
from django.db.models import Sum
from master.validations import validate_services_charge_details,validate_services_test_details,get_service_details
from laboratory.ms_crud import *
from datetime import datetime
# Get current date and time
current_date_time = datetime.now()
APP_NAME = __name__.split('.')[0]

def create_patientsregistrationsallinone(title, first_name, middle_name, last_name, age, dob, gender,patient_phone, patient_profile, blood_group, marital_status, father_or_husband_name, mother_name, address, referred_by, city, state, country, pin_code, aadhar_card, pan_card, next_of_kin, next_of_kin_phone,nationality, staff_member, relationship, allow_photo_at_nursing_station, notable, in_cash, is_senior_citizen, billing_group, nhif_ins_cor_name, nhif_ins_cor_id, card_number, relation, valid_upto, sum_insured_amount, ins_doc_upload, ins_id_upload, is_inactive, email=None, appointment_id=None, update_status=None):
    """
    Creates a PatientsRegistrationsAllInOne instance with the provided data.
        Args:
        uhid, title, first_name, middle_name, last_name, age, dob, gender, patient_profile, blood_group, marital_status, father_or_husband_name, mother_name, address, referred_by, city, state, country, pin_code, aadhar_card, pan_card, next_of_kin, nationality, email, staff_member, relationship, allow_photo_at_nursing_station, notable, in_cash, is_senior_citizen, billing_group, nhif_ins_cor_name, nhif_ins_cor_id, card_number, relation, valid_upto, sum_insured_amount, ins_doc_upload, ins_id_upload, is_inactive, appointment_id, update_status: Keyword arguments for PatientsRegistrationsAllInOne fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        billing_group_data=BillingGroupLive.objects.filter(billing_group=billing_group).last()
        insurance_data=CorporateMasterLive.objects.filter(corporate_name=nhif_ins_cor_name).last()
        branch_id=request.user.branch.id
        otp_verifications_required=request.user.branch.email_otp_verification
        uhid=generate_unique_id('PatientsRegistrationsAllInOne')
        if otp_verifications_required == True:
            otp_code = generate_otp() # This fuction is common for all its in main app 
            list_mail = [email]  # Replace with actual recipient email
            model_names = 'PatientsRegistrationsAllInOne'
            print(send_otp_patient_redg(list_mail,model_names,otp_code)) # this for sending otp to patient email its in registration app
            email_otp_verification_status=False
            otp_created_at=now() # Save current timestamp
        else:
            otp_code =''
            email_otp_verification_status=True
            otp_created_at=now()
        data={'uhid': uhid,
			'title': title,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'age': age,
			'dob': dob,
			'gender': gender,
            'patient_phone':patient_phone,
			'patient_profile': patient_profile,
			'blood_group': blood_group,
			'marital_status': marital_status,
			'father_or_husband_name': father_or_husband_name,
			'mother_name': mother_name,
			'address': address,
			'referred_by': referred_by,
			'city': city,
			'state': state,
			'country': country,
			'pin_code': pin_code,
			'aadhar_card': aadhar_card,
			'pan_card': pan_card,
			'next_of_kin': next_of_kin,
            'next_of_kin_phone':next_of_kin_phone,
			'nationality': nationality,
			'email': email,
			'staff_member': staff_member,
			'relationship': relationship,
			'allow_photo_at_nursing_station': allow_photo_at_nursing_station,
			'notable': notable,
			'in_cash': in_cash,
			'is_senior_citizen': is_senior_citizen,
			'billing_group': billing_group_data.code,
			'nhif_ins_cor_name': insurance_data.code,
			'nhif_ins_cor_id': nhif_ins_cor_id,
			'card_number': card_number,
			'relation': relation,
			'valid_upto': valid_upto,
			'sum_insured_amount': sum_insured_amount,
			'ins_doc_upload': ins_doc_upload,
			'ins_id_upload': ins_id_upload,
			'is_inactive': is_inactive,
			'appointment_id': appointment_id,
            'email_otp_verification_status':email_otp_verification_status,
            'otp_created_at':otp_created_at,
            'email_otp':otp_code,
			'update_status': update_status,}
        
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PatientsRegistrationsAllInOneTempSerializer(data=data_create)
        serializer_live=PatientsRegistrationsAllInOneLiveUpdatedSerializer(data=data)
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PatientsRegistrationsAllInOne'
            record_id=temp_instance.pk
            # Call auditing and authorization functions if needed
            bar_code_generation=generate_patient_barcode(temp_instance)
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {record_id}')
     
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

def update_patientsregistrationsallinone_temp(code,type,uhid=None, title=None, first_name=None, middle_name=None, last_name=None, age=None, dob=None, gender=None, patient_profile=None, blood_group=None, marital_status=None, father_or_husband_name=None, mother_name=None, address=None, referred_by=None, city=None, state=None, country=None, pin_code=None, aadhar_card=None, pan_card=None, next_of_kin=None, nationality=None, email=None, staff_member=None, relationship=None, allow_photo_at_nursing_station=None, notable=None, in_cash=None, is_senior_citizen=None, billing_group=None, nhif_ins_cor_name=None, nhif_ins_cor_id=None, card_number=None, relation=None, valid_upto=None, sum_insured_amount=None, ins_doc_upload=None, ins_id_upload=None, is_inactive=None, appointment_id=None, update_status=None,next_of_kin_phone=None,patient_phone=None):
    """
    Updates a PatientsRegistrationsAllInOne instance with the provided data.
    
    Args:
        patientsregistrationsallinone_id (int): ID of the PatientsRegistrationsAllInOne to update.
        uhid=None, title=None, first_name=None, middle_name=None, last_name=None, age=None, dob=None, gender=None, patient_profile=None, blood_group=None, marital_status=None, father_or_husband_name=None, mother_name=None, address=None, referred_by=None, city=None, state=None, country=None, pin_code=None, aadhar_card=None, pan_card=None, next_of_kin=None, nationality=None, email=None, staff_member=None, relationship=None, allow_photo_at_nursing_station=None, notable=None, in_cash=None, is_senior_citizen=None, billing_group=None, nhif_ins_cor_name=None, nhif_ins_cor_id=None, card_number=None, relation=None, valid_upto=None, sum_insured_amount=None, ins_doc_upload=None, ins_id_upload=None, is_inactive=None, appointment_id=None, update_status=None: Keyword arguments for PatientsRegistrationsAllInOne fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PatientsRegistrationsAllInOne',code):

            existing_instance = PatientsRegistrationsAllInOneTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'title': title,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'age': age,
			'dob': dob,
			'gender': gender,
			'patient_profile': patient_profile,
			'blood_group': blood_group,
			'marital_status': marital_status,
			'father_or_husband_name': father_or_husband_name,
			'mother_name': mother_name,
			'address': address,
			'referred_by': referred_by,
			'city': city,
			'state': state,
			'country': country,
			'pin_code': pin_code,
			'aadhar_card': aadhar_card,
			'pan_card': pan_card,
			'next_of_kin': next_of_kin,
			'nationality': nationality,
			'email': email,
			'staff_member': staff_member,
			'relationship': relationship,
			'allow_photo_at_nursing_station': allow_photo_at_nursing_station,
			'notable': notable,
			'in_cash': in_cash,
			'is_senior_citizen': is_senior_citizen,
			'billing_group': billing_group,
			'nhif_ins_cor_name': nhif_ins_cor_name,
			'nhif_ins_cor_id': nhif_ins_cor_id,
			'card_number': card_number,
			'relation': relation,
			'valid_upto': valid_upto,
			'sum_insured_amount': sum_insured_amount,
			'ins_doc_upload': ins_doc_upload,
			'ins_id_upload': ins_id_upload,
			'is_inactive': is_inactive,
			'appointment_id': appointment_id,
            'patient_phone':patient_phone,
            'next_of_kin_phone':next_of_kin_phone,
			'update_status': update_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientsRegistrationsAllInOneTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientsRegistrationsAllInOne'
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
			'title': title,
			'first_name': first_name,
			'middle_name': middle_name,
			'last_name': last_name,
			'age': age,
			'dob': dob,
			'gender': gender,
			'patient_profile': patient_profile,
			'blood_group': blood_group,
			'marital_status': marital_status,
			'father_or_husband_name': father_or_husband_name,
			'mother_name': mother_name,
			'address': address,
			'referred_by': referred_by,
			'city': city,
			'state': state,
			'country': country,
			'pin_code': pin_code,
			'aadhar_card': aadhar_card,
			'pan_card': pan_card,
			'next_of_kin': next_of_kin,
			'nationality': nationality,
			'email': email,
			'staff_member': staff_member,
			'relationship': relationship,
			'allow_photo_at_nursing_station': allow_photo_at_nursing_station,
			'notable': notable,
			'in_cash': in_cash,
			'is_senior_citizen': is_senior_citizen,
			'billing_group': billing_group,
			'nhif_ins_cor_name': nhif_ins_cor_name,
			'nhif_ins_cor_id': nhif_ins_cor_id,
			'card_number': card_number,
			'relation': relation,
			'valid_upto': valid_upto,
			'sum_insured_amount': sum_insured_amount,
			'ins_doc_upload': ins_doc_upload,
			'ins_id_upload': ins_id_upload,
			'is_inactive': is_inactive,
			'appointment_id': appointment_id,
            'patient_phone':patient_phone,
            'next_of_kin_phone':next_of_kin_phone,
			'update_status': update_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientsRegistrationsAllInOneTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientsRegistrationsAllInOne'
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
     
    except  PatientsRegistrationsAllInOneTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_patientsregistrationsallinone(patientsregistrationsallinone_id=None):
    """
    Retrieves and serializes a PatientsRegistrationsAllInOne instance by its ID or all instances if ID is None.
    
    Args:
        PatientsRegistrationsAllInOne_id (int, optional): ID of the PatientsRegistrationsAllInOne to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if patientsregistrationsallinone_id is not None:
            record = PatientsRegistrationsAllInOneTemp.objects.get(pk=patientsregistrationsallinone_id,branch_id=branch_id,email_otp_verification_status=True)
            serializer = PatientsRegistrationsAllInOneTempSerializer(record).data
        else:
            obj = PatientsRegistrationsAllInOneLive.objects.filter(is_deactivate=False,branch_id=branch_id,email_otp_verification_status=True).order_by('-registration_date_and_time')
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PatientsRegistrationsAllInOne')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PatientsRegistrationsAllInOne').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PatientsRegistrationsAllInOne')
            live_data = PatientsRegistrationsAllInOneLiveUpdatedSerializer(obj, many=True).data
            temp_data = PatientsRegistrationsAllInOneTempSerializer(obj_pa, many=True).data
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


def view_patientsregistrationsallinone_single(code=None,uhid1=None,uhid=None):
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
        if uhid1 == True:
            record = PatientsRegistrationsAllInOneLive.objects.filter(uhid=uhid,branch_id=branch_id).last()
            serializer = PatientsRegistrationsAllInOneLiveUpdatedSerializer(record).data
            return success(serializer)
        else:
            record = PatientsRegistrationsAllInOneLive.objects.get(pk=code,branch_id=branch_id)
            serializer = PatientsRegistrationsAllInOneLiveUpdatedSerializer(record).data
            
            return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_patientsregistrationsallinone(patientsregistrationsallinone_id,model_name):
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

        record = PatientsRegistrationsAllInOneTemp.objects.get(pk=patientsregistrationsallinone_id,branch_id=branch_id)
        serializer = PatientsRegistrationsAllInOneTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'patientsregistrationsallinone':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_patientsregistrationsallinone(patientsregistrationsallinone_id,model_name):
    """
    Deletes a PatientsRegistrationsAllInOne instance with the given ID.
    
    Args:
        patientsregistrationsallinone_id (int): ID of the PatientsRegistrationsAllInOne to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PatientsRegistrationsAllInOne', patientsregistrationsallinone_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, patientsregistrationsallinone_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=patientsregistrationsallinone_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PatientsRegistrationsAllInOneLive.objects.get(pk=patientsregistrationsallinone_id,branch_id=branch_id)
            serializer = PatientsRegistrationsAllInOneLiveUpdatedSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PatientsRegistrationsAllInOne', patientsregistrationsallinone_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PatientsRegistrationsAllInOne':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PatientsRegistrationsAllInOneLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_patientsregistrationsallinone_tempdata(patientsregistrationsallinone_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientsRegistrationsAllInOneTemp.objects.get(code=patientsregistrationsallinone_id,branch_id=branch_id)
        serializer = PatientsRegistrationsAllInOneTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_patientsregistrationsallinone_live(patientsregistrationsallinone_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientsRegistrationsAllInOneLive.objects.get(code=patientsregistrationsallinone_id,branch_id=branch_id)
        serializer = PatientsRegistrationsAllInOneLiveUpdatedSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PatientsRegistrationsAllInOne(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientsRegistrationsAllInOneTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PatientsRegistrationsAllInOneTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PatientsRegistrationsAllInOne(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientsRegistrationsAllInOneLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PatientsRegistrationsAllInOneTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_estimatebillmains(uhid, services, services_rate):
    """
    Creates a EstimateBillMains instance with the provided data.
        Args:
        uhid, services, services_rate: Keyword arguments for EstimateBillMains fields.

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
			'services': services,
			'services_rate': services_rate,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EstimateBillMainsTempSerializer(data=data_create)
        serializer_live=EstimateBillMainsLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EstimateBillMains'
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

def update_estimatebillmains_temp(code,type,uhid=None, services=None, services_rate=None):
    """
    Updates a EstimateBillMains instance with the provided data.
    
    Args:
        estimatebillmains_id (int): ID of the EstimateBillMains to update.
        uhid=None, services=None, services_rate=None: Keyword arguments for EstimateBillMains fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EstimateBillMains',code):

            existing_instance = EstimateBillMainsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'services': services,
			'services_rate': services_rate,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EstimateBillMainsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EstimateBillMains'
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
			'services': services,
			'services_rate': services_rate,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EstimateBillMainsTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EstimateBillMains'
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
     
    except  EstimateBillMainsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_estimatebillmains(estimatebillmains_id=None):
    """
    Retrieves and serializes a EstimateBillMains instance by its ID or all instances if ID is None.
    
    Args:
        EstimateBillMains_id (int, optional): ID of the EstimateBillMains to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if estimatebillmains_id is not None:
            record = EstimateBillMainsTemp.objects.get(pk=estimatebillmains_id,branch_id=branch_id)
            serializer = EstimateBillMainsTempSerializer(record).data
        else:
            obj = EstimateBillMainsLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EstimateBillMains')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EstimateBillMains').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EstimateBillMains')
            live_data = EstimateBillMainsLiveSerializer(obj, many=True).data
            temp_data = EstimateBillMainsTempSerializer(obj_pa, many=True).data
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


def view_estimatebillmains_single(code):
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

        record = EstimateBillMainsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EstimateBillMainsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_estimatebillmains(estimatebillmains_id,model_name):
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

        record = EstimateBillMainsTemp.objects.get(pk=estimatebillmains_id,branch_id=branch_id)
        serializer = EstimateBillMainsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'estimatebillmains':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_estimatebillmains(estimatebillmains_id,model_name):
    """
    Deletes a EstimateBillMains instance with the given ID.
    
    Args:
        estimatebillmains_id (int): ID of the EstimateBillMains to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EstimateBillMains', estimatebillmains_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, estimatebillmains_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=estimatebillmains_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EstimateBillMainsLive.objects.get(pk=estimatebillmains_id,branch_id=branch_id)
            serializer = EstimateBillMainsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EstimateBillMains', estimatebillmains_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EstimateBillMains':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EstimateBillMainsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_estimatebillmains_tempdata(estimatebillmains_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EstimateBillMainsTemp.objects.get(code=estimatebillmains_id,branch_id=branch_id)
        serializer = EstimateBillMainsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_estimatebillmains_live(estimatebillmains_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EstimateBillMainsLive.objects.get(code=estimatebillmains_id,branch_id=branch_id)
        serializer = EstimateBillMainsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EstimateBillMains(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EstimateBillMainsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EstimateBillMainsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EstimateBillMains(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EstimateBillMainsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EstimateBillMainsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_estimatebillsub(uhid, billing_group, services, services_rate):
    """
    Creates a EstimateBillSub instance with the provided data.
        Args:
        uhid, billing_group, services, services_rate: Keyword arguments for EstimateBillSub fields.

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
			'billing_group': billing_group,
			'services': services,
			'services_rate': services_rate,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EstimateBillSubTempSerializer(data=data_create)
        serializer_live=EstimateBillSubLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EstimateBillSub'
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

def update_estimatebillsub_temp(code,type,uhid=None, billing_group=None, services=None, services_rate=None):
    """
    Updates a EstimateBillSub instance with the provided data.
    
    Args:
        estimatebillsub_id (int): ID of the EstimateBillSub to update.
        uhid=None, billing_group=None, services=None, services_rate=None: Keyword arguments for EstimateBillSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EstimateBillSub',code):

            existing_instance = EstimateBillSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'billing_group': billing_group,
			'services': services,
			'services_rate': services_rate,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EstimateBillSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EstimateBillSub'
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
			'billing_group': billing_group,
			'services': services,
			'services_rate': services_rate,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EstimateBillSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EstimateBillSub'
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
     
    except  EstimateBillSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_estimatebillsub(estimatebillsub_id=None):
    """
    Retrieves and serializes a EstimateBillSub instance by its ID or all instances if ID is None.
    
    Args:
        EstimateBillSub_id (int, optional): ID of the EstimateBillSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if estimatebillsub_id is not None:
            record = EstimateBillSubTemp.objects.get(pk=estimatebillsub_id,branch_id=branch_id)
            serializer = EstimateBillSubTempSerializer(record).data
        else:
            obj = EstimateBillSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EstimateBillSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EstimateBillSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EstimateBillSub')
            live_data = EstimateBillSubLiveSerializer(obj, many=True).data
            temp_data = EstimateBillSubTempSerializer(obj_pa, many=True).data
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


def view_estimatebillsub_single(code):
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

        record = EstimateBillSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EstimateBillSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_estimatebillsub(estimatebillsub_id,model_name):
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

        record = EstimateBillSubTemp.objects.get(pk=estimatebillsub_id,branch_id=branch_id)
        serializer = EstimateBillSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'estimatebillsub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_estimatebillsub(estimatebillsub_id,model_name):
    """
    Deletes a EstimateBillSub instance with the given ID.
    
    Args:
        estimatebillsub_id (int): ID of the EstimateBillSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EstimateBillSub', estimatebillsub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, estimatebillsub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=estimatebillsub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EstimateBillSubLive.objects.get(pk=estimatebillsub_id,branch_id=branch_id)
            serializer = EstimateBillSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EstimateBillSub', estimatebillsub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EstimateBillSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EstimateBillSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_estimatebillsub_tempdata(estimatebillsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EstimateBillSubTemp.objects.get(code=estimatebillsub_id,branch_id=branch_id)
        serializer = EstimateBillSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_estimatebillsub_live(estimatebillsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EstimateBillSubLive.objects.get(code=estimatebillsub_id,branch_id=branch_id)
        serializer = EstimateBillSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EstimateBillSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EstimateBillSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EstimateBillSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EstimateBillSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EstimateBillSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EstimateBillSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_estimatebilltemp(uhid, services, services_rate):
    """
    Creates a EstimateBillTemp instance with the provided data.
        Args:
        uhid, services, services_rate: Keyword arguments for EstimateBillTemp fields.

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
			'services': services,
			'services_rate': services_rate,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = EstimateBillTempTempSerializer(data=data_create)
        serializer_live=EstimateBillTempLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='EstimateBillTemp'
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

def update_estimatebilltemp_temp(code,type,uhid=None, services=None, services_rate=None):
    """
    Updates a EstimateBillTemp instance with the provided data.
    
    Args:
        estimatebilltemp_id (int): ID of the EstimateBillTemp to update.
        uhid=None, services=None, services_rate=None: Keyword arguments for EstimateBillTemp fields to update.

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

        if  is_have_permission(request,APP_NAME, 'EstimateBillTemp',code):

            existing_instance = EstimateBillTempTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'services': services,
			'services_rate': services_rate,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EstimateBillTempTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EstimateBillTemp'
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
			'services': services,
			'services_rate': services_rate,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = EstimateBillTempTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='EstimateBillTemp'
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
     
    except  EstimateBillTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_estimatebilltemp(estimatebilltemp_id=None):
    """
    Retrieves and serializes a EstimateBillTemp instance by its ID or all instances if ID is None.
    
    Args:
        EstimateBillTemp_id (int, optional): ID of the EstimateBillTemp to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if estimatebilltemp_id is not None:
            record = EstimateBillTempTemp.objects.get(pk=estimatebilltemp_id,branch_id=branch_id)
            serializer = EstimateBillTempTempSerializer(record).data
        else:
            obj = EstimateBillTempLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='EstimateBillTemp')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'EstimateBillTemp').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'EstimateBillTemp')
            live_data = EstimateBillTempLiveSerializer(obj, many=True).data
            temp_data = EstimateBillTempTempSerializer(obj_pa, many=True).data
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


def view_estimatebilltemp_single(code):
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

        record = EstimateBillTempLive.objects.get(pk=code,branch_id=branch_id)
        serializer = EstimateBillTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_estimatebilltemp(estimatebilltemp_id,model_name):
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

        record = EstimateBillTempTemp.objects.get(pk=estimatebilltemp_id,branch_id=branch_id)
        serializer = EstimateBillTempTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'estimatebilltemp':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_estimatebilltemp(estimatebilltemp_id,model_name):
    """
    Deletes a EstimateBillTemp instance with the given ID.
    
    Args:
        estimatebilltemp_id (int): ID of the EstimateBillTemp to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'EstimateBillTemp', estimatebilltemp_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, estimatebilltemp_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=estimatebilltemp_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = EstimateBillTempLive.objects.get(pk=estimatebilltemp_id,branch_id=branch_id)
            serializer = EstimateBillTempLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'EstimateBillTemp', estimatebilltemp_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'EstimateBillTemp':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except EstimateBillTempLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_estimatebilltemp_tempdata(estimatebilltemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EstimateBillTempTemp.objects.get(code=estimatebilltemp_id,branch_id=branch_id)
        serializer = EstimateBillTempTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_estimatebilltemp_live(estimatebilltemp_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = EstimateBillTempLive.objects.get(code=estimatebilltemp_id,branch_id=branch_id)
        serializer = EstimateBillTempLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_EstimateBillTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EstimateBillTempTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except EstimateBillTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_EstimateBillTemp(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=EstimateBillTempLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except EstimateBillTempTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def create_patientbarcode(uhid, barcode):
    """
    Creates a PatientBarCode instance with the provided data.
        Args:
        uhid, barcode: Keyword arguments for PatientBarCode fields.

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
			'barcode': barcode,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PatientBarCodeTempSerializer(data=data_create)
        serializer_live=PatientBarCodeLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PatientBarCode'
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

def update_patientbarcode_temp(code,type,uhid=None, barcode=None):
    """
    Updates a PatientBarCode instance with the provided data.
    
    Args:
        patientbarcode_id (int): ID of the PatientBarCode to update.
        uhid=None, barcode=None: Keyword arguments for PatientBarCode fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PatientBarCode',code):

            existing_instance = PatientBarCodeTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'barcode': barcode,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientBarCodeTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientBarCode'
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
			'barcode': barcode,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientBarCodeTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientBarCode'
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
     
    except  PatientBarCodeTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_patientbarcode(patientbarcode_id=None):
    """
    Retrieves and serializes a PatientBarCode instance by its ID or all instances if ID is None.
    
    Args:
        PatientBarCode_id (int, optional): ID of the PatientBarCode to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if patientbarcode_id is not None:
            record = PatientBarCodeTemp.objects.get(pk=patientbarcode_id,branch_id=branch_id)
            serializer = PatientBarCodeTempSerializer(record).data
        else:
            obj = PatientBarCodeLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PatientBarCode')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PatientBarCode').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PatientBarCode')
            live_data = PatientBarCodeLiveSerializer(obj, many=True).data
            temp_data = PatientBarCodeTempSerializer(obj_pa, many=True).data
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


def view_patientbarcode_single(code):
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

        record = PatientBarCodeLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PatientBarCodeLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_patientbarcode(patientbarcode_id,model_name):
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

        record = PatientBarCodeTemp.objects.get(pk=patientbarcode_id,branch_id=branch_id)
        serializer = PatientBarCodeTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'patientbarcode':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_patientbarcode(patientbarcode_id,model_name):
    """
    Deletes a PatientBarCode instance with the given ID.
    
    Args:
        patientbarcode_id (int): ID of the PatientBarCode to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PatientBarCode', patientbarcode_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, patientbarcode_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=patientbarcode_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PatientBarCodeLive.objects.get(pk=patientbarcode_id,branch_id=branch_id)
            serializer = PatientBarCodeLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PatientBarCode', patientbarcode_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PatientBarCode':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PatientBarCodeLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_patientbarcode_tempdata(patientbarcode_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientBarCodeTemp.objects.get(code=patientbarcode_id,branch_id=branch_id)
        serializer = PatientBarCodeTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_patientbarcode_live(patientbarcode_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientBarCodeLive.objects.get(code=patientbarcode_id,branch_id=branch_id)
        serializer = PatientBarCodeLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PatientBarCode(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientBarCodeTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PatientBarCodeTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PatientBarCode(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientBarCodeLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PatientBarCodeTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_patientvisitmains(uhid, visit_type, billing_group, insurance_name, doctor, clinical_department, description=None, visit_status=None):
    """
    Creates a PatientVisitMains instance with the provided data.
        Args:
        uhid, visit_id, visit_type, description, billing_group, insurance_name, doctor, clinical_department, visit_status: Keyword arguments for PatientVisitMains fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        allow_multiple_visit=request.user.branch.multiple_visit
        # Get the current date and time
        today_datetime = now()

        # Check if there's already an open visit for this patient in the same branch today
        existing_visit = PatientVisitMainsLive.objects.filter(
            uhid=uhid, visit_status='open', branch=branch_id, visit_date_time__date=today_datetime.date()
        ).first()

        if not allow_multiple_visit and existing_visit:
            return error("This patient already has an open visit. Please close it before creating a new one.")
        visit_id=generate_unique_id('PatientVisitMains')

        data={'uhid': uhid,
			'visit_id': visit_id,
			'visit_type': visit_type,
			'description': description,
			'billing_group': billing_group,
			'insurance_name': insurance_name,
			'doctor': doctor,
			'clinical_department': clinical_department,
			'visit_status': visit_status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PatientVisitMainsTempSerializer(data=data_create)
        serializer_live=PatientVisitMainsLiveSerializer(data=data)
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PatientVisitMains'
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

def update_patientvisitmains_temp(code,type,uhid=None, visit_id=None, visit_type=None, description=None, billing_group=None, insurance_name=None, doctor=None, clinical_department=None, visit_status=None):
    """
    Updates a PatientVisitMains instance with the provided data.
    
    Args:
        patientvisitmains_id (int): ID of the PatientVisitMains to update.
        uhid=None, visit_id=None, visit_type=None, description=None, billing_group=None, insurance_name=None, doctor=None, clinical_department=None, visit_status=None: Keyword arguments for PatientVisitMains fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PatientVisitMains',code):

            existing_instance = PatientVisitMainsTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_id': visit_id if visit_id is not None else '',
			'visit_type': visit_type,
			'description': description,
			'billing_group': billing_group,
			'insurance_name': insurance_name,
			'doctor': doctor,
			'clinical_department': clinical_department,
			'visit_status': visit_status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientVisitMainsTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientVisitMains'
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
			'visit_type': visit_type,
			'description': description,
			'billing_group': billing_group,
			'insurance_name': insurance_name,
			'doctor': doctor,
			'clinical_department': clinical_department,
			'visit_status': visit_status,}
                data['code']=code
                
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientVisitMainsTempSerializer(data=data)
                
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type
                    model_name='PatientVisitMains'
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
     
    except  PatientVisitMainsTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_patientvisitmains(patientvisitmains_id=None,oncology=None):
    """
    Retrieves and serializes a PatientVisitMains instance by its ID or all instances if ID is None.
    
    Args:
        PatientVisitMains_id (int, optional): ID of the PatientVisitMains to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if patientvisitmains_id is not None:
            record = PatientVisitMainsTemp.objects.get(pk=patientvisitmains_id,branch_id=branch_id).order_by("-visit_date_time")
            print('record9',record)
            serializer = PatientVisitMainsTempSerializer(record).data
        elif oncology == True :
            obj = PatientVisitMainsLive.objects.filter(is_deactivate=False,branch_id=branch_id,clinical_department__clinical_department='Oncology').order_by("-visit_date_time")
            print('objpatients99999999999',obj)
            serializer = PatientVisitMainsLiveSerializer(obj, many=True).data
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PatientVisitMains')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PatientVisitMains').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PatientVisitMains')
            live_data = PatientVisitMainsLiveSerializer(obj, many=True).data
            temp_data = PatientVisitMainsTempSerializer(obj_pa, many=True).data
            auth_request=AuthorizeRequestSerializer(obj_wait_auth,many=True).data
            serializer={
                'obj':serializer,
                'obj_pa':temp_data,
                'auth_request':auth_request,
                'work_flow':work_flow
            }
        else:
            obj = PatientVisitMainsLive.objects.filter(is_deactivate=False,branch_id=branch_id).order_by("-visit_date_time")
            print('objpati444444444499',obj)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PatientVisitMains')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PatientVisitMains').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PatientVisitMains')
            live_data = PatientVisitMainsLiveSerializer(obj, many=True).data
            temp_data = PatientVisitMainsTempSerializer(obj_pa, many=True).data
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
    
# This code for getting uhid related all visit id its using in opd billing 
def view_allpatientvisit_relateduhid(uhid=None,visit_status=None):
    """
    Retrieves and serializes a PatientVisitMains instance by its ID or all instances if ID is None.
    
    Args:
        PatientVisitMains_id (int, optional): ID of the PatientVisitMains to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if uhid is not None:
            obj = PatientVisitMainsLive.objects.filter(uhid=uhid,is_deactivate=False,branch_id=branch_id,visit_status=visit_status).order_by("-visit_date_time")
            live_data = PatientVisitMainsLiveSerializer(obj, many=True).data
            serializer={
                'obj':live_data,
            }
        return success(serializer)
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_patientvisitmains_single(code):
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

        record = PatientVisitMainsLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PatientVisitMainsLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_patientvisitmains(patientvisitmains_id,model_name):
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

        record = PatientVisitMainsTemp.objects.get(pk=patientvisitmains_id,branch_id=branch_id)
        serializer = PatientVisitMainsTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'patientvisitmains':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_patientvisitmains(patientvisitmains_id,model_name):
    """
    Deletes a PatientVisitMains instance with the given ID.
    
    Args:
        patientvisitmains_id (int): ID of the PatientVisitMains to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PatientVisitMains', patientvisitmains_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, patientvisitmains_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=patientvisitmains_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PatientVisitMainsLive.objects.get(pk=patientvisitmains_id,branch_id=branch_id)
            serializer = PatientVisitMainsLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PatientVisitMains', patientvisitmains_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PatientVisitMains':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PatientVisitMainsLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_patientvisitmains_tempdata(patientvisitmains_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientVisitMainsTemp.objects.get(code=patientvisitmains_id,branch_id=branch_id)
        serializer = PatientVisitMainsTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_patientvisitmains_live(patientvisitmains_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientVisitMainsLive.objects.get(code=patientvisitmains_id,branch_id=branch_id)
        serializer = PatientVisitMainsExportLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PatientVisitMains(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientVisitMainsTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PatientVisitMainsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PatientVisitMains(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientVisitMainsLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PatientVisitMainsTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_opdbillingmain(uhid, visit_no, temp_bill_no, service_charge, quantity, discount, payable_amount, net_amount, SubData: list):
    """
    Creates a OpdBillingMain instance with the provided data.
        Args:
        uhid, visit_no, bill_no, temp_bill_no, service_charge, quantity, discount, payable_amount, net_amount, paid_amount, outstanding_amount, payment_mode, bill_status, payment_status, checklist_status, claim_status, claim_amt, lou_no, claim_no, batch_no, paid_claim_amt, insurance_amt: Keyword arguments for OpdBillingMain fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        # Print all arguments
        # print("Function Arguments:")
        # print(f"uhid: {uhid}")
        # print(f"visit_no: {visit_no}")
        # print(f"temp_bill_no: {temp_bill_no}")
        # print(f"service_charge: {service_charge}")
        # print(f"quantity: {quantity}")
        # print(f"discount: {discount}")
        # print(f"payable_amount: {payable_amount}")
        # print(f"net_amount: {net_amount}")
        # print(f"SubData: {SubData}")
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        bill_no=generate_unique_id('OpdBillingMain')
        from datetime import datetime

        # Get current date and time
        bill_date_time = datetime.now()
        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'visit_no': visit_no,
			'bill_no': bill_no,
            'bill_date_time':bill_date_time,
			'temp_bill_no': temp_bill_no,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'payable_amount': payable_amount,
			'net_amount': net_amount,
			'paid_amount': 0,
			'outstanding_amount': net_amount,
			# 'payment_mode': payment_mode,
			'bill_status': 'pending',
			'payment_status': 'pending',
			# 'checklist_status': checklist_status,
			# 'claim_status': claim_status,
			# 'claim_amt': claim_amt,
			# 'lou_no': lou_no,
			# 'claim_no': claim_no,
			# 'batch_no': batch_no,
			# 'paid_claim_amt': paid_claim_amt,
			# 'insurance_amt': insurance_amt,
            }
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = OpdBillingMainTempSerializer(data=data_create)
        serializer_live=OpdBillingMainLiveSerializer(data=data)
        print('==========================================>,',serializer_live.is_valid(),serializer_temp.is_valid())
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='OpdBillingMain'
            record_id=temp_instance.pk
            try:
                for i in SubData:
                    # create_subevent(temp_instance, **i)
                    sub_records=create_opdbillingsub(record_id,temp_instance, **i)
                    print('sub_records================================>,',sub_records)
            except Exception as e:
                print(f"An error occurred opd billing sub =================>,: {e}")
            # Call auditing and authorization functions if needed
            is_audit = model_audit(request,APP_NAME,model_name,record_id)
            is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
            
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
            if user_ids_resp is None:
                return success(f'Successfully created {record_id} Temp ')
     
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

def update_opdbillingmain_temp(code,type,uhid=None, visit_no=None, bill_no=None, temp_bill_no=None, service_charge=None, quantity=None, discount=None, payable_amount=None, net_amount=None, paid_amount=None, outstanding_amount=None, payment_mode=None, bill_status=None, payment_status=None, checklist_status=None, claim_status=None, claim_amt=None, lou_no=None, claim_no=None, batch_no=None, paid_claim_amt=None, insurance_amt=None):
    """
    Updates a OpdBillingMain instance with the provided data.
    
    Args:
        opdbillingmain_id (int): ID of the OpdBillingMain to update.
        uhid=None, visit_no=None, bill_no=None, temp_bill_no=None, service_charge=None, quantity=None, discount=None, payable_amount=None, net_amount=None, paid_amount=None, outstanding_amount=None, payment_mode=None, bill_status=None, payment_status=None, checklist_status=None, claim_status=None, claim_amt=None, lou_no=None, claim_no=None, batch_no=None, paid_claim_amt=None, insurance_amt=None: Keyword arguments for OpdBillingMain fields to update.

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

        if  is_have_permission(request,APP_NAME, 'OpdBillingMain',code):

            existing_instance = OpdBillingMainTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_no': visit_no,
			'bill_no': bill_no,
			'temp_bill_no': temp_bill_no,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'payable_amount': payable_amount,
			'net_amount': net_amount,
			'paid_amount': paid_amount,
			'outstanding_amount': outstanding_amount,
			'payment_mode': payment_mode,
			'bill_status': bill_status,
			'payment_status': payment_status,
			'checklist_status': checklist_status,
			'claim_status': claim_status,
			'claim_amt': claim_amt,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'paid_claim_amt': paid_claim_amt,
			'insurance_amt': insurance_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdBillingMainTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OpdBillingMain'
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
			'visit_no': visit_no,
			'bill_no': bill_no,
			'temp_bill_no': temp_bill_no,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'payable_amount': payable_amount,
			'net_amount': net_amount,
			'paid_amount': paid_amount,
			'outstanding_amount': outstanding_amount,
			'payment_mode': payment_mode,
			'bill_status': bill_status,
			'payment_status': payment_status,
			'checklist_status': checklist_status,
			'claim_status': claim_status,
			'claim_amt': claim_amt,
			'lou_no': lou_no,
			'claim_no': claim_no,
			'batch_no': batch_no,
			'paid_claim_amt': paid_claim_amt,
			'insurance_amt': insurance_amt,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdBillingMainTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OpdBillingMain'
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
     
    except  OpdBillingMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_opdbillingmain(opdbillingmain_id=None):
    """
    Retrieves and serializes a OpdBillingMain instance by its ID or all instances if ID is None.
    
    Args:
        OpdBillingMain_id (int, optional): ID of the OpdBillingMain to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if opdbillingmain_id is not None:
            record = OpdBillingMainTemp.objects.get(pk=opdbillingmain_id,branch_id=branch_id)
            serializer = OpdBillingMainTempSerializer(record).data
        else:
            obj = OpdBillingMainLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='OpdBillingMain')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'OpdBillingMain').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'OpdBillingMain')
            live_data = OpdBillingMainLiveSerializer(obj, many=True).data
            temp_data = OpdBillingMainTempSerializer(obj_pa, many=True).data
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


def view_opdbillingmain_single(code):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its ID or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        print('view opdbillingmain single====================================>,',code)
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdBillingMainLive.objects.get(pk=code,branch_id=branch_id)
        serializer = OpdBillingMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_opdbillingmain(opdbillingmain_id,model_name):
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

        record = OpdBillingMainTemp.objects.get(pk=opdbillingmain_id,branch_id=branch_id)
        serializer = OpdBillingMainTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'opdbillingmain':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_opdbillingmain(opdbillingmain_id,model_name):
    """
    Deletes a OpdBillingMain instance with the given ID.
    
    Args:
        opdbillingmain_id (int): ID of the OpdBillingMain to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OpdBillingMain', opdbillingmain_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, opdbillingmain_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=opdbillingmain_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = OpdBillingMainLive.objects.get(pk=opdbillingmain_id,branch_id=branch_id)
            serializer = OpdBillingMainLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'OpdBillingMain', opdbillingmain_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'OpdBillingMain':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except OpdBillingMainLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opdbillingmain_tempdata(opdbillingmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdBillingMainTemp.objects.get(code=opdbillingmain_id,branch_id=branch_id)
        serializer = OpdBillingMainTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_opdbillingmain_live(opdbillingmain_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdBillingMainLive.objects.get(code=opdbillingmain_id,branch_id=branch_id)
        serializer = OpdBillingMainLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_OpdBillingMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdBillingMainTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except OpdBillingMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_OpdBillingMain(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdBillingMainLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except OpdBillingMainTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
def to_check_duplicate_opdbillingtemper_record(uhid_code=None, visit_id_code=None, service_name=None):
    """
    Checks if an OpdBillingTemperLive record exists based on uhid_code, visit_id_code, and service_name.

    Args:
        uhid_code (str, optional): Unique health identification code.
        visit_id_code (str, optional): Visit ID associated with the patient.
        service_name (str, optional): Service name to check for duplication.

    Returns:
        bool: True if a record exists, False otherwise.
    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return False  # Return False if the user is not authenticated

        branch_id = request.user.branch.id

        if uhid_code and visit_id_code and service_name:
            return OpdBillingTemperLive.objects.filter(
                uhid=uhid_code, 
                visit_no=visit_id_code, 
                service_name=service_name, 
                is_deactivate=False, 
                branch_id=branch_id
            ).exists()

        return False  # Return False if required parameters are missing
        
    except Exception as e:
        return False  # Return False in case of an error

def create_opdbillingtemper(uhid, visit_no, service_name, service_charge, quantity, discount, net_ammount, total_amount):
    """
    Creates a OpdBillingTemper instance with the provided data.
        Args:
        uhid, visit_no, service_name, service_charge, quantity, discount, net_ammount, total_amount, receive_amount, bill_status, order_id, requisition_id: Keyword arguments for OpdBillingTemper fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id
        service_charge_validation=validate_services_charge_details(service_code=service_name, rate=service_charge, qty=quantity, total_amount=total_amount, discount=discount, net_amount=net_ammount) # This is for getting front end data and comparing in our table data are correct or not.
        # Check if validation failed
        if service_charge_validation.get('status_code') == 1:  # Explicitly check for failure
            return error(service_charge_validation.get('data'))
        # Retrieve patient visit details
        patient_visit_response = patients_visit_details(uhid, visit_no) #This code is used for retrieving patient visit billing details, whether it's cash or insurance, base on this i am sending lab services to lab module.

        # Default value for lab validation to avoid UnboundLocalError
        lab_validation = {"status_code": 0, "data": None, "service_details": None}

        # Check if the response is successful and extract data
        if patient_visit_response.get("status_code") == 0:
            patient_visit_details = patient_visit_response.get("data")
            billing_group = patient_visit_details.billing_group.billing_group.upper()
            
            print("Billing Group:", billing_group)

            # Perform lab validation **only if billing group is NOT "CASH"**
            if billing_group != "CASH":
                lab_validation = validate_services_test_details(service_name) # Here checking if provided services belongs lab or not.
                print('lab_validation amntu mantu mantu ==========================>,',lab_validation["data"])
                if lab_validation.get("status_code") == 1:
                    return error(lab_validation.get("data"))  # Stop if lab validation fails

        # Check if duplicate failed
        if to_check_duplicate_opdbillingtemper_record(uhid_code=uhid, visit_id_code=visit_no,service_name=service_name):
            return error('Duplicate record exists!')
        temp_bill_no=opd_temp_bill_details(uhid, visit_no)
        if not temp_bill_no:
            temp_bill_no=generate_random_id('TEMP')
        requisition_id = generate_random_id('REQ')
        data={'uhid': uhid,
			'visit_no': visit_no,
            'temp_bill_no':temp_bill_no,
			'service_name': service_name,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'net_ammount': net_ammount,
			'total_amount': total_amount,
			'receive_amount': net_ammount,
			'bill_status': 'Open',
			'order_id': requisition_id,
			'requisition_id': requisition_id,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = OpdBillingTemperTempSerializer(data=data_create)
        serializer_live=OpdBillingTemperLiveSerializer(data=data)
        print(serializer_live.is_valid(),serializer_temp.is_valid())
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='OpdBillingTemper'
            record_id=temp_instance.pk
                        
            # **Save Lab Data Only If Billing Group is NOT "CASH"**
            if billing_group != "CASH":
                # Filter only services with "Service is valid for LabPending"
                valid_lab_services = [
                    service for service in lab_validation["data"]
                    if service.get("message") == "Service is valid for LabPending"
                ]

                if valid_lab_services:
                    for service in valid_lab_services:  # Loop through valid services
                        service_code_id = service.get("service_code")  # Extract service_code
                        # initial_service_details = get_service_details(service_code)  
                        print('service_code_id==================>', service_code_id)
                        
                        # if initial_service_details["status_code"] == 1:
                        #     return error(initial_service_details.get("data"))  # Return error if service details are invalid

                        # service_details = initial_service_details["data"]  
                        # service_code_id = service_details.get("service_service", {}).get("code")  # Extract service code safely
                        
                        # if not service_code_id:
                        #     return error(f"Service code ID not found for {service_code}")

                        # Save each service in the pending investigation table
                        labolatory_data = create_labpendinginvestigation(uhid, visit_no, service_code_id, outsource=False)
                        print("Lab Data Created:", labolatory_data)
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

def update_opdbillingtemper_temp(code,type,uhid=None, visit_no=None, service_name=None, service_charge=None, quantity=None, discount=None, net_ammount=None, total_amount=None, receive_amount=None, bill_status=None, order_id=None, requisition_id=None):
    """
    Updates a OpdBillingTemper instance with the provided data.
    
    Args:
        opdbillingtemper_id (int): ID of the OpdBillingTemper to update.
        uhid=None, visit_no=None, service_name=None, service_charge=None, quantity=None, discount=None, net_ammount=None, total_amount=None, receive_amount=None, bill_status=None, order_id=None, requisition_id=None: Keyword arguments for OpdBillingTemper fields to update.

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

        if  is_have_permission(request,APP_NAME, 'OpdBillingTemper',code):

            existing_instance = OpdBillingTemperTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_no': visit_no,
			'service_name': service_name,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'net_ammount': net_ammount,
			'total_amount': total_amount,
			'receive_amount': receive_amount,
			'bill_status': bill_status,
			'order_id': order_id,
			'requisition_id': requisition_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdBillingTemperTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OpdBillingTemper'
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
			'visit_no': visit_no,
			'service_name': service_name,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'net_ammount': net_ammount,
			'total_amount': total_amount,
			'receive_amount': receive_amount,
			'bill_status': bill_status,
			'order_id': order_id,
			'requisition_id': requisition_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdBillingTemperTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OpdBillingTemper'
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
     
    except  OpdBillingTemperTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_opdbillingtemper(opdbillingtemper_id=None):
    """
    Retrieves and serializes a OpdBillingTemper instance by its ID or all instances if ID is None.
    
    Args:
        OpdBillingTemper_id (int, optional): ID of the OpdBillingTemper to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if opdbillingtemper_id is not None:
            record = OpdBillingTemperTemp.objects.get(pk=opdbillingtemper_id,branch_id=branch_id)
            serializer = OpdBillingTemperTempSerializer(record).data
        else:
            obj = OpdBillingTemperLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='OpdBillingTemper')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'OpdBillingTemper').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'OpdBillingTemper')
            live_data = OpdBillingTemperLiveSerializer(obj, many=True).data
            temp_data = OpdBillingTemperTempSerializer(obj_pa, many=True).data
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


def view_opdbillingtemper_single(code=None, uhid_code=None, visit_id_code=None):
    """
    Retrieves and serializes an OpdBillingTemperLive instance by its code or 
    retrieves all records based on uhid_code and visit_id_code.

    Args:
        code (int, optional): Primary key of the OpdBillingTemperLive record.
        uhid_code (str, optional): Unique health identification code.
        visit_id_code (str, optional): Visit ID associated with the patient.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch_id = request.user.branch.id

        if uhid_code and visit_id_code:
            records = OpdBillingTemperLive.objects.filter(
                uhid=uhid_code, visit_no=visit_id_code, 
                is_deactivate=False, branch_id=branch_id
            )

            if not records.exists():
                return error("Record not found related to UHID and Visit ID")

            # Calculate total values using Django's aggregation (more efficient)
            total_data = records.aggregate(
                total_service_charge=Sum('service_charge', default=0),
                total_quantity=Sum('quantity', default=0),
                total_discount=Sum('discount', default=0),
                total_net_amount=Sum('net_ammount', default=0),
                total_amount=Sum('total_amount', default=0),
            )

            serialized_records = OpdBillingTemperLiveSerializer(records, many=True).data
            return success({"records": serialized_records, "totals": total_data})

        else:
            record = OpdBillingTemperLive.objects.filter(pk=code, branch_id=branch_id).first()
            if not record:
                return error("Record not found")

            serialized_record = OpdBillingTemperLiveSerializer(record).data
            return success({"record": serialized_record})

    except Exception as e:
        return error(f"An error occurred: {str(e)}")



def pa_opdbillingtemper(opdbillingtemper_id,model_name):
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

        record = OpdBillingTemperTemp.objects.get(pk=opdbillingtemper_id,branch_id=branch_id)
        serializer = OpdBillingTemperTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'opdbillingtemper':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_opdbillingtemper(opdbillingtemper_id,model_name):
    """
    Deletes a OpdBillingTemper instance with the given ID.
    
    Args:
        opdbillingtemper_id (int): ID of the OpdBillingTemper to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OpdBillingTemper', opdbillingtemper_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, opdbillingtemper_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=opdbillingtemper_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = OpdBillingTemperLive.objects.get(pk=opdbillingtemper_id,branch_id=branch_id)
            serializer = OpdBillingTemperLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'OpdBillingTemper', opdbillingtemper_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'OpdBillingTemper':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except OpdBillingTemperLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opdbillingtemper_tempdata(opdbillingtemper_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdBillingTemperTemp.objects.get(code=opdbillingtemper_id,branch_id=branch_id)
        serializer = OpdBillingTemperTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_opdbillingtemper_live(opdbillingtemper_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdBillingTemperLive.objects.get(code=opdbillingtemper_id,branch_id=branch_id)
        serializer = OpdBillingTemperLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_OpdBillingTemper(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdBillingTemperTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except OpdBillingTemperTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_OpdBillingTemper(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdBillingTemperLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except OpdBillingTemperTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_patientfeedback(feedback_id, uhid, visit_id, facility, state_on_condition, doctor_knowledge, doctor_kindness, nurse_patience, nurse_knowledge, waiting_time, hygiene, improve_service):
    """
    Creates a PatientFeedback instance with the provided data.
        Args:
        feedback_id, uhid, visit_id, facility, state_on_condition, doctor_knowledge, doctor_kindness, nurse_patience, nurse_knowledge, waiting_time, hygiene, improve_service: Keyword arguments for PatientFeedback fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        data={'feedback_id': feedback_id,
			'uhid': uhid,
			'visit_id': visit_id,
			'facility': facility,
			'state_on_condition': state_on_condition,
			'doctor_knowledge': doctor_knowledge,
			'doctor_kindness': doctor_kindness,
			'nurse_patience': nurse_patience,
			'nurse_knowledge': nurse_knowledge,
			'waiting_time': waiting_time,
			'hygiene': hygiene,
			'improve_service': improve_service,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = PatientFeedbackTempSerializer(data=data_create)
        serializer_live=PatientFeedbackLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='PatientFeedback'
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

def update_patientfeedback_temp(code,type,feedback_id=None, uhid=None, visit_id=None, facility=None, state_on_condition=None, doctor_knowledge=None, doctor_kindness=None, nurse_patience=None, nurse_knowledge=None, waiting_time=None, hygiene=None, improve_service=None):
    """
    Updates a PatientFeedback instance with the provided data.
    
    Args:
        patientfeedback_id (int): ID of the PatientFeedback to update.
        feedback_id=None, uhid=None, visit_id=None, facility=None, state_on_condition=None, doctor_knowledge=None, doctor_kindness=None, nurse_patience=None, nurse_knowledge=None, waiting_time=None, hygiene=None, improve_service=None: Keyword arguments for PatientFeedback fields to update.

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

        if  is_have_permission(request,APP_NAME, 'PatientFeedback',code):

            existing_instance = PatientFeedbackTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'feedback_id': feedback_id,
			'uhid': uhid,
			'visit_id': visit_id,
			'facility': facility,
			'state_on_condition': state_on_condition,
			'doctor_knowledge': doctor_knowledge,
			'doctor_kindness': doctor_kindness,
			'nurse_patience': nurse_patience,
			'nurse_knowledge': nurse_knowledge,
			'waiting_time': waiting_time,
			'hygiene': hygiene,
			'improve_service': improve_service,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientFeedbackTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientFeedback'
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
                data={'feedback_id': feedback_id,
			'uhid': uhid,
			'visit_id': visit_id,
			'facility': facility,
			'state_on_condition': state_on_condition,
			'doctor_knowledge': doctor_knowledge,
			'doctor_kindness': doctor_kindness,
			'nurse_patience': nurse_patience,
			'nurse_knowledge': nurse_knowledge,
			'waiting_time': waiting_time,
			'hygiene': hygiene,
			'improve_service': improve_service,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = PatientFeedbackTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='PatientFeedback'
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
     
    except  PatientFeedbackTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_patientfeedback(patientfeedback_id=None):
    """
    Retrieves and serializes a PatientFeedback instance by its ID or all instances if ID is None.
    
    Args:
        PatientFeedback_id (int, optional): ID of the PatientFeedback to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if patientfeedback_id is not None:
            record = PatientFeedbackTemp.objects.get(pk=patientfeedback_id,branch_id=branch_id)
            serializer = PatientFeedbackTempSerializer(record).data
        else:
            obj = PatientFeedbackLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='PatientFeedback')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'PatientFeedback').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'PatientFeedback')
            live_data = PatientFeedbackLiveSerializer(obj, many=True).data
            temp_data = PatientFeedbackTempSerializer(obj_pa, many=True).data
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


def view_patientfeedback_single(code):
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

        record = PatientFeedbackLive.objects.get(pk=code,branch_id=branch_id)
        serializer = PatientFeedbackLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_patientfeedback(patientfeedback_id,model_name):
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

        record = PatientFeedbackTemp.objects.get(pk=patientfeedback_id,branch_id=branch_id)
        serializer = PatientFeedbackTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'patientfeedback':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_patientfeedback(patientfeedback_id,model_name):
    """
    Deletes a PatientFeedback instance with the given ID.
    
    Args:
        patientfeedback_id (int): ID of the PatientFeedback to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'PatientFeedback', patientfeedback_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, patientfeedback_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=patientfeedback_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = PatientFeedbackLive.objects.get(pk=patientfeedback_id,branch_id=branch_id)
            serializer = PatientFeedbackLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'PatientFeedback', patientfeedback_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'PatientFeedback':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except PatientFeedbackLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_patientfeedback_tempdata(patientfeedback_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientFeedbackTemp.objects.get(code=patientfeedback_id,branch_id=branch_id)
        serializer = PatientFeedbackTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_patientfeedback_live(patientfeedback_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = PatientFeedbackLive.objects.get(code=patientfeedback_id,branch_id=branch_id)
        serializer = PatientFeedbackLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_PatientFeedback(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientFeedbackTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except PatientFeedbackTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_PatientFeedback(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=PatientFeedbackLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except PatientFeedbackTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_cancelbillremark(bill_no, reason, comment, status):
    """
    Creates a CancelBillRemark instance with the provided data.
        Args:
        bill_no, reason, comment, status: Keyword arguments for CancelBillRemark fields.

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
			'reason': reason,
			'comment': comment,
			'status': status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = CancelBillRemarkTempSerializer(data=data_create)
        serializer_live=CancelBillRemarkLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='CancelBillRemark'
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

def update_cancelbillremark_temp(code,type,bill_no=None, reason=None, comment=None, status=None):
    """
    Updates a CancelBillRemark instance with the provided data.
    
    Args:
        cancelbillremark_id (int): ID of the CancelBillRemark to update.
        bill_no=None, reason=None, comment=None, status=None: Keyword arguments for CancelBillRemark fields to update.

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

        if  is_have_permission(request,APP_NAME, 'CancelBillRemark',code):

            existing_instance = CancelBillRemarkTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'bill_no': bill_no,
			'reason': reason,
			'comment': comment,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = CancelBillRemarkTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='CancelBillRemark'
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
			'reason': reason,
			'comment': comment,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = CancelBillRemarkTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='CancelBillRemark'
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
     
    except  CancelBillRemarkTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_cancelbillremark(cancelbillremark_id=None):
    """
    Retrieves and serializes a CancelBillRemark instance by its ID or all instances if ID is None.
    
    Args:
        CancelBillRemark_id (int, optional): ID of the CancelBillRemark to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if cancelbillremark_id is not None:
            record = CancelBillRemarkTemp.objects.get(pk=cancelbillremark_id,branch_id=branch_id)
            serializer = CancelBillRemarkTempSerializer(record).data
        else:
            obj = CancelBillRemarkLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='CancelBillRemark')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'CancelBillRemark').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'CancelBillRemark')
            live_data = CancelBillRemarkLiveSerializer(obj, many=True).data
            temp_data = CancelBillRemarkTempSerializer(obj_pa, many=True).data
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


def view_cancelbillremark_single(code):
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

        record = CancelBillRemarkLive.objects.get(pk=code,branch_id=branch_id)
        serializer = CancelBillRemarkLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_cancelbillremark(cancelbillremark_id,model_name):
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

        record = CancelBillRemarkTemp.objects.get(pk=cancelbillremark_id,branch_id=branch_id)
        serializer = CancelBillRemarkTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'cancelbillremark':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_cancelbillremark(cancelbillremark_id,model_name):
    """
    Deletes a CancelBillRemark instance with the given ID.
    
    Args:
        cancelbillremark_id (int): ID of the CancelBillRemark to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'CancelBillRemark', cancelbillremark_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, cancelbillremark_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=cancelbillremark_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = CancelBillRemarkLive.objects.get(pk=cancelbillremark_id,branch_id=branch_id)
            serializer = CancelBillRemarkLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'CancelBillRemark', cancelbillremark_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'CancelBillRemark':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except CancelBillRemarkLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_cancelbillremark_tempdata(cancelbillremark_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = CancelBillRemarkTemp.objects.get(code=cancelbillremark_id,branch_id=branch_id)
        serializer = CancelBillRemarkTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_cancelbillremark_live(cancelbillremark_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = CancelBillRemarkLive.objects.get(code=cancelbillremark_id,branch_id=branch_id)
        serializer = CancelBillRemarkLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_CancelBillRemark(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=CancelBillRemarkTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except CancelBillRemarkTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_CancelBillRemark(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=CancelBillRemarkLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except CancelBillRemarkTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *


def create_opdbilldiscountremark(bill_no, reason, comment, status):
    """
    Creates a OPDBillDiscountRemark instance with the provided data.
        Args:
        bill_no, reason, comment, status: Keyword arguments for OPDBillDiscountRemark fields.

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
			'reason': reason,
			'comment': comment,
			'status': status,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        # Initialize the serializer with the data
        serializer_temp = OPDBillDiscountRemarkTempSerializer(data=data_create)
        serializer_live=OPDBillDiscountRemarkLiveSerializer(data=data)
        
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type

            model_name='OPDBillDiscountRemark'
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

def update_opdbilldiscountremark_temp(code,type,bill_no=None, reason=None, comment=None, status=None):
    """
    Updates a OPDBillDiscountRemark instance with the provided data.
    
    Args:
        opdbilldiscountremark_id (int): ID of the OPDBillDiscountRemark to update.
        bill_no=None, reason=None, comment=None, status=None: Keyword arguments for OPDBillDiscountRemark fields to update.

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

        if  is_have_permission(request,APP_NAME, 'OPDBillDiscountRemark',code):

            existing_instance = OPDBillDiscountRemarkTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'bill_no': bill_no,
			'reason': reason,
			'comment': comment,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OPDBillDiscountRemarkTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OPDBillDiscountRemark'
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
			'reason': reason,
			'comment': comment,
			'status': status,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OPDBillDiscountRemarkTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OPDBillDiscountRemark'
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
     
    except  OPDBillDiscountRemarkTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_opdbilldiscountremark(opdbilldiscountremark_id=None):
    """
    Retrieves and serializes a OPDBillDiscountRemark instance by its ID or all instances if ID is None.
    
    Args:
        OPDBillDiscountRemark_id (int, optional): ID of the OPDBillDiscountRemark to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if opdbilldiscountremark_id is not None:
            record = OPDBillDiscountRemarkTemp.objects.get(pk=opdbilldiscountremark_id,branch_id=branch_id)
            serializer = OPDBillDiscountRemarkTempSerializer(record).data
        else:
            obj = OPDBillDiscountRemarkLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='OPDBillDiscountRemark')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'OPDBillDiscountRemark').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'OPDBillDiscountRemark')
            live_data = OPDBillDiscountRemarkLiveSerializer(obj, many=True).data
            temp_data = OPDBillDiscountRemarkTempSerializer(obj_pa, many=True).data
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


def view_opdbilldiscountremark_single(code):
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

        record = OPDBillDiscountRemarkLive.objects.get(pk=code,branch_id=branch_id)
        serializer = OPDBillDiscountRemarkLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_opdbilldiscountremark(opdbilldiscountremark_id,model_name):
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

        record = OPDBillDiscountRemarkTemp.objects.get(pk=opdbilldiscountremark_id,branch_id=branch_id)
        serializer = OPDBillDiscountRemarkTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'opdbilldiscountremark':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_opdbilldiscountremark(opdbilldiscountremark_id,model_name):
    """
    Deletes a OPDBillDiscountRemark instance with the given ID.
    
    Args:
        opdbilldiscountremark_id (int): ID of the OPDBillDiscountRemark to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OPDBillDiscountRemark', opdbilldiscountremark_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, opdbilldiscountremark_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=opdbilldiscountremark_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = OPDBillDiscountRemarkLive.objects.get(pk=opdbilldiscountremark_id,branch_id=branch_id)
            serializer = OPDBillDiscountRemarkLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'OPDBillDiscountRemark', opdbilldiscountremark_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'OPDBillDiscountRemark':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except OPDBillDiscountRemarkLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opdbilldiscountremark_tempdata(opdbilldiscountremark_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPDBillDiscountRemarkTemp.objects.get(code=opdbilldiscountremark_id,branch_id=branch_id)
        serializer = OPDBillDiscountRemarkTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_opdbilldiscountremark_live(opdbilldiscountremark_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OPDBillDiscountRemarkLive.objects.get(code=opdbilldiscountremark_id,branch_id=branch_id)
        serializer = OPDBillDiscountRemarkLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_OPDBillDiscountRemark(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OPDBillDiscountRemarkTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except OPDBillDiscountRemarkTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_OPDBillDiscountRemark(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OPDBillDiscountRemarkLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except OPDBillDiscountRemarkTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_opdbillingsub(record_id, main_bill_instance, service_name, service_charge, quantity, discount, total_amount, net_ammount, paid_amount, order_id=None, bill_status=None, requisition_id=None,outstanding_amount=None,service_names=None, DELETE=None):
    """
    Creates a OpdBillingSub instance with the provided data.
        Args:
        bill_no, service_name, service_charge, quantity, discount, payable_amount, net_amount, paid_amount, outstanding_amount, order_id, requisition_id: Keyword arguments for OpdBillingSub fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    # try:
    request = get_current_request()
    if not request.user.is_authenticated:
        return error('Login required')
    from datetime import datetime

    # Get current date and time
    bill_date_time = datetime.now()
    branch_id=request.user.branch.id
    service_charge_validation=validate_services_charge_details(service_code=service_name, rate=service_charge, qty=quantity, total_amount=total_amount, discount=discount, net_amount=net_ammount) # This is for getting front end data and comparing in our table data are correct or not.
    # print('service_charge_validation====================>,',service_charge_validation)
    # Check if validation failed
    if service_charge_validation.get('status_code') == 1:  # Explicitly check for failure
        return error(service_charge_validation.get('data'))
    # Retrieve patient visit details
    patient_visit_response = patients_visit_details(main_bill_instance.uhid.code, main_bill_instance.visit_no.code) #This code is used for retrieving patient visit billing details, whether it's cash or insurance, base on this i am sending lab services to lab module.
    # print('patient_visit_response================================>,',patient_visit_response)

    # Default value for lab validation to avoid UnboundLocalError
    lab_validation = {"status_code": 0, "data": None, "service_details": None}

    # Check if the response is successful and extract data
    if patient_visit_response.get("status_code") == 0:
        patient_visit_details = patient_visit_response.get("data")
        billing_group = patient_visit_details.billing_group.billing_group.upper()
        
        print("Billing Group:", billing_group)

        # Perform lab validation **only if billing group is NOT "CASH"**
        if billing_group == "CASH":
            lab_validation = validate_services_test_details(service_name) # Here checking if provided services belongs lab or not.
            # print('lab_validation amntu mantu mantu ==========================>,',lab_validation["data"])
            if lab_validation.get("status_code") == 1:
                return error(lab_validation.get("data"))  # Stop if lab validation fails

    # Check if duplicate failed
    # if to_check_duplicate_opdbillingtemper_record(uhid_code=uhid, visit_id_code=visit_no,service_name=service_name):
        # return error('Duplicate record exists!')
    data={'bill_no_code': record_id,
        'bill_date_time':bill_date_time,
        'service_name': service_name,
        'service_charge': service_charge,
        'quantity': quantity,
        'discount': discount,
        'payable_amount': total_amount,
        'net_amount': net_ammount,
        'paid_amount': paid_amount,
        'outstanding_amount': outstanding_amount,
        'order_id': order_id,
        'requisition_id': requisition_id,}
    data['code'] = generate_random_id('ABC')
    
    data['branch']=branch_id
    data_create = data.copy()
    data_create['code'] = generate_random_id('ABC')
    data_create['temp_record_type']='create'
    # Initialize the serializer with the data
    serializer_temp = OpdBillingSubTempSerializer(data=data_create)
    serializer_live=OpdBillingSubLiveSerializer(data=data)
    print('validate ===================>,',serializer_live.is_valid(),serializer_temp.is_valid())
    # Validate and save the serializer data
    if serializer_live.is_valid() and serializer_temp.is_valid() :
        temp_instance = serializer_temp.save()
        type=temp_instance.temp_record_type

        model_name='OpdBillingSub'
        record_id=temp_instance.pk
        # **Save Lab Data Only If Billing Group is NOT "CASH"**
        if billing_group == "CASH":
            # Filter only services with "Service is valid for LabPending"
            valid_lab_services = [
                service for service in lab_validation["data"]
                if service.get("message") == "Service is valid for LabPending"
            ]

            if valid_lab_services:
                for service in valid_lab_services:  # Loop through valid services
                    service_code_id = service.get("service_code")  # Extract service_code
                    # initial_service_details = get_service_details(service_code)  
                    # print('service_code_id==================>', service_code_id)
                    # Save each service in the pending investigation table
                    labolatory_data = create_labpendinginvestigation(main_bill_instance.uhid.code, main_bill_instance.visit_no.code, service_code_id, outsource=False)
                    print("Lab Data Created:", labolatory_data)

        # Call auditing and authorization functions if needed
        is_audit = model_audit(request,APP_NAME,model_name,record_id)
        is_authorization = self_authorization(request,APP_NAME,model_name, record_id,type)
        
        user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=record_id,type=type)
        if user_ids_resp is None:
            return success(f'Successfully created {temp_instance} Temp in opd billing sub ')
    
    else:
        errors = {
            'temp_errors': serializer_temp.errors,
            'live_errors': serializer_live.errors,
        }
        return error(f"Error: {errors}")
    # except ValidationError as e:
    #     return error(f"Validation Error: {e}")
    # except Exception as e:
    #     return error(f"An error occurred: {e}")

def update_opdbillingsub_temp(code,type,bill_no=None, service_name=None, service_charge=None, quantity=None, discount=None, payable_amount=None, net_amount=None, paid_amount=None, outstanding_amount=None, order_id=None, requisition_id=None):
    """
    Updates a OpdBillingSub instance with the provided data.
    
    Args:
        opdbillingsub_id (int): ID of the OpdBillingSub to update.
        bill_no=None, service_name=None, service_charge=None, quantity=None, discount=None, payable_amount=None, net_amount=None, paid_amount=None, outstanding_amount=None, order_id=None, requisition_id=None: Keyword arguments for OpdBillingSub fields to update.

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

        if  is_have_permission(request,APP_NAME, 'OpdBillingSub',code):

            existing_instance = OpdBillingSubTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'bill_no': bill_no,
			'service_name': service_name,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'payable_amount': payable_amount,
			'net_amount': net_amount,
			'paid_amount': paid_amount,
			'outstanding_amount': outstanding_amount,
			'order_id': order_id,
			'requisition_id': requisition_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdBillingSubTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OpdBillingSub'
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
			'service_name': service_name,
			'service_charge': service_charge,
			'quantity': quantity,
			'discount': discount,
			'payable_amount': payable_amount,
			'net_amount': net_amount,
			'paid_amount': paid_amount,
			'outstanding_amount': outstanding_amount,
			'order_id': order_id,
			'requisition_id': requisition_id,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdBillingSubTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OpdBillingSub'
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
     
    except  OpdBillingSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_opdbillingsub(opdbillingsub_id=None):
    """
    Retrieves and serializes a OpdBillingSub instance by its ID or all instances if ID is None.
    
    Args:
        OpdBillingSub_id (int, optional): ID of the OpdBillingSub to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if opdbillingsub_id is not None:
            record = OpdBillingSubTemp.objects.get(pk=opdbillingsub_id,branch_id=branch_id)
            serializer = OpdBillingSubTempSerializer(record).data
        else:
            obj = OpdBillingSubLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='OpdBillingSub')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'OpdBillingSub').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'OpdBillingSub')
            live_data = OpdBillingSubLiveSerializer(obj, many=True).data
            temp_data = OpdBillingSubTempSerializer(obj_pa, many=True).data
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


def view_opdbillingsub_single(code):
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

        record = OpdBillingSubLive.objects.get(pk=code,branch_id=branch_id)
        serializer = OpdBillingSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")


def pa_opdbillingsub(opdbillingsub_id,model_name):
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

        record = OpdBillingSubTemp.objects.get(pk=opdbillingsub_id,branch_id=branch_id)
        serializer = OpdBillingSubTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'opdbillingsub':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_opdbillingsub(opdbillingsub_id,model_name):
    """
    Deletes a OpdBillingSub instance with the given ID.
    
    Args:
        opdbillingsub_id (int): ID of the OpdBillingSub to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OpdBillingSub', opdbillingsub_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, opdbillingsub_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=opdbillingsub_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = OpdBillingSubLive.objects.get(pk=opdbillingsub_id,branch_id=branch_id)
            serializer = OpdBillingSubLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'OpdBillingSub', opdbillingsub_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'OpdBillingSub':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except OpdBillingSubLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opdbillingsub_tempdata(opdbillingsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdBillingSubTemp.objects.get(code=opdbillingsub_id,branch_id=branch_id)
        serializer = OpdBillingSubTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_opdbillingsub_live(opdbillingsub_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdBillingSubLive.objects.get(code=opdbillingsub_id,branch_id=branch_id)
        serializer = OpdBillingSubLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_OpdBillingSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdBillingSubTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except OpdBillingSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_OpdBillingSub(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdBillingSubLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except OpdBillingSubTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")





from registration.models import *
from master.models import *


def create_opdpayment(uhid, visit_no, bill_no, mode_type, net_amount, paid_amount, outstanding_amount, bank_no, card_no, paid_by, ref_number, card_holder_name, payment_type, receiving_bank_name, receipt_no=None):
    """
    Creates a OpdPayment instance with the provided data.
        Args:
        uhid, visit_no, bill_no, mode_type, net_amount, paid_amount, outstanding_amount, bank_no, card_no, paid_by, ref_number, card_holder_name, receipt_no, payment_type, receiving_bank_name: Keyword arguments for OpdPayment fields.

    Returns:
        dict: Success or error message.
        APP_NAME = __name__.split('.')[0]

    """
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        receipt_no=generate_unique_id('OpdPayment')

        branch_id=request.user.branch.id

        data={'uhid': uhid,
			'visit_no': visit_no,
			'bill_no': bill_no,
            'date_time':current_date_time,
			'mode_type': mode_type,
			'net_amount': net_amount,
			'paid_amount': paid_amount,
			'outstanding_amount': outstanding_amount,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'receipt_no': receipt_no,
			'payment_type': payment_type,
			'receiving_bank_name': receiving_bank_name,}
        data['code'] = generate_random_id('ABC')
        
        data['branch']=branch_id
        data_create = data.copy()
        data_create['code'] = generate_random_id('ABC')
        data_create['temp_record_type']='create'
        #To update payment status in opd billing main.
        if float(net_amount) == float(paid_amount) and float(outstanding_amount) == 0:
            payment_status = "Paid"
            bill_status = "Closed"
        else:
            payment_status = "Partially Paid"
            bill_status = "Pending"
        # Initialize the serializer with the data
        serializer_temp = OpdPaymentTempSerializer(data=data_create)
        serializer_live=OpdPaymentLiveSerializer(data=data)
        print('serializer_live.is_valid() and serializer_temp.is_valid()',serializer_live.is_valid(), serializer_temp.is_valid())
        # Validate and save the serializer data
        if serializer_live.is_valid() and serializer_temp.is_valid() :
            temp_instance = serializer_temp.save()
            type=temp_instance.temp_record_type
            #To update payment details in opd billing main.
            response = to_update_payment_opdbilling(code=bill_no,paid_amount=paid_amount,outstanding_amount=outstanding_amount,payment_status=payment_status,bill_status=bill_status)
            # print('response=================================>,',response)

            model_name='OpdPayment'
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

def update_opdpayment_temp(code,type,uhid=None, visit_no=None, bill_no=None, mode_type=None, net_amount=None, paid_amount=None, outstanding_amount=None, bank_no=None, card_no=None, paid_by=None, ref_number=None, card_holder_name=None, receipt_no=None, payment_type=None, receiving_bank_name=None):
    """
    Updates a OpdPayment instance with the provided data.
    
    Args:
        opdpayment_id (int): ID of the OpdPayment to update.
        uhid=None, visit_no=None, bill_no=None, mode_type=None, net_amount=None, paid_amount=None, outstanding_amount=None, bank_no=None, card_no=None, paid_by=None, ref_number=None, card_holder_name=None, receipt_no=None, payment_type=None, receiving_bank_name=None: Keyword arguments for OpdPayment fields to update.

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

        if  is_have_permission(request,APP_NAME, 'OpdPayment',code):

            existing_instance = OpdPaymentTemp.objects.filter(code=code).first()
            
            if existing_instance:
                data={'uhid': uhid,
			'visit_no': visit_no,
			'bill_no': bill_no,
			'mode_type': mode_type,
			'net_amount': net_amount,
			'paid_amount': paid_amount,
			'outstanding_amount': outstanding_amount,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'receipt_no': receipt_no,
			'payment_type': payment_type,
			'receiving_bank_name': receiving_bank_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdPaymentTempSerializer(existing_instance,data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type
                    model_name='OpdPayment'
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
			'visit_no': visit_no,
			'bill_no': bill_no,
			'mode_type': mode_type,
			'net_amount': net_amount,
			'paid_amount': paid_amount,
			'outstanding_amount': outstanding_amount,
			'bank_no': bank_no,
			'card_no': card_no,
			'paid_by': paid_by,
			'ref_number': ref_number,
			'card_holder_name': card_holder_name,
			'receipt_no': receipt_no,
			'payment_type': payment_type,
			'receiving_bank_name': receiving_bank_name,}
                data['code']=code
                
                data['branch']=branch_id
                data['temp_record_type']=type
                # Initialize the serializer with the data
                serializer_temp = OpdPaymentTempSerializer(data=data)
                
                # Validate and save the serializer data
                if serializer_temp.is_valid() :
                    temp_instance = serializer_temp.save()
                    type=temp_instance.temp_record_type

                    model_name='OpdPayment'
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
     
    except  OpdPaymentTemp.DoesNotExist:
        return error('Instance does not exist')
    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")



def view_opdpayment(opdpayment_id=None):
    """
    Retrieves and serializes a OpdPayment instance by its ID or all instances if ID is None.
    
    Args:
        OpdPayment_id (int, optional): ID of the OpdPayment to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if opdpayment_id is not None:
            record = OpdPaymentTemp.objects.get(pk=opdpayment_id,branch_id=branch_id)
            serializer = OpdPaymentTempSerializer(record).data
        else:
            obj = OpdPaymentLive.objects.filter(is_deactivate=False,branch_id=branch_id)
            mapping = WorkflowMapping.objects.filter(branch_id=branch_id,table_name__model_name__exact='OpdPayment')
            work_flow=WorkflowMappingSerializer(mapping,many=True).data
            obj_pa = get_temp_record(request,APP_NAME,'OpdPayment').filter(~Q(temp_status='unauthorized_sent'))
            obj_wait_auth = get_record_for_authorize(str(request.user.pk),str(request.user.branch.pk),'OpdPayment')
            live_data = OpdPaymentLiveSerializer(obj, many=True).data
            temp_data = OpdPaymentTempSerializer(obj_pa, many=True).data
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


def view_opdpayment_single(code):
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

        record = OpdPaymentLive.objects.get(pk=code,branch_id=branch_id)
        serializer = OpdPaymentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    
def view_opdpayment_bill(bill_no):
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

        records = OpdPaymentLive.objects.filter(bill_no=bill_no,branch_id=branch_id)
        serializer = OpdPaymentLiveSerializer(records, many=True).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")

def pa_opdpayment(opdpayment_id,model_name):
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

        record = OpdPaymentTemp.objects.get(pk=opdpayment_id,branch_id=branch_id)
        serializer = OpdPaymentTempSerializer(record).data
        
        type=record.temp_record_type
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch_id=branch_id).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'opdpayment':serializer,
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except Exception as e:
        return error(f"An error occurred: {e}")



def delete_opdpayment(opdpayment_id,model_name):
    """
    Deletes a OpdPayment instance with the given ID.
    
    Args:
        opdpayment_id (int): ID of the OpdPayment to delete.

    Returns:
        dict: A success response if deletion is successful,
              or an error response if an exception occurs.
    """
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if  is_have_permission(request,APP_NAME, 'OpdPayment', opdpayment_id):
            type='delete'

            is_authorization = self_authorization_for_delete(request,APP_NAME,model_name, opdpayment_id,type)
            user_ids_resp=get_next_user_from_work_flow(request,model_name,temp_instance=opdpayment_id,type=type)
 
            sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,workflow_type=type,branch_id=branch_id)
            
            record = OpdPaymentLive.objects.get(pk=opdpayment_id,branch_id=branch_id)
            serializer = OpdPaymentLiveSerializer(record).data

            get_table_name = ModelRegistration.objects.get(model_name=model_name,branch_id=branch_id)
            serializers=ModelRegistrationSerializer(get_table_name).data
            
            workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type=type,branch_id=branch_id)
            serializers_data=WorkflowMappingSerializer(workflow_mapping).data

            if user_ids_resp is not None and sent_auth.send_to_authorized == 'False' and sent_auth.same_user_authorized == 'False':

                obj = delete_record(request,APP_NAME, 'OpdPayment', opdpayment_id)
                return success("Successfully deleted")
            
            else:
                data={
                    'OpdPayment':serializer,
                    'table_data':serializers,
                    'workflow_data':serializers_data
                }
                return success(data)
        else:
            return error('you have no permission to delete the record')
    
    except OpdPaymentLive.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def view_opdpayment_tempdata(opdpayment_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdPaymentTemp.objects.get(code=opdpayment_id,branch_id=branch_id)
        serializer = OpdPaymentTempSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")
    

def view_opdpayment_live(opdpayment_id):
  
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        record = OpdPaymentLive.objects.get(code=opdpayment_id,branch_id=branch_id)
        serializer = OpdPaymentLiveSerializer(record).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")



def authorize_request_data_OpdPayment(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdPaymentTemp.objects.get(pk=pk,branch_id=branch_id)
        work_flow_type=get_instance.temp_record_type
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,work_flow_type)
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()

        return success(req)
    
    except OpdPaymentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def authorize_request_data_delete_OpdPayment(table_name,approval_user_id,pk):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        get_instance=OpdPaymentLive.objects.get(pk=pk,branch_id=branch_id)
  
        req = authorize_request(request,table_name, pk, request.user.pk, approval_user_id,type='delete')
        if req:
            get_instance.temp_status='unauthorized_sent'
            get_instance.save()
        return success(req)
    
    except OpdPaymentTemp.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def view_patientsregistrationsallinone_otp(patientsregistrationsallinone_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch_id = request.user.branch.id
        try:
            record = PatientsRegistrationsAllInOneTemp.objects.get(code=patientsregistrationsallinone_id, branch_id=branch_id,email_otp_verification_status=False)
            serializer = PatientsRegistrationsAllInOneTempSerializer(record).data
        except PatientsRegistrationsAllInOneTemp.DoesNotExist:
            try:
                record = PatientsRegistrationsAllInOneLive.objects.get(pk=patientsregistrationsallinone_id, branch_id=branch_id,email_otp_verification_status=False)
                serializer = PatientsRegistrationsAllInOneLiveUpdatedSerializer(record).data
            except PatientsRegistrationsAllInOneLive.DoesNotExist:
                return error("Record not found in both tables")
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")

def view_opdbillingsub_bill(bill_no):
    """
    Retrieves and serializes a NoSeriesLinesA instance by its bill_no or all instances if ID is None.
    
    Args:
        NoSeriesLinesA_id (int, optional): ID of the NoSeriesLinesA to retrieve.

    Returns:
        dict: A success response with the serialized data if found,
              or an error response if an exception occurs.
    """
    
    try:
        print('bill_no=====================================>,',bill_no)
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        records = OpdBillingSubLive.objects.filter(bill_no=bill_no,branch_id=branch_id)
        serializer = OpdBillingSubLiveSerializer(records, many=True).data
        
        return success(serializer)

    except Exception as e:
        return error(f"An error occurred: {e}")