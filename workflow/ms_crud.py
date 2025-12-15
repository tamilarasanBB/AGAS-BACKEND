from mainapp.middleware import get_current_request
from .models import *
from mainapp.models import AuthorizeRequest
from django.shortcuts import render,redirect,get_object_or_404
from django.db.models import Max
from django.http import JsonResponse
from .scripts import id_generation
from .field_validation import *
from mainapp.scripts import *
from .serializers import *

def get_workflow_setup(model_name,type=None):
    """
    This function is responsible to check whether given model name is mapped with workflow setup or not.\
    Args:
        model_name:  str type, pass name of the models that already registered

    Returns: setup_id if found else None

    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        obj = WorkflowMapping.objects.filter(table_name__model_name__iexact=model_name,branch=branch_id)

        if obj.exists():
            if type:
                data=obj.get(workflow_type=type)
                if data.workflow is not None:
                    return data.workflow.pk
                else:
                    None
            else:
                latest_mapped = obj.last()
                return latest_mapped.workflow.pk
        else:
            return None
    except Exception as error:
        print('Error Function Name : get_workflow_setup : Error Is : ',error)
        return None


def get_workflow_setup_details(workflow_setup_id):
    """
    this function is responsible for check and if records is existing then it will return the records details else None.
    Args:
        workflow_setup_id: str type

    Returns: It will return the models objects if founds else None

    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch_id=request.user.branch

        obj = WorkflowSetup.objects.get(pk=workflow_setup_id,branch=branch_id)
        return obj
    except Exception as error:
        print('Error Function Name : workflow_setup_id : Error Is : ', error)
        return None
    
def approve_details_of_workflow_group(group_id):
    """

    Args:
        group_id: to get the list of user in sequence that added into this group

    Returns: list of user else None

    """

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        branch_id=request.user.branch
        obj = WorkflowUserGroupMapping.objects.filter(workflow_group_id=group_id,branch=branch_id).order_by('sequence')
        user_list = []
        if obj.exists():
            for data in obj:
                user_list.append(data.user.pk)
            return user_list
        else:
            return None

    except Exception as error:

        print('Error Function Name : approve_details_of_workflow_group : Error Is : ', error)
        return None

