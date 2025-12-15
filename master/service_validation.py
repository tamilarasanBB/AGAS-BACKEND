from master.models import *
from mainapp.scripts import *   
    
    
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

        # Append validation message to list
        messages.append(validation_result["data"])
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
    try:
        # Investigation -> Lab Investigation Validation
        if service_category.lower() == "investigation" and service_sub_category.lower() == "lab investigation":
            if service_type.lower() == "service":
                if not check_lab_test_existence(service_code):
                    return error(f"Lab test for service {service_code} is not defined with valid ranges. Please define the ranges and try again.")
                return success("Service is valid for LabPending")
            elif service_type.lower() == "profile":
                return success("Service is valid for LabPending")
        
        # Package -> Packages Validation
        if service_category.lower() == "package" and service_sub_category.lower() == "packages":
            if service_type.lower() == "opd_package":
                # print(f"Validating OPD Package: {service_type}")
                checking_lab_services_in_opd_package=check_lab_test_existence_in_package(service_code)
                # print('checking_lab_services_in_opd_package= 5555555555555 =================>,',checking_lab_services_in_opd_package)
                if checking_lab_services_in_opd_package == "Service is valid for LabPending":
                    print('checking_lab_services_in_opd_package= 6666666666666 =================>,',checking_lab_services_in_opd_package)
                    return success(checking_lab_services_in_opd_package)
        return success("Service does not require lab validation")

    except Exception as e:
        return error(f"An error occurred: {str(e)}")
