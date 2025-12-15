from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class BookedAppointments(models.Model):
    PATIENT_STATUS_CHOICES = [
        ('offline', 'Offline'),
        ('online', 'Online'),
    ]
    PATIENT_TYPE_CHOICES = [('offline', 'Offline'),('online', 'Online'),]
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    admin = models.CharField(max_length=200,blank=True, null=True ,)
    patient_id = models.CharField(max_length=200,null=True,blank=True)
    patient_uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
    first_name = models.CharField(max_length=200,)
    middle_name = models.CharField(max_length=200,null=True,blank=True)
    last_name = models.CharField(max_length=200,null=True,blank=True)
    patient_gender = models.CharField(max_length=200,blank=True,null=True)
    patient_appointment_date = models.DateField(null=True,blank=True)
    patient_appointment_id = models.CharField(max_length=200,null=True,blank=True)
    patient_age = models.IntegerField(blank=True,null=True)
    patient_mobile_number = models.IntegerField(null=True,blank=True)
    patient_email_id = models.EmailField(null=True,blank=True)
    # Add patient type (offline/online)
    payment_type = models.CharField(max_length=10,choices=PATIENT_TYPE_CHOICES,default='offline',null=True,blank=True)
    patient_status = models.CharField(max_length=10,choices=PATIENT_STATUS_CHOICES,default='offline',null=True,blank=True)
    patient_schedule_date_and_time = models.CharField(max_length=200,null=True,blank=True)
    patient_scheduled_id = models.CharField(max_length=200,null=True,blank=True)
    patient_payment_mode = models.CharField(max_length=200,blank=True,null=True)
    doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_name')
    slot_booking = models.ForeignKey('master.DoctorSlotTableLive',on_delete=models.CASCADE,related_name='%(class)s_slot_booking',null=True,blank=True)
    class Meta:
        abstract = True
            
class BookedAppointmentsLive(BookedAppointments):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	patient_id = models.IntegerField(unique=False ,null=True,blank=True)

	def __str__(self):
		return self.code


class BookedAppointmentsTemp(BookedAppointments):
    code = models.CharField(max_length=50, primary_key=True)
    STATUS = (
        ('unauthorized', 'Un Authorized'),
        ('unauthorized_sent', 'Un Authorized Send'),
        ('unauthorized_return', 'Un Authorized Return'),
    )
    WORKFLOW_TYPE = (
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete')
    )
    temp_status = models.CharField(max_length=20, choices=STATUS, default='unauthorized')
    temp_notes = models.TextField(blank=True, null=True)
    temp_record_type=models.CharField(max_length=20, choices=WORKFLOW_TYPE)

    def __str__(self):
        return self.code


class BookedAppointmentsHistory(BookedAppointments):
    """
    unauthorized : Un Authorized me record is not moved for authorization.
    unauthorized_return : Un Authorized Return means record moved for authorization, but it is not authorized due to some
                           Reason , that reason will capture into notes fields.
    """
    history_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    history_version = models.PositiveIntegerField()
    is_deactivate = models.BooleanField(default=False)

    # add if any extra fields needed

    def __str__(self):
        return self.history_custom_record_id



class BookedAppointmentsAudit(BookedAppointments):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BookedAppointments_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BookedAppointments_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AppointmentPrescription(models.Model):
	code = models.CharField(max_length=50,blank=True, null=True)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	prescrib_id = models.CharField(max_length=20,unique=False ,blank=True, null=True)
	appoint_id = models.ForeignKey('appointment.BookedAppointmentsLive', on_delete=models.CASCADE, related_name='%(class)s_appoint_id',blank=True, null=True)
	datetime = models.DateTimeField(auto_now_add=True,blank=True, null=True)
	arrival = models.DateTimeField(blank=True, null=True)
	examination = models.TimeField(blank=True, null=True)
	completion = models.TimeField(blank=True, null=True)
	condition_arrival = models.JSONField(blank=True, null=True)
	examination_general = models.JSONField(blank=True, null=True)
	examination_systemic = models.JSONField(blank=True, null=True)
	pallor_condition = models.JSONField(blank=True, null=True)
	chief_complaints = models.JSONField(blank=True, null=True)
	drug_allergy = models.CharField(max_length=100,blank=True, null=True)
	working_diagnosis = models.JSONField(blank=True, null=True)
	treatment_given = models.JSONField(blank=True, null=True)
	treatment_advised = models.JSONField(blank=True, null=True)

	class Meta:
		abstract = True
class AppointmentPrescriptionLive(AppointmentPrescription):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False,blank=True, null=True)
	prescrib_id = models.CharField(max_length=20,unique=True ,blank=True, null=True)

	def __str__(self):
		return self.code


