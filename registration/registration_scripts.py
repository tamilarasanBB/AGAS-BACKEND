

import barcode
from barcode.writer import ImageWriter
from io import BytesIO
from django.core.files.base import ContentFile
from django.core.exceptions import ValidationError
from django.utils.timezone import now
from registration.models import *  # Import your model
from mainapp.middleware import get_current_request
from mainapp.scripts import *
from django.core.files.base import File
from user_management.models import EmailSetting
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
from mainapp.emails import generate_otp
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.conf import settings
from django.utils import timezone


def generate_patient_barcode(uhid):
    """
    Creates a PatientBarCode instance with a generated barcode.
    
    Args:
        uhid: Unique patient identifier.

    Returns:
        dict: Success or error message. 
    """
    try:
        # Generate a unique barcode string
        generated_code = generate_random_id('ABC')
        
        # Generate barcode image using Code128 format
        COD128 = barcode.get_barcode_class('code128')
        rv = BytesIO()  # Create an in-memory buffer

        barcode_generator = COD128(str(uhid.uhid), writer=ImageWriter())  # Generate barcode using UHID
        barcode_generator.write(rv)  # Write the barcode image to BytesIO buffer
        
        # Save barcode image to model
        barcode_filename = f'pat_regd_barcodes/{uhid.uhid}.png'  # Filename for storage
        # Create and save barcode instance
        barcode_instance = PatientBarCodeLive(
            code=generated_code,
            branch=uhid.branch,  # Assuming UHID has a related Branch
            uhid=uhid,
        )

        barcode_instance.barcode.save(barcode_filename, File(rv), save=True)  # Save image to ImageField
        print(f'Successfully created barcode for UHID {uhid.uhid}')
        return success(f'Successfully created barcode for UHID {uhid.uhid}')

    except ValidationError as e:
        return error(f"Validation Error: {e}")
    except Exception as e:
        return error(f"An error occurred: {e}")
    
# pat_records=PatientsRegistrationsAllInOneLive.objects.filter(uhid='UHID2502030001')
# print('UHID2502030001================',pat_records.uhid)
# print('pat_records=================================>,',pat_records)
# print(generate_patient_barcode(pat_records))

def send_otp_patient_redg(list_mail, model_names, otp_code=None, subject=None, message=None, attachment=None):
    subject = "OTP Verification for Patient Registration"
    message = f"""
    Dear User,

    Your One-Time Password (OTP) for registration is: {otp_code}

    Please enter this OTP to complete your registration. 

    This OTP is valid for 10 minutes.

    Thank you,
    [BHARATBRANDS PVT. LTD.]
    """
    sender = EmailSetting.objects.get(model_name=model_names)
    smtp_server = sender.email_host
    smtp_port = sender.email_port
    auth_user = sender.gmail
    auth_password = sender.password

    try:
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.ehlo()
        server.starttls()
        server.login(auth_user, auth_password)

        for to_email in list_mail:
            msg = MIMEMultipart()
            msg['From'] = sender.gmail
            msg['To'] = to_email
            msg['Subject'] = subject

            msg.attach(MIMEText(message, 'plain'))

            if attachment:
                for file in attachment:
                    attached_file = MIMEApplication(file.read(), _subtype="pdf")
                    attached_file.add_header('content-disposition', 'attachment', filename=file.name)
                    msg.attach(attached_file)

            text = msg.as_string()
            server.sendmail(sender.gmail, to_email, text)

        server.quit()
        print("Email sent successfully!")

    except Exception as e:
        print("Error sending email:", str(e))
        
def update_patient_otp(code, email):
    """Generate OTP and update the patient record."""
    try:
        patient = PatientsRegistrationsAllInOneLive.objects.get(code=code,email=email)
        patient.email_otp = generate_otp()
        patient.otp_created_at = now()
        patient.save()
        return patient.email_otp
    except PatientsRegistrationsAllInOneLive.DoesNotExist:
        return None


def is_otp_valid(code, email, entered_otp):
    """Check if the provided OTP is valid and return status."""
    try:
        patient = PatientsRegistrationsAllInOneLive.objects.get(code=code, email=email)

        if not patient.email_otp or not patient.otp_created_at:
            return error("OTP not generated or missing")

        time_elapsed = (timezone.now() - patient.otp_created_at).seconds
        if time_elapsed > 300:
            return error("OTP expired")

        if patient.email_otp == entered_otp:
            return success("OTP is valid")
        else:
            return error("Incorrect OTP")

    except PatientsRegistrationsAllInOneLive.DoesNotExist:
        return error("No matching record found")
    
def to_update_payment_opdbilling(code, paid_amount, outstanding_amount, payment_status,bill_status=None):
    """Update payment details for an OPD billing record."""
    try:
        # Fetch the record by code
        patient = OpdBillingMainLive.objects.get(code=code)
        # print('all_data validated 11111111 ==============================>,',patient.paid_amount,patient.outstanding_amount,patient.payment_status)

        # Update fields
        patient.paid_amount = paid_amount
        patient.outstanding_amount = outstanding_amount
        patient.payment_status = payment_status
        patient.bill_status = bill_status
        patient.save()
        # print('all_data validated 22222222 ==============================>,',patient.paid_amount,patient.outstanding_amount,patient.payment_status)
        return success("Payment details updated successfully.")

    except ObjectDoesNotExist:
        # If record does not exist, return an error
        return error("No matching record found")
