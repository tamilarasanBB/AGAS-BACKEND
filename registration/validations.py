from django.core.exceptions import ValidationError
from .models import *
from mainapp.scripts import *
def validate_even(value):
    if value == 100:
        raise ValidationError('The value must be an even number.')


def validate_fee(value):
    if value == 100:
        raise ValidationError('The value must be an even number.')
    
def patients_visit_details(uhid, visit_id):
    """
    Retrieve patient visit details based on UHID and Visit ID.

    Parameters:
    - uhid (str): Unique Health Identification Number of the patient.
    - visit_id (str): Unique visit identifier.

    Returns:
    - dict: Success response with patient visit details if found.
    - bool: False if no matching record is found.
    """
    try:
        from .models import PatientVisitMainsLive

        # Fetch the first matching record
        pat_visit_data = PatientVisitMainsLive.objects.filter(code=visit_id).first()
        # Return data if found, otherwise return False
        return success(pat_visit_data) if pat_visit_data else False
    except Exception as e:
        return error(f"An error occurred while fetching patient visit details: {str(e)}")
    
    
def opd_temp_bill_details(uhid, visit_no):
    """
    Retrieve patient visit details based on UHID and Visit ID.

    Parameters:
    - uhid (str): Unique Health Identification Number of the patient.
    - visit_id (str): Unique visit identifier.

    Returns:
    - str: Temporary Bill Number if found.
    - bool: False if no matching record is found.
    """
    try:
        from .models import OpdBillingTemperLive, OpdBillingTemperTemp

        # Fetch the first matching record with the same UHID and visit ID
        opd_temp_data = OpdBillingTemperLive.objects.filter(uhid=uhid, visit_no=visit_no).last()

        if opd_temp_data and opd_temp_data.temp_bill_no:
            return opd_temp_data.temp_bill_no
        
        return False  # If no record or temp_bill_no is empty

    except Exception as e:
        return error(f"An error occurred while fetching patient visit details: {str(e)}")



