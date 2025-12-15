from django.core.exceptions import ValidationError
from master.models import *
from mainapp.scripts import *

def validate_even(value):
    if value == 100:
        raise ValidationError('The value must be an even number.')


def validate_fee(value):
    if value == 100:
        raise ValidationError('The value must be an even number.')

def validate_services_charge_details(service_code, rate=None, qty=None, total_amount=None, discount=None, net_amount=None):
    """
    Validate service charges before saving data in OPD temp and sub tables.

    Parameters:
    - service_id (int): The ID of the service.
    - service_category_id (int): The ID of the service category.
    - service_sub_category_id (int): The ID of the service sub-category.
    - rate (float): The rate of the service.
    - unit (int): The unit of the service.
    - total_amount (float): The total amount of the service.
    - discount (float): The discount applied to the service.
    - net_amount (float): The net amount of the service after discount.

    Returns:
    - str: A success message if the validation is successful.
    - str: A failure message if the service details  are not valid or if an unexpected exception occurs.
    """
    from master.models import ServiceChargeMasterLive  # Import inside the function

    try:
        get_service_details = ServiceChargeMasterLive.objects.filter(code=service_code)
        if not get_service_details.exists():
            return error(f'Data with {service_code} does not exist')
        get_service_details = get_service_details.last()
        get_service_rate = get_service_details.service_charge
        get_service_total_amt = get_service_rate * qty
        get_service_net_amt = get_service_total_amt - discount
        if get_service_rate != rate:
            return error(f'Service rate is not valid.')
        if get_service_total_amt != total_amount:
            return error(f'Service total amount is not valid.')
        if get_service_net_amt != net_amount:
            return error(f'Service net amount is not valid.')
        return success('Data Validated successfully')
    except Exception as e:
        return error(str(f"An error occurred: {e}"))
    
def calculate_discount_and_qty(rate,qty,discount):
    """
    Calculate gross amount and net amount based on rate, quantity, and discount.

    Parameters:
    - rate (float): The rate of the item.
    - qty (int): The quantity of the item.
    - discount (float): The discount applied to the item.

    Returns:
    - tuple: A tuple containing the gross amount and net amount calculated based on the given rate, quantity, and discount.
    """
    try:
        gross_amount=rate*qty
        net_amount=gross_amount-discount
        return gross_amount,net_amount
    except Exception as e:
        return str(e)

def get_service_details(service_code):
    """
    Fetch service details from ServiceChargeMasterLive.

    Parameters:
    - service_code (str): The code of the service.

    Returns:
    - dict: {'status': 'success', 'service_details': service_details}
    - dict: {'status': 'error', 'message': 'Error message'} if service not found.
    """
    from master.models import ServiceChargeMasterLive  # Import inside function

    service_details = ServiceChargeMasterLive.objects.filter(code=service_code).first()

    if not service_details:
        return error(f"No service found with code: {service_code}")

    return success(service_details)

def get_service_details_safe(service_code):
    """
    Fetches service details safely and handles errors.

    Parameters:
    - service_code (str): The service code to fetch details for.

    Returns:
    - dict: Service details if successful, else an error dictionary.
    """
    try:
        service_response = get_service_details(service_code)
        if service_response["status_code"] == 1:
            return error(service_response.get("data"))
        return success(service_response["data"])
    except Exception as e:
        return error(f"Failed to fetch service details: {str(e)}")


def extract_service_attributes(service_details):
    """
    Extracts and normalizes service category, sub-category, and type.

    Parameters:
    - service_details (object): The service details object.

    Returns:
    - tuple: (service_category, service_sub_category, service_type)
    """
    try:
        service_category = getattr(service_details.service_service.service_category, "service_category", 
                                   str(service_details.service_service.service_category))
        service_sub_category = getattr(service_details.service_service.service_sub_category, "service_sub_category", 
                                       str(service_details.service_service.service_sub_category))
        service_type = getattr(service_details.service_service.service_type, "service_type", 
                               str(service_details.service_service.service_type))

        return service_category.strip().lower(), service_sub_category.strip().lower(), service_type.strip().lower()
    except Exception as e:
        raise ValueError(f"Error extracting service attributes: {str(e)}")