class AppointmentPrescriptionTemp(AppointmentPrescription):
    code = models.CharField(max_length=50, primary_key=True)
    STATUS = (
        ('unauthorized', 'Un Authorized'),
        ('unauthorized_sent', 'Un Authorized Send'),
        ('unauthorized_return', 'Un Authorized Return'),
    )
    WORKFLOW_TYPE = (
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete')
    )
    temp_status = models.CharField(max_length=20, choices=STATUS, default='unauthorized')
    temp_notes = models.TextField(blank=True, null=True)
    temp_record_type=models.CharField(max_length=20, choices=WORKFLOW_TYPE)

    def __str__(self):
        return self.code


class AppointmentPrescriptionHistory(AppointmentPrescription):
    """
    unauthorized : Un Authorized me record is not moved for authorization.
    unauthorized_return : Un Authorized Return means record moved for authorization, but it is not authorized due to some
                           Reason , that reason will capture into notes fields.
    """
    history_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    history_version = models.PositiveIntegerField()
    is_deactivate = models.BooleanField(default=False)

    # add if any extra fields needed

    def __str__(self):
        return self.history_custom_record_id



class AppointmentPrescriptionAudit(AppointmentPrescription):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AppointmentPrescription_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AppointmentPrescription_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class FileRequestMRD(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	filerequest_id = models.CharField(max_length=100,)
	admission_id = models.CharField(max_length=100,blank=True, null=True ,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	patient_name = models.CharField(max_length=100,blank=True, null=True ,)
	requester_department = models.ForeignKey('master.ClinicalDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_requester_department')
	requested_date = models.DateTimeField(auto_now_add=True,)
	sending_date = models.DateTimeField(blank=True, null=True,)
	received_date = models.DateTimeField(blank=True, null=True,)
	requester_name = models.CharField(max_length=100,)
	doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_name')
	request_reason = models.CharField(max_length=100,)
	cancel_reason = models.CharField(max_length=1000,blank=True, null=True ,)
	file_status = models.CharField(max_length=100,)

	class Meta:
		abstract = True
class FileRequestMRDLive(FileRequestMRD):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class FileRequestMRDTemp(FileRequestMRD):
    code = models.CharField(max_length=50, primary_key=True)
    STATUS = (
        ('unauthorized', 'Un Authorized'),
        ('unauthorized_sent', 'Un Authorized Send'),
        ('unauthorized_return', 'Un Authorized Return'),
    )
    WORKFLOW_TYPE = (
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete')
    )
    temp_status = models.CharField(max_length=20, choices=STATUS, default='unauthorized')
    temp_notes = models.TextField(blank=True, null=True)
    temp_record_type=models.CharField(max_length=20, choices=WORKFLOW_TYPE)

    def __str__(self):
        return self.code


class FileRequestMRDHistory(FileRequestMRD):
    """
    unauthorized : Un Authorized me record is not moved for authorization.
    unauthorized_return : Un Authorized Return means record moved for authorization, but it is not authorized due to some
                           Reason , that reason will capture into notes fields.
    """
    history_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    history_version = models.PositiveIntegerField()
    is_deactivate = models.BooleanField(default=False)

    # add if any extra fields needed

    def __str__(self):
        return self.history_custom_record_id



class FileRequestMRDAudit(FileRequestMRD):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='FileRequestMRD_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='FileRequestMRD_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AvailabilityIntradayScheduleMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	time_slot_id = models.CharField(max_length=100,)
	time_slot_start_time = models.CharField(max_length=100,)
	time_slot_end_time = models.CharField(max_length=100,)
	doctor_id = models.CharField(max_length=100,null=True,blank=True)
	doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_name',null=True,blank=True)

	class Meta:
		abstract = True
            
class AvailabilityIntradayScheduleMasterLive(AvailabilityIntradayScheduleMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class AvailabilityIntradayScheduleMasterTemp(AvailabilityIntradayScheduleMaster):
    code = models.CharField(max_length=50, primary_key=True)
    STATUS = (
        ('unauthorized', 'Un Authorized'),
        ('unauthorized_sent', 'Un Authorized Send'),
        ('unauthorized_return', 'Un Authorized Return'),
    )
    WORKFLOW_TYPE = (
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete')
    )
    temp_status = models.CharField(max_length=20, choices=STATUS, default='unauthorized')
    temp_notes = models.TextField(blank=True, null=True)
    temp_record_type=models.CharField(max_length=20, choices=WORKFLOW_TYPE)

    def __str__(self):
        return self.code


class AvailabilityIntradayScheduleMasterHistory(AvailabilityIntradayScheduleMaster):
    """
    unauthorized : Un Authorized me record is not moved for authorization.
    unauthorized_return : Un Authorized Return means record moved for authorization, but it is not authorized due to some
                           Reason , that reason will capture into notes fields.
    """
    history_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    history_version = models.PositiveIntegerField()
    is_deactivate = models.BooleanField(default=False)

    # add if any extra fields needed

    def __str__(self):
        return self.history_custom_record_id



class AvailabilityIntradayScheduleMasterAudit(AvailabilityIntradayScheduleMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AvailabilityIntradayScheduleMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AvailabilityIntradayScheduleMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
