from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class DoctorAccounting(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	service_rate = models.CharField(max_length=300,blank=True, null=True ,)
	tariff_id = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_tariff_id')
	doctor_id = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor_id')
	doctor_share = models.CharField(max_length=300,)
	hospital_share = models.CharField(max_length=300,)
	date = models.DateField()

	class Meta:
		abstract = True
class DoctorAccountingLive(DoctorAccounting):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class DoctorAccountingTemp(DoctorAccounting):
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


class DoctorAccountingHistory(DoctorAccounting):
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



class DoctorAccountingAudit(DoctorAccounting):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DoctorAccounting_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DoctorAccounting_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DoctorAccountingTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	doctor_share1 = models.CharField(max_length=50,blank=True, null=True ,)
	doctor_share2 = models.CharField(max_length=50,blank=True, null=True ,)
	doctor_share3 = models.CharField(max_length=50,blank=True, null=True ,)
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	bill_date = models.DateField()
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	service_charge = models.ForeignKey('master.ServiceChargeMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_charge')
	doctor_share = models.CharField(max_length=50,blank=True, null=True ,)

	class Meta:
		abstract = True
class DoctorAccountingTempLive(DoctorAccountingTemp):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class DoctorAccountingTempTemp(DoctorAccountingTemp):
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


class DoctorAccountingTempHistory(DoctorAccountingTemp):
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



class DoctorAccountingTempAudit(DoctorAccountingTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DoctorAccountingTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DoctorAccountingTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
