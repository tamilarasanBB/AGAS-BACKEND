from django.utils import timezone
from django.shortcuts import get_object_or_404
from django.core.exceptions import ValidationError
from mainapp.views import *
from workflow.ms_crud import custom_checking
from workflow.serializers import WorkflowMappingSerializer
from .models import *
from .serializers import *
from .middleware import get_current_request
from .scripts import *
import pandas as pd
from django.core.files.storage import default_storage
from django.core.files.uploadedfile import InMemoryUploadedFile
from io import BytesIO
import os
from django.db import transaction
from importlib import import_module
from django.apps import apps


APP_NAME = __name__.split('.')[0]


def get_table_name(model_name):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        get_table_name = ModelRegistration.objects.filter(model_name=model_name).first()
        serializers=ModelRegistrationSerializer(get_table_name).data

        workflow_mapping=WorkflowMapping.objects.get(table_name=get_table_name,workflow_type='create')
        serializers_data=WorkflowMappingSerializer(workflow_mapping).data

        data={
            'table_data':serializers,
            'workflow_data':serializers_data
        }
        return success(data)
    
    except ModelRegistration.DoesNotExist:
        error_log_v1('Instance does not exist')
        return error('Instance does not exist')
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")


def authorize_data(pk,app_name,model_name,work_flow_type):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        ApprovalRecords.objects.filter(
            approval_user=request.user,
            model_name__model_name__iexact=model_name,  # Filtering on the model name in ModelRegistration
        ).update(record_status="approved", updated_at=timezone.now())
       
        # here write the logic to check whether all user has been approved or not?
        obj = AuthorizeRequest.objects.filter(table_name__model_name__iexact=model_name,workflow_type=work_flow_type).last()

        if obj is not None and obj.next_approval_user is not None:
          
            res = custom_checking(model_name)
 
            current_index = res.index(obj.next_approval_user.pk)
            # ===== thi code is for sequencial approval start ============
            i = 0
            for j in res:
                print('i ', i)
                print('current_index ', current_index)
                if i == current_index:
                    approval_user = j
                    print('i ', i)
                    print('i ', len(res))
                    if i+1 == len(res):
                        next_approval_user = None
                    else:
                        next_approval_user = res[i+1]
                    obj.approval_user_id = approval_user
                    obj.next_approval_user_id = next_approval_user
                    obj.save()
                    break
                i+=1
        
        move_temp_live = move_record_temp_to_live(request,app_name,model_name, pk)
        return success(move_temp_live)
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")
    
def authorize_data_for_delete(pk,app_name,model_name):

    try:
       
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch=request.user.branch

        ApprovalRecords.objects.filter(
            approval_user=request.user,
            model_name__model_name__iexact=model_name,  # Filtering on the model name in ModelRegistration
            branch=branch
        ).update(record_status="approved")

        # here write the logic to check whether all user has been approved or not?
        sent_auth=WorkflowMapping.objects.get(table_name__model_name__iexact=model_name,branch=branch,workflow_type='delete')

        if sent_auth.same_user_authorized == True :
            obj = delete_record(request,app_name, model_name, pk)
            return success('record deleted successfully')
        return success('data not be deleted')
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")


def check_with_data(pk,model_name):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        is_cheker_valid = maker_checker_validation(request, model_name, pk)
        return success(is_cheker_valid)
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")

def auth_request_data_with_obj(pk,app_name):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch=request.user.branch
        auth_request = AuthorizeRequest.objects.get(pk=pk,branch=branch)
        record_id = auth_request.record_id
        table_name = auth_request.table_name

        work_flow_type=auth_request.workflow_type
        
        record_details = get_record_various_models_by_pk(app_name,table_name, record_id, output_as_dict=True,type=work_flow_type)
        serializers=AuthorizeRequestSerializer(auth_request).data
        data={
            'record_details':record_details,
            'record_id':serializers
        }     
        return success(data)
    
    except AuthorizeRequest.DoesNotExist:
        error_log_v1("Instance does not exist")
        return error('Instance does not exist')
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")
     
