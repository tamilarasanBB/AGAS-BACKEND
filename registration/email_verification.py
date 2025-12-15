from .models import PatientsRegistrationsAllInOneLive
from django.utils.timezone import now
from django.http import JsonResponse
from .registration_scripts import is_otp_valid, update_patient_otp, send_otp_patient_redg
from mainapp.scripts import *

def verify_otp(code, email, otp):
    try:
        if not email:
            return error({"error": "Email is required"})
        
        otp_status=is_otp_valid(code, email, otp)
        if otp_status['status_code'] == 0:
            updated_rows = PatientsRegistrationsAllInOneLive.objects.filter(code=code, email=email, email_otp=otp).update(email_otp_verification_status=True)
            
            if updated_rows > 0:
                return success("OTP verified successfully")
            else:
                return error("No matching record found, OTP wrong.....")
        else:
            otp_status_message=otp_status['data']
            return error(f"Invalid or expired OTP {otp_status_message}")

    except Exception as e:
        return error(f"An error occurred: {str(e)}")


def resend_otp(code, email=None):
    if not email:
        return error("Email is required")

    try:
        patient = PatientsRegistrationsAllInOneLive.objects.get(code=code, email=email)

        # Prevent frequent OTP requests (within 60 seconds)
        if patient.otp_created_at and (now() - patient.otp_created_at).seconds < 60:
            return success("Please wait before requesting a new OTP")

        # Generate and update new OTP
        otp_code = update_patient_otp(code, email)

        if not otp_code:
            return error("Failed to generate OTP")

        # Send OTP via email
        # subject = "Your OTP for Verification"
        # message = f"Your OTP is {otp_code}. It is valid for 5 minutes."
        model_names = "PatientsRegistrationsAllInOne"

        send_otp_patient_redg([email], model_names, otp_code)

        return success("OTP resent successfully")

    except PatientsRegistrationsAllInOneLive.DoesNotExist:
        return error("Patient record not found")
    
    except Exception as e:
        return error(f"An error occurred: {str(e)}")