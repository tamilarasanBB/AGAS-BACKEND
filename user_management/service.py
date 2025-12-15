import json
from django.core.exceptions import ValidationError
from django.apps import apps
from mainapp.serializers import AuthorizeRequestSerializer
from mainapp.views import save_app_and_models
from .models import *
from .serializers import *
from mainapp.middleware import get_current_request
from mainapp.scripts import *
from django.contrib.auth.hashers import make_password
import os

    
def get_user(id=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        if id is not None:
            record=User.objects.get(pk=id,branch=branch_id)
            serializers=UserSerializer(record)
            return success(serializers.data)
        else:
            instance = User.objects.filter(is_active=True,is_superuser=False,branch=branch_id)
            serializers=UserSerializer(instance,many=True)
            return success(serializers.data)
    
    except User.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def user_registration(first_name, last_name,address, email, phone_number, password,roles,maker,checker,is_admin,dob=None,gender=None,profile_image=None,):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        instance = User.objects.create(
            # company=company,
            branch=branch_id,
            first_name=first_name,
            last_name=last_name,
            address=address,
            is_admin=is_admin,
            dob=dob,
            gender=gender,
            profile_image=profile_image,
            email=email,
            phone_number=phone_number,
            password=make_password(password),
            roles_id=roles,
            maker=maker,
            checker=checker
        )
        return success(f'Successfully created {instance} ')
    
    except User.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def user_edit(id ,first_name, last_name,address, email, phone_number, password,roles,maker,checker,is_admin,dob=None,gender=None,profile_image=None,):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
    
        instance = User.objects.get(pk=id)
        instance.first_name=first_name
        instance.last_name=last_name
        instance.address=address
        instance.is_admin=is_admin
        # instance.company=company
        instance.branch=branch_id
        instance.dob=dob
        instance.gender=gender
        instance.profile_image=profile_image
        instance.email=email
        instance.phone_number=phone_number
        instance.password=make_password(password)
        instance.roles_id=roles
        instance.maker=maker
        instance.checker=checker
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except User.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    
    
def user_delete(id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = User.objects.get(pk=id,branch=branch_id)
        instance.is_active=False
        instance.save()
           
        return success(f'Successfully deleted {instance} ')
    
    except User.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")


def get_user_record():
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        
        user_record = User.objects.filter(~Q(pk=request.user.pk),branch=branch_id)
        serializers=UserSerializer(user_record,many=True).data
        return success(serializers)

    except Exception as e:
        # Return an error response with the exception message
        return error(f"An error occurred: {e}")


def role_list(id=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        
        if id is not None:
            record=Role.objects.get(pk=id,branch=branch_id)
            serializers=RoleSerializer(record).data
            return success(serializers)
        else:
            record=Role.objects.filter(branch=branch_id)
            serializers=RoleSerializer(record,many=True).data
            return success(serializers)
    
    except Role.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def role_create(name, description):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = Role.objects.create(
            branch=branch_id,
            name=name,
            description=description,
            created_by=request.user
        )
        return success(f'Successfully created {instance} ')
    
    except Role.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def role_edit(id,name, description):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = Role.objects.get(pk=id,branch=branch_id)
        instance.branch=branch_id
        instance.name=name
        instance.description=description
        instance.update_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except Role.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def role_delete(id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch

        instance = Role.objects.get(pk=id,branch=branch_id)
        instance.delete()           
        return success(f'Successfully deleted {instance} ')
    
    except Role.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def get_user_permission(id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        role_obj = Role.objects.get(pk=id,branch=branch_id)
        permission_records = role_obj.permissions.all()
        serializers=FunctionSerializer(permission_records,many=True).data
        return success(serializers)

    except Exception as e:
        return error(f"An error occurred: {e}")


def function_all():
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        permission_records=Function.objects.all()
        serializers=FunctionSerializer(permission_records,many=True).data
        return success(serializers)

    except Exception as e:
        return error(f"An error occurred: {e}")


def update_user_permission(id,permission):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        
        role_obj = Role.objects.get(pk=id,branch=branch_id)
        role_obj.permissions.set(permission)
        role_obj.save()
        return success('success')

    except Exception as e:
        return error(f"An error occurred: {e}")


def logout():
    request = get_current_request()
    if not request.user.is_authenticated:
        return error('Login required')
    return success('logout successfully')


# Load the function names from the configuration file
def load_function_names_from_config(config_path='config/function_config.json'):
    with open(config_path, 'r') as config_file:
        config = json.load(config_file)
        return config.get('functions', [])

# Example usage in a view:
def function_setup(request):
    print('===function setup==')
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        branch_id=request.user.branch
        print('===branch_id===',branch_id)
        user = request.user  # Use the currently logged-in user
        print('=====user==',user)
        function_names = load_function_names_from_config()  # Load from the configuration file
        print('function name',function_names)
        records_list = []
        print('data is comming')
        for function_name in function_names:
            # Check if the function already exists
            if not Function.objects.filter(function_name=function_name).exists():
                # Create a new function
                function = Function.objects.create(
                    branch=branch_id,
                    function_name=function_name,
                    description=None,  # You can modify this to add descriptions if needed
                    created_by=user
                )
                # Assign a unique ID to the function
                function.function_id = simple_unique_id_generation("FUN", function.id)
                function.save()  # Save only if it's a new record
                records_list.append(function.function_name)
            else:
                # Log if the function already exists
                print(f"Function '{function_name}' already exists.")

    except Exception as e:
        return error(f"An error occurred: {e}")
    
#=====================Multi Tenent MS=======================


def view_company(id=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        if id is not None:
            record=Company.objects.get(pk=id)
            serializers=CompanySerializer(record).data
            return success(serializers)
        else:
            record=Company.objects.all()
            serializers=CompanySerializer(record,many=True).data
            print("################################", serializers)
            return success(serializers)
    
    except Company.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def create_company(name, address,contact_number,email,country,state,city,incorporation_number,number_of_branches,number_of_staffs,amount_rounded_to,local_currency,website=None,end_of_financial_year=None,end_of_month_date=None,company_api_id=None,company_logo=None):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        instance = Company.objects.create(
            name=name,
            address=address,
            contact_number=contact_number,
            email=email,
            local_currency=local_currency,
            country=country,
            state=state,
            city=city,
            incorporation_number=incorporation_number,
            number_of_branches=number_of_branches,
            number_of_staffs=number_of_staffs,
            amount_rounded_to=amount_rounded_to,
            website=website,
            end_of_financial_year=end_of_financial_year,
            end_of_month_date=end_of_month_date,
            company_api_id=company_api_id,
            company_logo=company_logo,
            created_by=request.user
        )
        #create_entity(entity_name=name,entity_type="loan")
        print("#######################", instance)

        return success(f'Successfully created {instance} ')
    
    except Company.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def update_company(id,name,address,contact_number,email,country,state,city,incorporation_number,number_of_branches,number_of_staffs,amount_rounded_to,local_currency,website=None,end_of_financial_year=None,end_of_month_date=None,company_api_id=None,company_logo=None):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        instance = Company.objects.get(pk=id)
        instance.name=name
        instance.address=address
        instance.contact_number=contact_number
        instance.email=email
        instance.local_currency=local_currency
        instance.country=country
        instance.state=state
        instance.city=city
        instance.incorporation_number=incorporation_number
        instance.number_of_branches=number_of_branches
        instance.number_of_staffs=number_of_staffs
        instance.amount_rounded_to=amount_rounded_to
        instance.website=website
        instance.end_of_financial_year=end_of_financial_year
        instance.end_of_month_date=end_of_month_date
        instance.company_api_id=company_api_id
        instance.company_logo=company_logo
        instance.update_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except Company.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def delete_company(id):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        instance = Company.objects.get(pk=id)
        instance.delete()           
        return success(f'Successfully deleted {instance} ')
    
    except Company.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def get_branch_list(branch_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        record=Branch.objects.get(id=branch_id)
        company_id=record.company

        branch_data=Branch.objects.filter(company_id=company_id)
        serializers=BranchSerializer(branch_data,many=True).data
        return success(serializers)
    except Branch.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def get_branch(company_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        record=Branch.objects.filter(company_id=company_id)
        print('--------------',record)
        serializers=BranchSerializer(record,many=True).data
        return success(serializers)

    except Branch.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def view_branch(id=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        if id is not None:
            record=Branch.objects.get(pk=id)
            serializers=BranchSerializer(record).data
            return success(serializers)
        else:
            record=Branch.objects.all()
            serializers=BranchSerializer(record,many=True).data
            return success(serializers)
    
    except Branch.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

def create_branch(company_id,name, address,phone_number,manager_name,country,state,city,description,local_currency,branch_api_id=None,multiple_visit=None,email_otp_verification=None,lab_report_send_email=None):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        instance = Branch.objects.create(
            company_id=company_id,
            name=name,
            address=address,
            phone_number=phone_number,
            manager_name=manager_name,
            country=country,
            state=state,
            city=city,
            description=description,
            local_currency=local_currency,
            branch_api_id=branch_api_id,
            multiple_visit=multiple_visit,
            email_otp_verification=email_otp_verification,
            lab_report_send_email=lab_report_send_email,
            created_by=request.user
        )

        #=================Model Registrations=======

        config_path = os.path.join(os.path.dirname(__file__), '../config/model_config.json')

        with open(config_path, 'r') as config_file:
            config = json.load(config_file)
            app, model_instances = save_app_and_models(config,instance.pk)

        return success(f'Successfully created {instance} and model register')
    
    except Branch.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def update_branch(id,company_id,name, address,phone_number,manager_name,country,state,city,description,local_currency,branch_api_id=None):

    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        instance = Branch.objects.get(pk=id)
        instance.company_id=company_id
        instance.name=name
        instance.address=address
        instance.phone_number=phone_number
        instance.manager_name=manager_name
        instance.country=country
        instance.state=state
        instance.city=city
        instance.description=description
        instance.branch_api_id=branch_api_id
        instance.local_currency=local_currency
        instance.update_by=request.user
        instance.save()
        return success(f'Successfully Updated {instance} ')
    
    except Branch.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")
    

def delete_branch(id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        instance = Branch.objects.get(pk=id)
        instance.delete()           
        return success(f'Successfully deleted {instance} ')
    
    except Branch.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

#=======================Change Password=======================

def check_password(old_password):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        if not check_password(old_password, request.user.password):
            return False
        else:
            return True

    except Exception as e:
        return error(f"An error occurred: {e}")


def change_password(new_password1):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')

        changed=request.user.set_password(make_password(new_password1))
        return success('Password successfully changed')

    except Exception as e:
        return error(f"An error occurred: {e}")
    
def update_user_branch(branch_id):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        changed=User.objects.get(id=request.user.id)
        changed.branch_id=branch_id
        changed.save()
        return success('Branch successfully changed')

    except User.DoesNotExist:
        return error('Instance does not exist')



#===============Notification MS===================


def view_notification(id=None):
    try:
        request = get_current_request()
        if not request.user.is_authenticated:
            return error('Login required')
        
        branch_id=request.user.branch.id

        if id is not None:
            record=AuthorizeRequest.objects.get(pk=id,branch_id=branch_id)
            serializers=AuthorizeRequestSerializer(record).data
            return success(serializers)
        else:
            record=AuthorizeRequest.objects.filter(is_authorized=False,approval_user=request.user,branch_id=branch_id)
            serializers=AuthorizeRequestSerializer(record,many=True).data
            return success(serializers)
        
    except AuthorizeRequest.DoesNotExist:
        return error('Instance does not exist')
    except Exception as e:
        return error(f"An error occurred: {e}")

# def view_notification(id=None):
#     try:
#         request = get_current_request()
#         if not request.user.is_authenticated:
#             return error('Login required')
        
#         if id is not None:
#             record=AuthorizeRequest.objects.get(pk=id)
#             serializers=AuthorizeRequestSerializer(record).data
#             return success(serializers)
#         else:
#             record=AuthorizeRequest.objects.filter(is_authorized=False,approval_user=request.user)
#             serializers=AuthorizeRequestSerializer(record,many=True).data
#             return success(serializers)
    
#     except Branch.DoesNotExist:
#         return error('Instance does not exist')
#     except Exception as e:
#         return error(f"An error occurred: {e}")