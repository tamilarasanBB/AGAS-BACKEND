import inspect
import random
from .models import *
import json
import requests
from datetime import datetime
from mainapp import ms_crud as microservices
from user_management import service as service
from workflow import ms_crud as workflow
# from dms import ms_crud as dms
# from quality import ms_crud as quality
# from dms_w import ms_crud as dms_w
# from master import ms_crud  as master
# from contact import ms_crud as contact
import time
import logging

from appointment import ms_crud as appointment
from mrd import ms_crud as mrd
from insurance_claim import ms_crud as insurance_claim
from hr import ms_crud as hr
from medical_equipment import ms_crud as medical_equipment
from nephrology import ms_crud as nephrology
from diet import ms_crud as diet
from clinical_management import ms_crud as clinical_management
from blood_bank import ms_crud as blood_bank
from registration import ms_crud as registration
from registration import email_verification as email_verification
from doctor_accounting import ms_crud as doctor_accounting
from incident_management import ms_crud as incident_management
from master import ms_crud as master
from qms import ms_crud as qms
from laboratory import ms_crud as laboratory
from in_patient import ms_crud as in_patient
from ot import ms_crud as ot

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_module(module_name):
    try:
        obj = ModuleRegistration.objects.filter(module_name=module_name)
        if obj.exists():
            print(f"Module '{module_name}' already registered.")
            logger.info(f"Module '{module_name}' already registered.")
            return obj.last().id

        obj = ModuleRegistration.objects.create(module_name=module_name)
        print(f"Module '{module_name}' created with ID: {obj.id}")
        logger.info(f"Module '{module_name}' created with ID: {obj.id}")
        return obj.id
    except Exception as error:
        print(f"Error creating module {module_name}: {error}")
        logger.error(f"Error creating module {module_name}: {error}")
        return False

def ms_module_mapping(mservice_id, module_id):
    try:
        if MsToModuleMapping.objects.filter(mservice_id=mservice_id).exists():
            print(f"Microservice '{mservice_id}' is already mapped to a module.")
            logger.info(f"Microservice '{mservice_id}' is already mapped to a module.")
            return 'already registered'

        ms_reg_obj = MSRegistration.objects.get(mservice_id=mservice_id)
        obj = MsToModuleMapping.objects.create(
            mservice_id_id=mservice_id,
            module_id_id=module_id,
        )
        print(f"Microservice '{mservice_id}' mapped to module ID: {module_id}")
        logger.info(f"Microservice '{mservice_id}' mapped to module ID: {module_id}")
        return obj.id
    except Exception as error:
        print(f"Error mapping microservice {mservice_id} to module {module_id}: {error}")
        logger.error(f"Error mapping microservice {mservice_id} to module {module_id}: {error}")
        return False

def so_registration(register):
    try:
        description = register.formatted_mservice_name()
        service_data = {
            'ms_id': register.mservice_id,
            'serviceplan_id': None,
            'channel_id': None,
            'description': description,
        }

        service_json_data = json.dumps(service_data)
        service_api_url = 'http://127.0.0.1:9001/register-serviceplan/'
        headers = {'Content-Type': 'application/json'}

        service_response = requests.post(service_api_url, data=service_json_data, headers=headers)
        if service_response.status_code == 200:
            print("Service Request successful")
            logger.info("Service Request successful")
        else:
            print(f"Service Request failed with status code: {service_response.status_code}")
            print(f"Service Request failed with: {service_response.json()}")
            logger.error(f"Service Request failed with status code: {service_response.status_code}")
            logger.error(f"Service Request failed with: {service_response.json()}")
        
        return service_response
    except Exception as error:
        print(f"Error in service registration: {error}")
        logger.error(f"Error in service registration: {error}")
        return False