def check_lab_test_existence(service_code):
    """
    Checks if a corresponding lab test exists in ServiceTestLive.

    Parameters:
    - service_code (str): The service code.

    Returns:
    - bool: True if lab test exists, False otherwise.
    """
    from master.models import ServiceTestLive  # Import inside function
    return ServiceTestLive.objects.filter(test_name_id=service_code).exists()


def check_lab_test_existence_in_package(service_code):
    """
    Checks if a corresponding lab test exists in OpdPackageServiceLive and collects validation messages.

    Parameters:
    - service_code (str): The service code.

    Returns:
    - dict: Success or error response.
    - list: List of all validation messages.
    """
    from master.models import OpdPackageServiceLive  # Import inside function

    messages = []  # List to store messages

    opd_package_details = OpdPackageServiceLive.objects.filter(package_name_id=service_code)
    # print('opd_package_details===========================>', opd_package_details)

    if not opd_package_details.exists():
        return error(f"No OPD package found for service code: {service_code}"), messages

    for package in opd_package_details:
        package_service_code = package.service_name.code  # Fetching service code
        # print('package_service_code =======================>', package_service_code)

        validation_result = validate_lab_service(
            str(package.service_name.service_category).lower(),
            str(package.service_name.service_sub_category).lower(),
            str(package.service_name.service_type).lower(),
            package_service_code
        )     

        # Append service code along with message in a structured format
        messages.append(validation_result)
        # Append validation message to list
        # messages.append(validation_result["data"])
        if validation_result.get("status_code") == 1:
            return error(f"Lab test for package service {package_service_code} is not defined with valid ranges."), messages
    print('messages 10 101010101010===================================>,',messages)

    return success("All services in the package are valid."), messages

def validate_services_test_details(service_code):
    """
    Validates whether a service belongs to Investigation -> Lab Investigation
    and checks for its corresponding entry in ServiceTestLive.
    """
    try:
        if not service_code:
            return error("Service code is required")

        service_response = get_service_details_safe(service_code)
        if service_response["status_code"] == 1:
            return service_response

        service_details = service_response["data"]
        service_category, service_sub_category, service_type = extract_service_attributes(service_details)

        print(f"Service Details -> Category: {service_category}, Sub-Category: {service_sub_category}, Type: {service_type}")

        result_of_validation=validate_lab_service(service_category, service_sub_category, service_type, service_details.service_service.code)
        return result_of_validation
    except Exception as e:
        return error(f"An error occurred: {str(e)}")
def validate_lab_service(service_category, service_sub_category, service_type, service_code):
    """
    Validates a service based on category, sub-category, and service type.

    Args:
        service_category (str): The category of the service.
        service_sub_category (str): The sub-category of the service.
        service_type (str): The type of the service.
        service_code (str): The service code to check.

    Returns:
        dict: Success or error message.
    """
    package_data = []  # List to store valid service messages

    try:
        # Investigation -> Lab Investigation Validation
        if service_category.lower() == "investigation" and service_sub_category.lower() == "lab investigation":
            if service_type.lower() == "service":
                if not check_lab_test_existence(service_code):
                    return error(f"Lab test for service {service_code} is not defined with valid ranges. Please define the ranges and try again.")
                return success([{"service_code": service_code, "message": "Service is valid for LabPending"}])
            elif service_type.lower() == "profile":
                return success([{"service_code": service_code, "message": "Service is valid for LabPending"}])

        # Package -> Packages Validation
        if service_category.lower() == "package" and service_sub_category.lower() == "packages":
            if service_type.lower() == "opd_package":
                # Unpacking tuple from function response
                validation_response, messages = check_lab_test_existence_in_package(service_code)

                print('messages============================>', messages)
                print('validation_response============================>', validation_response)

                # Flatten messages by extracting the "data" from each dictionary in the list
                for message in messages:
                    if isinstance(message, dict) and "data" in message and isinstance(message["data"], list):
                        package_data.extend(message["data"])

                if package_data:
                    print('package_data=== LISTTTTTTT============>', package_data)
                    return success(package_data)  # Return list of valid messages

                return validation_response  # Return response if no valid messages found

        # If the service is NOT a package, include the service code in the response
        if service_type.lower() != "opd_package":
            return success([{"service_code": service_code, "message": "Service does not require lab validation"}])

        return success(["Service does not require lab validation"])

    except Exception as e:
        return error(f"An unexpected error occurred: {str(e)}")