def get_record_various_models_by_pk_data(pk,id,app_name,model_name):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch=request.user.branch
        ApprovalRecords.objects.filter(
            approval_user=request.user,
            model_name__model_name__iexact=model_name,record_id=pk,  # Filtering on the model name in ModelRegistration
            branch=branch
        ).update(record_status="approved")

        # here write the logic to check whether all user has been approved or not?
        obj = AuthorizeRequest.objects.get(pk=id,branch=branch)
   
        work_flow_type=obj.workflow_type
        if obj is not None and obj.next_approval_user is not None:
         
            res = custom_checking(model_name,type=work_flow_type)
            print(res)
            current_index = res.index(obj.next_approval_user.pk) 
            # ===== thi code is for sequencial approval start ============
            i = 0
            for j in res:
               
                if i == current_index:
                    approval_user = j
                   
                    if i+1 == len(res):
                        next_approval_user = None
                    else:
                        next_approval_user = res[i+1]
                    obj.approval_user_id = approval_user
                    obj.next_approval_user_id = next_approval_user
                    obj.save()
                    break
                i+=1
        else:
            if work_flow_type == 'delete':
                record = delete_record(request,app_name,model_name, obj.record_id)
                if obj.next_approval_user is None:
                    obj.is_authorized = True
                    obj.save()
            else:
                move_temp_live = move_record_temp_to_live(request,app_name,model_name, pk)
                if obj.next_approval_user is None:
                    obj.is_authorized = True
                    obj.save()

        serializers=AuthorizeRequestSerializer(obj).data
        return success(serializers)
    
    except AuthorizeRequest.DoesNotExist:
        error_log_v1("Instance does not exist")
        return error('Instance does not exist')
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")


def get_record_various_models_by_pk_data_multivalue(pk,id,app_name,model_name,field_name,sub_model_name:list):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch=request.user.branch

        ApprovalRecords.objects.filter(
            approval_user=request.user,
            model_name__model_name__iexact=model_name,record_id=pk,  # Filtering on the model name in ModelRegistration
            branch=branch
        ).update(record_status="approved")

        # here write the logic to check whether all user has been approved or not?
        obj = AuthorizeRequest.objects.get(pk=id,branch=branch)
        work_flow_type=obj.workflow_type
        if obj is not None and obj.next_approval_user is not None:
         
            res = custom_checking(model_name,work_flow_type)
            print(res)
            current_index = res.index(obj.next_approval_user.pk) 
            # ===== thi code is for sequencial approval start ============
            i = 0
            for j in res:
                
                if i == current_index:
                    approval_user = j
                   
                    if i+1 == len(res):
                        next_approval_user = None
                    else:
                        next_approval_user = res[i+1]
                    obj.approval_user_id = approval_user
                    obj.next_approval_user_id = next_approval_user
                    obj.save()
                    break
                i+=1
        else:
            objects=pk
            APP_NAME=app_name

            if work_flow_type == 'delete':
                record = delete_record(request,app_name,model_name, obj.record_id)
            else:
                is_authorization = move_record_temp_to_live_for_multivalue(request,APP_NAME,model_name, objects,sub_model_name, field_name)
           
            if obj.next_approval_user is None:
                obj.is_authorized = True
                obj.save()

        serializers=AuthorizeRequestSerializer(obj).data
        return success(serializers)
    
    except AuthorizeRequest.DoesNotExist:
        error_log_v1("Instance does not exist")
        return error('Instance does not exist')
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")


def have_permission(code,app_name,model_name):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        if not is_have_permission(request,app_name, model_name, code):
            return success(False)
        else:
            return success(True)
        
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")