def registered_the_ms(mservice_name, arguments_list, required_parameter, optional_parameter, arguments=None):
    try:
        if MSRegistration.objects.filter(mservice_name=mservice_name).exists():
            data=MSRegistration.objects.filter(mservice_name=mservice_name).last()
            data.arguments_list=arguments_list
            data.required_parameter=required_parameter
            data.optional_parameter=optional_parameter
            data.arguments=arguments
            data.save()

            so_register = so_registration(data)

            print(f"Microservice '{mservice_name}' already registered.")
            logger.info(f"Microservice '{mservice_name}' already registered.")
            return 'already registered'

        today = datetime.now()
        MS_ID = 'MS' + str(today.day) + str(today.strftime('%m')) + str(random.randint(1111, 9999))

        register = MSRegistration.objects.create(
            mservice_id=MS_ID,
            mservice_name=mservice_name,
            arguments=arguments,
            arguments_list=arguments_list,
            required_parameter=required_parameter,
            optional_parameter=optional_parameter
        )

        so_register = so_registration(register)
        if not so_register:
            print(f"Service registration failed for microservice '{mservice_name}'")
            logger.error(f"Service registration failed for microservice '{mservice_name}'")
            return False
        
        print("Microservice '{mservice_name}' registered successfully.")
        logger.info(f"Microservice '{mservice_name}' registered successfully.")
        return register.mservice_id
    except Exception as error:
        print(f"Error registering microservice '{mservice_name}': {error}")
        logger.error(f"Error registering microservice '{mservice_name}': {error}")
        return False

def get_functions_with_parameters(module):
    functions_list = inspect.getmembers(module, inspect.isfunction)
    function_name_list = []
    function_all_parameter = []
    function_mandatory_parameter = []
    function_optional_parameter = []
    
    for name, func in functions_list:
        signature = inspect.signature(func)
        parameters = list(signature.parameters.keys())
        parameters_values = list(signature.parameters.values())

        function_name_list.append(name)
        function_all_parameter.append(parameters)
        function_mandatory_parameter.append([param for param in parameters if parameters_values[parameters.index(param)].default == inspect.Parameter.empty])
        function_optional_parameter.append([param for param in parameters if parameters_values[parameters.index(param)].default != inspect.Parameter.empty])

    return function_name_list, function_all_parameter, function_mandatory_parameter, function_optional_parameter

# service list
module_lists = [microservices, service, workflow]
app_module_list=[appointment,mrd,insurance_claim,hr,medical_equipment,nephrology,diet,clinical_management,blood_bank,registration,email_verification,doctor_accounting,incident_management,master,qms,laboratory,in_patient,ot]
modules_app_list=""
all_module_list = [module_lists, app_module_list,modules_app_list]

# Register microservices for all modules
for module_list in all_module_list:
    for module in module_list:
        module_name = module.__name__
        get_resp = create_module(module_name)
        
        if not get_resp:
            print(f"Failed to create or find module '{module_name}'")
            logger.error(f"Failed to create or find module '{module_name}'")
            continue

        function_name_list, function_all_parameter, function_mandatory_parameter, function_optional_parameter = get_functions_with_parameters(module)
        for function_name, function_all_parameter, function_mandatory_parameter, function_optional_parameter in zip(function_name_list, function_all_parameter, function_mandatory_parameter, function_optional_parameter):
            resp = registered_the_ms(function_name, function_all_parameter, function_mandatory_parameter, function_optional_parameter, arguments=None)
            if resp == 'already registered':
                print(f"Microservice '{function_name}' already registered.")
                logger.info(f"Microservice '{function_name}' already registered.")
                continue

            # Map the registered microservice to module
            get_mmm_resp = ms_module_mapping(resp, get_resp)
            print(f"Mapping result for microservice '{function_name}': {get_mmm_resp}")
            logger.info(f"Mapping result for microservice '{function_name}': {get_mmm_resp}")
            
            # Introduce a time gap to avoid overwhelming the system

            # time.sleep(1)

print("Process completed.")
logger.info("Process completed.")

