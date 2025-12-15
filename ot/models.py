from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class SurgicalSafetyChecklistIdentityChoices(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	identity = models.CharField(max_length=25,)
	description = models.TextField()

	class Meta:
		abstract = True
class SurgicalSafetyChecklistIdentityChoicesLive(SurgicalSafetyChecklistIdentityChoices):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklistIdentityChoiceslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklistIdentityChoiceslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class SurgicalSafetyChecklistIdentityChoicesTemp(SurgicalSafetyChecklistIdentityChoices):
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


class SurgicalSafetyChecklistIdentityChoicesHistory(SurgicalSafetyChecklistIdentityChoices):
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



class SurgicalSafetyChecklistIdentityChoicesAudit(SurgicalSafetyChecklistIdentityChoices):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklistIdentityChoices_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklistIdentityChoices_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AvailableDayScheduleMasterTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	doctor_id = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor_id')
	dates_available = models.DateField()
	schedule_id_of_each_slot = models.CharField(max_length=5000,)
	time_slots = models.TimeField()

	class Meta:
		abstract = True
class AvailableDayScheduleMasterTempLive(AvailableDayScheduleMasterTemp):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='AvailableDayScheduleMasterTemplive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='AvailableDayScheduleMasterTemplive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class AvailableDayScheduleMasterTempTemp(AvailableDayScheduleMasterTemp):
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


class AvailableDayScheduleMasterTempHistory(AvailableDayScheduleMasterTemp):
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



class AvailableDayScheduleMasterTempAudit(AvailableDayScheduleMasterTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AvailableDayScheduleMasterTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AvailableDayScheduleMasterTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OPDoctors(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	op_id = models.CharField(max_length=100,)
	doctor_id = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor_id')
	department = models.CharField(max_length=100,)
	surgery_name = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class OPDoctorsLive(OPDoctors):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OPDoctorslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OPDoctorslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OPDoctorsTemp(OPDoctors):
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


class OPDoctorsHistory(OPDoctors):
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



class OPDoctorsAudit(OPDoctors):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OPDoctors_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OPDoctors_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AdmittedOTBooking(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	op_id = models.CharField(max_length=100,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	date_operation = models.DateField(blank=True, null=True,)
	date_booking = models.DateTimeField(auto_now_add=True,)
	op_starttime = models.TimeField(blank=True, null=True,)
	op_endtime = models.TimeField(blank=True, null=True,)
	duration = models.TimeField(blank=True, null=True,)
	surgery_name = models.CharField(max_length=100,)
	op_theater = models.ForeignKey('master.OTMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_op_theater')
	surgery_procedure = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_surgery_procedure')
	group = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_group')
	subgroup = models.ForeignKey('master.ServiceSubDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_subgroup')
	operation_instruction = models.CharField(max_length=1000,)
	cancellation_reason = models.CharField(max_length=1000,blank=True, null=True ,)
	patient_status = models.CharField(max_length=100,blank=True, null=True ,)
	voucher_status = models.CharField(max_length=100,blank=True, null=True ,)
	booking_status = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True
class AdmittedOTBookingLive(AdmittedOTBooking):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='AdmittedOTBookinglive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='AdmittedOTBookinglive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class AdmittedOTBookingTemp(AdmittedOTBooking):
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


class AdmittedOTBookingHistory(AdmittedOTBooking):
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



class AdmittedOTBookingAudit(AdmittedOTBooking):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AdmittedOTBooking_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AdmittedOTBooking_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class SurgicalSafetyChecklist(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	diagnosis = models.CharField(max_length=100,blank=True, null=True ,)
	date_of_time_surgery = models.DateTimeField(blank=True, null=True,)
	identity = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_identity')
	remark_identity = models.CharField(max_length=200,blank=True, null=True ,)
	site_marketing = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_site_marketing')
	remark_site_marketing = models.CharField(max_length=200,blank=True, null=True ,)
	procedure = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_procedure')
	remark_procedure = models.CharField(max_length=200,blank=True, null=True ,)
	consent = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_consent')
	remark_consent = models.CharField(max_length=200,blank=True, null=True ,)
	anaesthesia_safety = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_anaesthesia_safety')
	remark_anaesthesia_safety = models.CharField(max_length=200,blank=True, null=True ,)
	pulse_oxidate = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pulse_oxidate')
	remark_pulse_oxidate = models.CharField(max_length=200,blank=True, null=True ,)
	patient_have_allergy = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_patient_have_allergy')
	remark_patient_have_allergy = models.CharField(max_length=200,blank=True, null=True ,)
	difficult_airways = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_difficult_airways')
	remark_difficult_airways = models.CharField(max_length=200,blank=True, null=True ,)
	risk_of = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_risk_of')
	remark_risk_of = models.CharField(max_length=200,blank=True, null=True ,)
	conform_all_team = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_conform_all_team')
	remark_conform_all_team = models.CharField(max_length=200,blank=True, null=True ,)
	patient = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_patient')
	remark_patient = models.CharField(max_length=200,blank=True, null=True ,)
	site = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_site')
	remark_site = models.CharField(max_length=200,blank=True, null=True ,)
	procedure_surgeon = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_procedure_surgeon')
	remark_procedure_surgeon = models.CharField(max_length=200,blank=True, null=True ,)
	unexpected_steps = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_unexpected_steps')
	remark_unexpected_steps = models.CharField(max_length=200,blank=True, null=True ,)
	operation_duration = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_operation_duration')
	remark_operation_duration = models.CharField(max_length=200,blank=True, null=True ,)
	anticipated = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_anticipated')
	remark_anticipated = models.CharField(max_length=200,blank=True, null=True ,)
	specific_patient_concerns = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_specific_patient_concerns')
	remark_specific_patient_concerns = models.CharField(max_length=200,blank=True, null=True ,)
	sterility = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_sterility')
	remark_sterility = models.CharField(max_length=200,blank=True, null=True ,)
	equipments_received = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_equipments_received')
	remark_equipments_received = models.CharField(max_length=200,blank=True, null=True ,)
	antibiotics_prophylaxis = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_antibiotics_prophylaxis')
	remark_antibiotics_prophylaxis = models.CharField(max_length=200,blank=True, null=True ,)
	essential_imaging = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_essential_imaging')
	remark_essential_imaging = models.CharField(max_length=200,blank=True, null=True ,)
	procedure_done = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_procedure_done')
	remark_procedure_done = models.CharField(max_length=200,blank=True, null=True ,)
	instrument_sponge = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_instrument_sponge')
	remark_instrument_sponge = models.CharField(max_length=200,blank=True, null=True ,)
	specimen_is_labeled = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_specimen_is_labeled')
	remark_specimen_is_labeled = models.CharField(max_length=200,blank=True, null=True ,)
	equipment_problems = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_equipment_problems')
	remark_equipment_problems = models.CharField(max_length=200,blank=True, null=True ,)
	surgeon_anaesthesia_professiona = models.ForeignKey('ot.SurgicalSafetyChecklistIdentityChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_surgeon_anaesthesia_professiona')
	remark_surgeon_anaesthesia_professiona = models.CharField(max_length=200,blank=True, null=True ,)
    

	class Meta:
		abstract = True

class SurgicalSafetyChecklistLive(SurgicalSafetyChecklist):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklistlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklistlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    

    def __str__(self):
        return self.code


class SurgicalSafetyChecklistTemp(SurgicalSafetyChecklist):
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


class SurgicalSafetyChecklistHistory(SurgicalSafetyChecklist):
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



class SurgicalSafetyChecklistAudit(SurgicalSafetyChecklist):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklist_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SurgicalSafetyChecklist_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ClinicalNotes(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	op_id = models.ForeignKey('ot.AdmittedOTBookingLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_op_id')
	consultant = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_consultant')
	template1 = models.CharField(max_length=200,)
	template2 = models.CharField(max_length=200,)
	medication_adm = models.CharField(max_length=200,)
	chest = models.CharField(max_length=200,)
	cvs = models.CharField(max_length=200,)
	temperature = models.CharField(max_length=200,)
	blood_pressure = models.CharField(max_length=200,)
	select1 = models.CharField(max_length=200,blank=True, null=True ,)
	select2 = models.CharField(max_length=200,blank=True, null=True ,)

	class Meta:
		abstract = True

class ClinicalNotesLive(ClinicalNotes):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ClinicalNoteslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ClinicalNoteslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ClinicalNotesTemp(ClinicalNotes):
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


class ClinicalNotesHistory(ClinicalNotes):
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



class ClinicalNotesAudit(ClinicalNotes):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ClinicalNotes_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ClinicalNotes_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ConsultantNotes(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	op_id = models.ForeignKey('ot.AdmittedOTBookingLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_op_id')
	date = models.DateTimeField()
	consultant = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_consultant')
	user = models.TextField()

	class Meta:
		abstract = True

class ConsultantNotesLive(ConsultantNotes):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ConsultantNoteslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ConsultantNoteslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ConsultantNotesTemp(ConsultantNotes):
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


class ConsultantNotesHistory(ConsultantNotes):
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



class ConsultantNotesAudit(ConsultantNotes):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ConsultantNotes_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ConsultantNotes_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class NurseNotes(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	op_id = models.ForeignKey('ot.AdmittedOTBookingLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_op_id')
	consultant = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_consultant')
	subjective = models.CharField(max_length=200,blank=True, null=True ,)
	objective = models.CharField(max_length=200,blank=True, null=True ,)
	assessment = models.CharField(max_length=200,blank=True, null=True ,)
	plan = models.CharField(max_length=200,blank=True, null=True ,)

	class Meta:
		abstract = True

class NurseNotesLive(NurseNotes):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='NurseNoteslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='NurseNoteslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class NurseNotesTemp(NurseNotes):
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


class NurseNotesHistory(NurseNotes):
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



class NurseNotesAudit(NurseNotes):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='NurseNotes_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='NurseNotes_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PostAnaesthesiaMonitoringRecordsheet(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	op_id = models.ForeignKey('ot.AdmittedOTBookingLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_op_id')
	date = models.DateTimeField(auto_now_add=True,)
	time = models.TimeField(blank=True, null=True,)
	diagnosis = models.CharField(max_length=200,blank=True, null=True ,)
	name_of_procedure = models.CharField(max_length=200,blank=True, null=True ,)
	name_of_anaesthetist = models.CharField(max_length=200,blank=True, null=True ,)
	awake_alert_asleep = models.CharField(max_length=200,blank=True, null=True ,)
	heart_rate = models.CharField(max_length=200,blank=True, null=True ,)
	blood_pressure = models.CharField(max_length=200,blank=True, null=True ,)
	respiration_rate = models.CharField(max_length=200,blank=True, null=True ,)
	pulse_rate = models.CharField(max_length=200,blank=True, null=True ,)
	sp02 = models.CharField(max_length=200,blank=True, null=True ,)
	iv_fluids = models.CharField(max_length=200,blank=True, null=True ,)
	responsiveness = models.CharField(max_length=200,blank=True, null=True ,)
	nausea_emesis = models.CharField(max_length=200,blank=True, null=True ,)
	shifting = models.CharField(max_length=200,blank=True, null=True ,)
	transfer_note = models.CharField(max_length=200,blank=True, null=True ,)
	other_notes = models.CharField(max_length=200,blank=True, null=True ,)

	class Meta:
		abstract = True
  
class PostAnaesthesiaMonitoringRecordsheetLive(PostAnaesthesiaMonitoringRecordsheet):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PostAnaesthesiaMonitoringRecordsheetlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PostAnaesthesiaMonitoringRecordsheetlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PostAnaesthesiaMonitoringRecordsheetTemp(PostAnaesthesiaMonitoringRecordsheet):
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


class PostAnaesthesiaMonitoringRecordsheetHistory(PostAnaesthesiaMonitoringRecordsheet):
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



class PostAnaesthesiaMonitoringRecordsheetAudit(PostAnaesthesiaMonitoringRecordsheet):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PostAnaesthesiaMonitoringRecordsheet_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PostAnaesthesiaMonitoringRecordsheet_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreOperating(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	op_id = models.ForeignKey('ot.AdmittedOTBookingLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_op_id')
	diagnosis = models.CharField(max_length=50,)
	name_of_surgery = models.CharField(max_length=50,)
	anaesthesia_planned = models.CharField(max_length=50,)
	pre_op_medications_given = models.CharField(max_length=50,)
	patient_npo_since_date_time = models.DateTimeField()
	consents = models.CharField(max_length=50,)
	pac_done = models.CharField(max_length=50,)
	isolation_required = models.CharField(max_length=50,)
	vital_signs = models.CharField(max_length=50,)
	bp = models.CharField(max_length=50,)
	hr = models.TimeField()
	consciousness = models.CharField(max_length=50,)
	temp = models.CharField(max_length=50,)
	resp = models.CharField(max_length=50,)
	spo2 = models.CharField(max_length=50,)

	class Meta:
		abstract = True

class PreOperatingLive(PreOperating):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PreOperatinglive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PreOperatinglive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    

    def __str__(self):
        return self.code


class PreOperatingTemp(PreOperating):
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


class PreOperatingHistory(PreOperating):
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



class PreOperatingAudit(PreOperating):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreOperating_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreOperating_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OPNurse(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	op_id = models.CharField(max_length=100,)
	nurse_name = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class OPNurseLive(OPNurse):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OPNurselive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OPNurselive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OPNurseTemp(OPNurse):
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


class OPNurseHistory(OPNurse):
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



class OPNurseAudit(OPNurse):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OPNurse_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OPNurse_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