def unauthorized_return(notes,record_id,app_name,model_name,pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch=request.user.branch

        obj_ar = AuthorizeRequest.objects.get(pk=pk,branch=branch)
        obj_ar.is_authorized_return = True
        obj_ar.save()
        work_flowtype=obj_ar.workflow_type
        obj = get_record_various_models_by_pk(app_name,model_name, record_id,work_flowtype, output_as_dict=False)
        obj.temp_status = 'unauthorized_return'
        obj.temp_notes = notes
        obj.save()
        return success('unauthorized request returned sucessfully')
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")


def get_record_from_the_various_models(app_name,model_name,code):
    try:
        type=None
        record_details = get_record_various_models_by_pk(app_name,model_name, code,type, output_as_dict=True, model_suffix="Live")
        return success(record_details)

    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")


def delegate_user_data(user_id,model_name,pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch=request.user.branch
        model_get = ModelRegistration.objects.filter(model_name=model_name,branch=branch).last()

        resp = delegate_users(user_id, model_get.pk, pk,branch.pk)
        return success(resp)

    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")
    

def get_next_user_from_work_flow(request,model_name,type,temp_instance):
    try:
        branch=request.user.branch
        get_table_name = ModelRegistration.objects.filter(model_name=model_name,branch=branch).first()

        approver_ids = custom_checking(model_name,type)
    
        approval_records = []
        if approver_ids is not None:
            for approver_id in approver_ids:
                approval_record = ApprovalRecords(model_name=get_table_name,record_id=temp_instance,approval_user_id=approver_id,branch=branch,record_status='pending')
                approval_records.append(approval_record)

            ApprovalRecords.objects.bulk_create(approval_records)
            user_ids_resp = custom_checking(model_name,type)
            
            next_approval_user_id = None  
            if user_ids_resp is not None:
                if len(user_ids_resp) == 1:
                    approval_user_id = user_ids_resp[0]
                 
                else:
                    approval_user_id = user_ids_resp[0]
              
                    next_approval_user_id = user_ids_resp[1]
                
                req = authorize_request(request,get_table_name.pk, temp_instance, request.user.pk, approval_user_id,type=type,next_approval_user=next_approval_user_id)
            return None
        return None
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")
        

def create_genericreport(name,view_msname,filter_ms_name,filters):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error(f'Authentication credentials were not provided.')
        
        branch=request.user.branch
        record = GenericReport.objects.create(
            name = name,
            view_msname = view_msname,
            filter_ms_name = filter_ms_name,
            filters = filters,
            branch=branch,
            created_by = request.user
        )
        return success(f"GenericReport {record.name} Created Successfully")
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(str(e))
    
def get_genericreport(view_msname):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error(f'Authentication credentials were not provided.')
        
        branch=request.user.branch
        
        record = GenericReport.objects.filter(view_msname=view_msname,branch=branch)
        serializer = GenericReportSerializer(record,many=True)

        # Return a success response with the serialized data
        return success(serializer.data)
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(str(e))

def delete_genericreport(report_id):
    try:
        record = get_object_or_404(GenericReport, id=report_id)
        record.delete()
        return success(f"GenericReport '{record.name}' deleted successfully.")
    
    except GenericReport.DoesNotExist:
        error_log_v1(f"GenericReport ID {report_id} not found")
        return error(f'GenericReport ID {report_id} not found')
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(str(e))
    
def generate_report(report_id):
    try:
        # Get the report definition
        report = GenericReport.objects.get(id=report_id)
        ms_id = MSRegistration.objects.get(mservice_name=report.filter_ms_name).mservice_id
        ms_payload = report.filters

        get_response = check_ms_id_exists_or_not(ms_id)
        get_ms_payload = payload_key_validation(ms_id, ms_payload)
        if get_response == 'valid_ms_id':
            get_obj = MSRegistration.objects.get(mservice_id=ms_id)
            ms_function = get_obj.mservice_name
            get_module_name = get_module_msid_wise(ms_id)
            my_function = call_all_function(get_module_name, str(ms_function))
            if my_function:
                try:
                    fun_response = my_function(**ms_payload)
                    return fun_response
                except Exception as e:
                    return error(str(e)) 
        else:
            error_log_v1("Function Import Error")
            return error('Function Import Error') 
        
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(str(e)) 
    

def get_filtername(report_id):
    try:
        # Get the report definition
        report = GenericReport.objects.get(id=report_id)
        serializer=GenericReportSerializer(report)       
        return success(serializer.data)
        
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(str(e)) 


def authorize_data_mulit_value(pk,app_name,model_name,sub_model_name,field_name):
    try:
        request = get_current_request()
        obj=pk
        is_authorization = move_record_temp_to_live_for_multivalue(request,app_name,model_name, obj, sub_model_name, field_name)
   
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(f"An error occurred: {e}")
    

#===================Import and Export =================


def export_data(app_name,model_name):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error(f'Authentication credentials were not provided.')
        
        branch=request.user.branch
        
        source_model = apps.get_model(app_name, f'{model_name}Live')
        serializer_module = import_module(f'{app_name}.serializers')
        source_serializer_class = getattr(serializer_module, f'{model_name}LiveSerializerView')
     
        source_records = source_model.objects.filter(branch=branch)
        source_serializer = source_serializer_class(source_records, many=True)
        serialized_data = source_serializer.data

        return success(serialized_data)
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(str(e))


def get_data_from_field(app_name, model_name, selectedFields):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error(f'Authentication credentials were not provided.')
        
        branch = request.user.branch
        
        # Get the model dynamically
        source_model = apps.get_model(app_name, f'{model_name}Live')
        
        # Get the serializer dynamically
        serializer_module = import_module(f'{app_name}.serializers')
        source_serializer_class = getattr(serializer_module, f'{model_name}ExportLiveSerializer')
        
        # Filter records by branch
        source_records = source_model.objects.filter(branch=branch)
        
        # If selectedFields is provided, pass it to the serializer
        if selectedFields:
            source_serializer = source_serializer_class(
                source_records, 
                many=True, 
                context={'fields': selectedFields}
            )
        else:
            source_serializer = source_serializer_class(source_records, many=True)

        # Serialize the data
        serialized_data = source_serializer.data
        
        return success(serialized_data)
    
    except Exception as e:
        error_log_v1(f"An error occurred: {e}")
        return error(str(e))


    
def convert_excel_to_csv(uploaded_file):
    """Convert Excel file to CSV-like DataFrame"""
    try:
        if isinstance(uploaded_file, InMemoryUploadedFile):
            # Read the Excel file into a pandas DataFrame
            excel_data = BytesIO(uploaded_file.read())
            df = pd.read_excel(excel_data, engine='openpyxl')
            return df
        else:
            raise ValueError("Uploaded file is not a valid InMemoryUploadedFile")
    except Exception as e:
        error_log_v1(f"convert_excel_to_csv = {e}")
        print(f"Error converting Excel to CSV: {e}")
        return None



def import_data(app_name, model_name, file_type, file):
    try:
        request = get_current_request()
        
        if not request.user.is_authenticated:
            return error(f'Authentication credentials were not provided.')
        
        error_data = []  # A list to collect error information
        error_code = {}  # A dictionary to collect the error and data
        
        # Handle the file type (Excel to CSV conversion)
        if file_type == 'excel':
            # Assuming you have a function to convert Excel to CSV
            file_data = convert_excel_to_csv(file)
        else:
            file_data = pd.read_csv(file)

        # Convert NaN values to None to make the data JSON serializable
        file_data = file_data.where(pd.notnull(file_data), None)

        # Prepare data to return to the frontend
        file_contents = file_data.to_dict(orient='records')

        if file_data is not None:
            # Get the model dynamically based on the app and model name
            source_model = apps.get_model(app_name, f'{model_name}Live')

            # Ensure date columns are in the correct format (YYYY-MM-DD)
            for col in file_data.columns:
                if 'date' in col.lower():
                    file_data[col] = pd.to_datetime(file_data[col], errors='coerce').dt.strftime('%Y-%m-%d')

            # Use Django's bulk_create to insert multiple records efficiently
            for _, row in file_data.iterrows():
                fields_and_values = row.to_dict()
                fields_and_values_new = row.to_dict()
                fields_and_values['branch'] = request.user.branch  # Add the branch from the request

                try:
                    with transaction.atomic():  # Start the atomic block for each record
                        # Handle 'code' field logic
                        if 'code' not in fields_and_values:
                            fields_and_values['code'] = generate_random_id('IMP')

                        code = fields_and_values['code']
                        
                        if code is None:
                            fields_and_values['code'] = generate_random_id('IMP')

                        # Try to save or update the live record
                        try:
                            live_record = source_model.objects.get(code=fields_and_values['code'])
                            for key, value in fields_and_values.items():
                                setattr(live_record, key, value)
                            live_record.save()
                        except source_model.DoesNotExist:
                            live_record = source_model.objects.create(**fields_and_values)

                        # Handle Many-to-Many relationships (if applicable)
                        for m2m_field, value in fields_and_values.items():
                            if isinstance(value, list) or ',' in str(value):
                                related_manager = getattr(live_record, m2m_field, None)
                                if related_manager:
                                    related_objects = related_manager.model.objects.filter(code__in=value.split(','))
                                    related_manager.set(related_objects)

                        # Record history for each created record
                        record_history(request, app_name, model_name, live_record.pk)

                except Exception as e:
                    # If an exception occurs during the atomic block, we log the error and continue
                    error_code = {
                        'error': str(e),
                        'file_data': fields_and_values_new  # Send file data even on error
                    }
                    error_data.append(error_code)
                    # Continue processing other records even if this one failed
                    continue
    
            if len(error_data) >=1:
                return error({
                    'error_data': error_data  # Include failed records with their error details
                })
            # Return success and the processed data
            return success({
                'success': 'Records saved successfully',
                'file_data': file_contents,  # Include the file data in the response
                'error_data': error_data  # Include failed records with their error details
            })

        else:
            return error({'error': 'The file is empty or not valid.'})

    except Exception as e:
        # Log error and return error message
        error_log_v1(f"import_data - Exception: {str(e)}")
        return error({
            'error': str(e),
            'file_data': file_contents if 'file_contents' in locals() else []  # Send file data even on error
        })

# def import_data(app_name, model_name, file_type, file):
#     try:
#         request = get_current_request()
        
#         if not request.user.is_authenticated:
#             return error(f'Authentication credentials were not provided.')
        
#         branch = request.user.branch
        
#         # Handle file type (Excel to CSV conversion)
#         if file_type == 'excel':
#             file = convert_excel_to_csv(file)
#         else:
#             file = pd.read_csv(file)

#         if file is not None:
#             # Get the model dynamically
#             source_model = apps.get_model(app_name, f'{model_name}Live')
            
#             # Ensure date columns are in the correct format (YYYY-MM-DD)
#             for col in file.columns:
#                 if 'date' in col.lower():  # Assuming date columns have 'date' in their name
#                     file[col] = pd.to_datetime(file[col], errors='coerce').dt.strftime('%Y-%m-%d')

#             # Use Django's bulk_create to insert multiple records efficiently
#             with transaction.atomic():  # Ensure all records are saved in a single transaction
#                 for _, row in file.iterrows():
#                     # Map each row of data to model fields
#                     fields_and_values = row.to_dict()
#                     fields_and_values['branch'] = branch  # Add the branch from the request
                    
#                     fields_and_values['code'] = generate_random_id('IMP')
#                     # Create the live record (assuming fields_and_values already has required fields)
#                     live_record = source_model.objects.create(**fields_and_values)

#                     # Handle Many-to-Many relationships if applicable
#                     for m2m_field, value in fields_and_values.items():
#                         if isinstance(value, list) or ',' in str(value):  # If the value is a list or comma-separated
#                             related_manager = getattr(live_record, m2m_field, None)
#                             if related_manager:  # Ensure the field is a ManyToManyField
#                                 related_objects = (
#                                     related_manager.model.objects.filter(code__in=value.split(','))
#                                     if 'code' in [field.name for field in related_manager.model._meta.fields]
#                                     else related_manager.model.objects.filter(id__in=value.split(','))
#                                 )
#                                 related_manager.set(related_objects)

#                     # Record history for each created record
#                     record_history(request, app_name, model_name, live_record.pk)
                
#                 return success('Record saved successfully')
        
#         else:
#             error_log_v1("The file is empty or not valid.")
#             print("The file is empty or not valid.")
    
#     except Exception as e:
#         error_log_v1(f"import_data = {e}")
#         return error(str(e))


# def import_data(app_name,model_name,file_type,file):
#     try:
#         request = get_current_request()
#         if not request.user.is_authenticated:
#             return error(f'Authentication credentials were not provided.')
        
#         branch=request.user.branch
        
#         if file_type == 'excel':
#             file = convert_excel_to_csv(file)
#         else :
#             file = pd.read_csv(file)

#         if file is not None:
#             # Get the model dynamically
#             source_model = apps.get_model(app_name, f'{model_name}Live')
 
#             # Use Django's bulk_create to insert multiple records efficiently (if applicable)
#             with transaction.atomic():  # Ensure all records are saved in a single transaction
             
#                 for _, row in file.iterrows():
              
#                     # Map each row of data to model fields
#                     fields_and_values = row.to_dict()
#                     fields_and_values['branch'] = branch
#                     # Create the live record (assuming fields_and_values already has required fields)
#                     live_record = source_model.objects.create(**fields_and_values)

#                     # Handle ManyToManyField relationships if applicable
#                     for m2m_field, value in fields_and_values.items():
#                         if isinstance(value, list) or ',' in str(value):  # If the value is a list or code-related
#                             related_manager = getattr(live_record, m2m_field, None)
#                             if related_manager:  # Ensure the field is a ManyToManyField
#                                 related_objects = (
#                                     related_manager.model.objects.filter(code__in=value.split(','))
#                                     if 'code' in [field.name for field in related_manager.model._meta.fields]
#                                     else related_manager.model.objects.filter(id__in=value.split(','))
#                                 )
#                                 related_manager.set(related_objects)

#                     # Record history for each created record
#                     record_history(request, app_name, model_name, live_record.pk)
#                 return success('Record saved sucessfully')

                    
#         else:
#             error_log_v1("The file is empty or not valid.")
#             print("The file is empty or not valid.")

#     except Exception as e:
#         error_log_v1(f"import_data = {e}")
#         return error(str(e))


#===============Notification MS===================


# def view_notification(id=None):
#     try:
#         request = get_current_request()
#         if not request.user.is_authenticated:
#             return error('Login required')
        
#         branch_id=request.user.branch.id

#         if id is not None:
#             record=AuthorizeRequest.objects.get(pk=id,branch_id=branch_id)
#             serializers=AuthorizeRequestSerializer(record).data
#             return success(serializers)
#         else:
#             record=AuthorizeRequest.objects.filter(is_authorized=False,approval_user=request.user,branch_id=branch_id)
#             serializers=AuthorizeRequestSerializer(record,many=True).data
#             return success(serializers)
        
#     except AuthorizeRequest.DoesNotExist:
#         return error('Instance does not exist')
#     except Exception as e:
#         return error(f"An error occurred: {e}")
    

# #=================Model Registrations=======

# def app_and_model_registration(request):
#     try:
#         request = get_current_request()
#         if not request.user.is_authenticated:
#             return error('Login required')
        
#         branch_id=request.user.branch.id

#         config_path = os.path.join(os.path.dirname(__file__), '../config/model_config.json')

#         with open(config_path, 'r') as config_file:
#             config = json.load(config_file)
#             app, model_instances = save_app_and_models(config,branch_id)
#         return success('App and Model Sucessfully Registered')
#     except Exception as errors:
#         print('app_and_model_registration',errors)
#         return Response({'error': str(errors)}, status=status.HTTP_404_NOT_FOUND)