def send_authorized_request_custom(table_name_id,record_id,sender_user,approval_user_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        branch=request.user.branch
        obj = AuthorizeRequest(
            branch=branch,
            table_name_id=table_name_id,
            record_id=record_id,
            sender_user_id=sender_user,
            approval_user_id=approval_user_id,
        )

        obj.save()
        return success('Request Sucessfully Saved')

    except Exception as error:
        print('Error Function Name : send_authorized_request_custom : Error Is : ', error)
        return None


def approval_count(model_name):
    try:
        """
        Calculate the approval count based on approver details and type.
        Args:
            model_name (str): The name of the model to calculate approval count for.

        Returns:
            int: Approval count required for the given model's workflow setup.
        """
        workflow_setup_id = get_workflow_setup(model_name)
        
        if workflow_setup_id:
            setup_details = get_workflow_setup_details(workflow_setup_id)
            
            if setup_details:
                approver_type = setup_details.approver_type
                approver_limit_type = setup_details.approver_limit_type

                if approver_type == 'Approver' and approver_limit_type == 'Specific_Approver':
                    return 1  

                if approver_type == 'Workflow_User_Group' and approver_limit_type == 'Group_Approver':
                    # Use workflow user group ID to get approvers in the group
                    group_id = setup_details.user_group_mapping.pk
                    approval_details = approve_details_of_workflow_group(group_id)
                    return success(len(approval_details) if approval_details else 0)

        return success(0) 
    except Exception as e:
        return error(f"An error occurred: {e}")


def custom_checking(model_name,type=None):
    try:
        get_workflow_setup_resp = get_workflow_setup(model_name,type)
        if get_workflow_setup_resp is not None:
            wfsd = get_workflow_setup_details(get_workflow_setup_resp)
            if wfsd is not None:
                approver_type = wfsd.approver_type
                approver_limit_type = wfsd.approver_limit_type
            
                approver_ids = []
                if approver_type == 'Approver' and approver_limit_type == 'Specific_Approver':
                    approver_id = wfsd.approver_id.pk
                    approver_ids.append(approver_id)
                    return approver_ids
            
                if approver_type == 'Workflow_User_Group' and approver_limit_type == 'Group_Approver':
                    group_id = wfsd.user_group_mapping.pk
                    approval_details = approve_details_of_workflow_group(group_id)
                    if approval_details is not None:
                        return approval_details
            else:
                return None
        return None
    except Exception as e:
        return error(f"An error occurred: {e}")


#===============================MS=================================



# ==================== Sequence =======================

def sequence_list(pk=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        if pk is not None:
            sequences = Sequence.objects.get(pk=pk,branch=branch_id)
            serializers=SequenceSerializer(sequences)
        else:
            sequences = Sequence.objects.filter(branch=branch_id)
            serializers=SequenceSerializer(sequences,many=True)
        
        return success(serializers.data)
    except Sequence.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def sequence_create(sequence_series,description):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        instance = Sequence.objects.create(
            branch=branch_id,
            sequence_series=sequence_series,
            description=description,
            created_by=request.user
        )
        return success(f'Successfully created {instance} ')
    
    except Sequence.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def sequence_update(pk,sequence_series,description):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        instance = Sequence.objects.get(pk=pk)
        instance.branch=branch_id
        instance.sequence_series=sequence_series
        instance.description=description
        instance.updated_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except Sequence.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def sequence_delete(pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch
        instance = Sequence.objects.get(pk=pk,branch=branch_id)
        instance.delete()
           
        return success(f'Successfully deleted {instance} ')
    
    except Sequence.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")




 # ====================Workflow Category =======================

def workflow_category_list(pk=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        branch_id=request.user.branch
        if pk is not None:
            instances=WorkflowCategory.objects.get(pk=pk,branch=branch_id)
            serializers=WorkflowCategorySerializer(instances)
        else:
            instances = WorkflowCategory.objects.filter(branch=branch_id)
            serializers=WorkflowCategorySerializer(instances,many=True)
        return success(serializers.data)
    except WorkflowCategory.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def workflow_category_create(code,description=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        instance = WorkflowCategory.objects.create(
            branch=branch_id,
            code=code,
            description=description,
            created_by=request.user
        )
        return success(f'Successfully created {instance} ')
    
    except WorkflowCategory.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
   
def workflow_category_update(pk,code,description=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch=request.user.branch
        instance = WorkflowCategory.objects.get(pk=pk)
        instance.code=code
        instance.branch=branch
        instance.description=description
        instance.updated_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except WorkflowCategory.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def workflow_category_delete(pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = WorkflowCategory.objects.get(pk=pk,branch=branch_id)
        instance.delete()           
        return success(f'Successfully deleted {instance} ')
    
    except WorkflowCategory.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

# =============Workflow Group =============================

def workflow_group_list(pk=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        branch_id=request.user.branch
        if pk is not None:
            instances=WorkflowGroup.objects.get(pk=pk,branch=branch_id)
            serializers=WorkflowGroupSerializer(instances)
        instances = WorkflowGroup.objects.filter(branch=branch_id)
        serializers=WorkflowGroupSerializer(instances,many=True)
    
        return success(serializers.data)
    except WorkflowGroup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def workflow_group_create(code,description=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        instance = WorkflowGroup.objects.create(
            branch=branch_id,
            code=code,
            description=description,
            created_by=request.user
        )
        return success(f'Successfully created {instance} ')
    
    except WorkflowGroup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def workflow_group_update(pk,code,description=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        
        instance = WorkflowGroup.objects.get(pk=pk)
        instance.branch=branch_id
        instance.code=code
        instance.description=description
        instance.updated_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except WorkflowGroup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

   
def workflow_group_delete(pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        instance = WorkflowGroup.objects.get(pk=pk,branch=branch_id)
        instance.delete()
           
        return success(f'Successfully deleted {instance} ')
    
    except WorkflowGroup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
   

# ============== Workflow User Group mapping ====================

def workflow_user_group_mapping_list(pk=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        branch_id=request.user.branch
        
        if pk is not None:
            instances=WorkflowUserGroupMapping.objects.get(pk=pk,branch=branch_id)
            serializers=WorkflowUserGroupMappingSerializer(instances)
        else:
            instances = WorkflowUserGroupMapping.objects.filter(branch=branch_id)
            serializers=WorkflowUserGroupMappingSerializer(instances,many=True)
        
        return success(serializers.data)
    except WorkflowUserGroupMapping.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")



def workflow_user_group_mapping_create(workflow_group,user,sequence):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        
        workflow_group=WorkflowGroup.objects.get(code=workflow_group,branch=branch_id)

        sequence=Sequence.objects.get(sequence_series=sequence,branch=branch_id)
  
        instance = WorkflowUserGroupMapping.objects.create(
            workflow_group=workflow_group,
            branch=branch_id,
            user_id=user,
            sequence=sequence,
            created_by=request.user
        )
        return success(f'Successfully created {instance} ')
    
    except WorkflowUserGroupMapping.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
   

def workflow_user_group_mapping_update(pk,workflow_group,user,sequence):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        sequence=Sequence.objects.get(id=sequence,branch=branch_id)
        workflow_group=WorkflowGroup.objects.get(code=workflow_group,branch=branch_id)
        instance = WorkflowUserGroupMapping.objects.get(pk=pk,branch=branch_id)
        instance.workflow_group=workflow_group
        instance.user_id=user
        instance.branch=branch_id
        instance.sequence=sequence
        instance.updated_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except WorkflowUserGroupMapping.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")



def workflow_user_group_mapping_delete(pk):
    try:
        # Fetch the mapping to be deleted
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        
        mapping = WorkflowUserGroupMapping.objects.get(pk=pk,branch=branch_id)
        
        # Capture the workflow group and sequence series before deletion
        workflow_group = mapping.workflow_group
        deleted_sequence_series = mapping.sequence.sequence_series
        
        # Delete the mapping
        mapping.delete()

        # Shift the remaining mappings for the same workflow group
        mappings_to_update = WorkflowUserGroupMapping.objects.filter(
            workflow_group=workflow_group,
            sequence__sequence_series__gt=deleted_sequence_series,
            branch=branch_id
        ).order_by('sequence__sequence_series')

        # Loop through each mapping and decrease the sequence_series by 1
        for map_item in mappings_to_update:
            map_item.sequence.sequence_series -= 1
            map_item.sequence.save()  # Save the updated sequence for each mapping
        
        return success(f'Successfully deleted {mapping} ')
    except WorkflowUserGroupMapping.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
   
# -------------------------- dropdown option within db limit


def get_next_sequence(workflow_group_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')  
        branch_id=request.user.branch

        last_mapping = WorkflowUserGroupMapping.objects.filter(workflow_group_id=workflow_group_id,branch=branch_id).order_by('-sequence__sequence_series').first()
        
        max_sequence = Sequence.objects.aggregate(Max('sequence_series'))['sequence_series__max']
        
        if last_mapping:
            last_sequence = last_mapping.sequence.sequence_series
            next_sequences = []
            for seq in range(last_sequence + 1, last_sequence + 6):
                if seq <= max_sequence:
                    next_sequences.append(seq)
                else:
                    break
        else:
            # Starting from 1 if no previous sequence exists, but limited by max_sequence
            next_sequences = list(range(1, min(6, max_sequence + 1)))
            print('next sdepp--',next_sequences)
        return success({'next_sequences': next_sequences})
    
    except Exception as e:
        return error(f"An error occurred: {e}")


# ================== Workflow Setup ==================================


def workflow_setup_list(pk=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        print('data is comming',pk)
        branch_id=request.user.branch

        if pk is not None:
            instances=WorkflowSetup.objects.get(pk=pk,branch=branch_id)
            serializers=WorkflowSetupSerializer(instances)
        else:
            instances = WorkflowSetup.objects.filter(branch=branch_id)
            serializers=WorkflowSetupSerializer(instances,many=True)
        return success(serializers.data)
    except WorkflowSetup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
  

def workflow_setup_create(code,category,enabled,approver_type,approver_limit_type,description=None,approver_id=None,user_group_mapping=None):
    
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        if user_group_mapping:
            user_group=WorkflowGroup.objects.get(code=user_group_mapping,branch=branch_id)
        else:
            user_group=None
       
        instance = WorkflowSetup.objects.create(
            code=code,
            branch=branch_id,
            description=description,
            category_id=category,
            enabled=enabled,
            approver_type=approver_type,
            approver_limit_type=approver_limit_type,
            approver_id_id=approver_id,
            user_group_mapping=user_group,
            created_by=request.user
        )
        return success(f'Successfully created {instance} ')
    
    except WorkflowSetup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def workflow_setup_update(pk,code,category,enabled,approver_type,approver_limit_type,description=None,approver_id=None,user_group_mapping=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        if user_group_mapping:
            user_group=WorkflowGroup.objects.get(code=user_group_mapping,branch=branch_id)
        else:
            user_group=None
        instance = WorkflowSetup.objects.get(pk=pk,branch=branch_id)
        instance.code=code
        instance.branch=branch_id
        instance.description=description
        instance.updated_by=request.user
        instance.category_id=category
        instance.enabled=enabled
        instance.approver_type=approver_type
        instance.approver_limit_type=approver_limit_type
        instance.approver_id_id=approver_id
        instance.user_group_mapping=user_group
        instance.updated_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except WorkflowSetup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def workflow_setup_delete(pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = WorkflowSetup.objects.get(pk=pk,branch=branch_id)
        instance.delete()
           
        return success(f'Successfully deleted {instance} ')
    
    except WorkflowGroup.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


# ================ User Approval limits =======================

def user_approval_limit_list():
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        branch_id=request.user.branch

        instances = UserApprovalLimit.objects.filter(branch=branch_id)
        serializers=UserApprovalLimitSerializer(instances,many=True)
    
        return success(serializers.data)
    except UserApprovalLimit.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
 

def user_approval_limit_create(approval_limit_code,mode,value,limit_mode,limit_value,user):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = UserApprovalLimit.objects.create(
            approval_limit_code=approval_limit_code,
            mode=mode,
            branch=branch_id,
            value=value,
            limit_mode=limit_mode,
            limit_value=limit_value,
            user_id=user,
            created_by=request.user
        )
        return success(f'Successfully created {instance} ')
    
    except UserApprovalLimit.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
   

def user_approval_limit_update(pk,approval_limit_code,mode,value,limit_mode,limit_value,user):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = UserApprovalLimit.objects.get(pk=pk)
        instance.approval_limit_code=approval_limit_code
        instance.mode=mode
        instance.branch=branch_id
        instance.value=value
        instance.limit_mode=limit_mode
        instance.limit_value=limit_value
        instance.user_id=user
        instance.updated_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except UserApprovalLimit.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def user_approval_limit_delete(pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = UserApprovalLimit.objects.get(pk=pk,branch=branch_id)
        instance.delete()
           
        return success(f'Successfully deleted {instance} ')
    
    except UserApprovalLimit.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
 


# ----------------------- Workflow Mapping  ------------------------------

def workflow_model_list(pk=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        branch_id=request.user.branch

        if pk is not None:
            instances=ModelRegistration.objects.get(pk=pk,branch=branch_id)
            serializers=ModelRegistrationSerializer(instances)
        else:
            instances = ModelRegistration.objects.filter(branch=branch_id)
            serializers=ModelRegistrationSerializer(instances,many=True)
        
        return success(serializers.data)
    except ModelRegistration.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
 
def workflow_mapping_list(pk):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
                return error('Login required')
        branch_id=request.user.branch

        instances=WorkflowMapping.objects.filter(table_name=pk,branch=branch_id)
        serializers=WorkflowMappingSerializer(instances,many=True)
        return success(serializers.data)
    except WorkflowMapping.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def workflow_mapping_update(pk,model_id,self_authorized,same_user_authorized,send_to_authorize,workflow_authorize,workflow=None):
    try:
        print('data is comming',pk)
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        if workflow:
            workflow=WorkflowSetup.objects.get(pk=workflow,branch=branch_id)
        else:
            workflow=None
        instance = WorkflowMapping.objects.get(pk=pk)
        instance.table_name_id=model_id
        instance.branch=branch_id
        instance.self_authorized=self_authorized
        instance.same_user_authorized=same_user_authorized
        instance.send_to_authorized=send_to_authorize
        instance.workflow_authorize=workflow_authorize
        instance.workflow=workflow
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except WorkflowMapping.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")



#mani


def workflow_mapping(model_instance,self_authorized,same_user_authorized,branch_id,workflow_type):
    try:
        instance=WorkflowMapping.objects.create(
        table_name=model_instance,
        self_authorized=self_authorized,
        same_user_authorized=same_user_authorized,
        branch_id=branch_id,
        workflow_type=workflow_type
        )
        return success(f'{instance} Sucessfully Saved')

    except ModelRegistration.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

import json
# Load the function names from the configuration file
def load_models_from_config(config_path='config/model_config.json'):
    with open(config_path, 'r') as config_file:
        config = json.load(config_file)
        return config

# Example usage in a view:
def model_setup():
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch.id

        data = load_models_from_config()  # Load from the configuration file
         # Extract and save AppRegistration
        app_data = data.get('app_registration', {})
        app_name = app_data.get('app_name')
        
        if not app_name:
            raise ValueError("App name is required in app_registration data")
        
        app, created = AppRegistration.objects.get_or_create(app_name=app_name)
        
        # Extract and save ModelRegistrations
        model_data_list = data.get('model_registrations', [])
        model_instances = []
        
        for model_data in model_data_list:
            model_name = model_data.get('model_name')
            self_authorized = model_data.get('self_authorized', False)
            same_user_authorized = model_data.get('same_user_authorized', False)
      
            if model_name:
                if not ModelRegistration.objects.filter(app_name=app,model_name=model_name,branch_id=branch_id).exists():
                    model_instance = ModelRegistration.objects.create(
                        app_name=app,
                        model_name=model_name,
                        branch_id=branch_id
                    )
                    model_instances.append(model_instance)
                    create=workflow_mapping(model_instance,self_authorized,same_user_authorized,branch_id,workflow_type='create')

                    update= workflow_mapping(model_instance,self_authorized,same_user_authorized,branch_id,workflow_type='update')
                    
                    delete= workflow_mapping(model_instance,self_authorized,same_user_authorized,branch_id,workflow_type='delete')
                
                else:
                    # Log if the function already exists
                    print(f"Model '{model_name}' already exists.")
  
            else:
                raise ValueError("Model name is required in model_registrations data")

        return app, model_instances
    except Exception as e:
        return error(f"An error occurred: {e}")