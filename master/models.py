import uuid
from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator
from nephrology.models import *
from django.conf import settings
# from multiselectfield import MultiSelectField


class MachineName(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	machine_name = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True


class MachineNameLive(MachineName):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='MachineNamelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='MachineNamelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class MachineNameTemp(MachineName):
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


class MachineNameHistory(MachineName):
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



class MachineNameAudit(MachineName):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='MachineName_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='MachineName_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
    
def department_qr_upload_path(instance, filename):
        return os.path.join("department_qrcodes", f"{instance.code}.png")


class ClinicalDepartment(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    clinical_department = models.CharField(max_length=100,)
    description = models.TextField(blank=True, null=True,)
    qr_code_images = models.ImageField(upload_to=department_qr_upload_path, blank=True, null=True)
    floor = models.ForeignKey('master.FloorMasterLive', on_delete=models.SET_NULL, null=True, blank=True)
    room_no = models.ForeignKey('master.RoomMasterLive', on_delete=models.SET_NULL, null=True, blank=True)
    wing = models.ForeignKey('master.WingMasterLive', on_delete=models.SET_NULL, null=True, blank=True)

    location = models.CharField(max_length=255, blank=True, null=True)
    landmark = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        abstract = True
        
        
class ClinicalDepartmentLive(ClinicalDepartment):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    clinical_department = models.CharField(max_length=100,)
    created_by = models.ForeignKey(User, related_name='ClinicalDepartmentlive_created_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ClinicalDepartmentlive_updated_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class ClinicalDepartmentTemp(ClinicalDepartment):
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


class ClinicalDepartmentHistory(ClinicalDepartment):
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



class ClinicalDepartmentAudit(ClinicalDepartment):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ClinicalDepartment_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ClinicalDepartment_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class HospitalMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	hospital_name = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class HospitalMasterLive(HospitalMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='HospitalMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='HospitalMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class HospitalMasterTemp(HospitalMaster):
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


class HospitalMasterHistory(HospitalMaster):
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



class HospitalMasterAudit(HospitalMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='HospitalMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='HospitalMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CoPayMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	co_pay = models.FloatField()
	description = models.TextField()
	remark = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class CoPayMasterLive(CoPayMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CoPayMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CoPayMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class CoPayMasterTemp(CoPayMaster):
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


class CoPayMasterHistory(CoPayMaster):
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



class CoPayMasterAudit(CoPayMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CoPayMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CoPayMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BillingGroup(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	billing_group_id = models.CharField(max_length=50,unique=False ,)
	billing_group = models.CharField(max_length=100,)   

	class Meta:
		abstract = True
class BillingGroupLive(BillingGroup):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    billing_group_id = models.CharField(max_length=50,unique=True ,)
    created_by = models.ForeignKey(User, related_name='BillingGrouplive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BillingGrouplive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.billing_group


class BillingGroupTemp(BillingGroup):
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


class BillingGroupHistory(BillingGroup):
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



class BillingGroupAudit(BillingGroup):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BillingGroup_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BillingGroup_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OTMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	ot_name = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True
class OTMasterLive(OTMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OTMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OTMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OTMasterTemp(OTMaster):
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


class OTMasterHistory(OTMaster):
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



class OTMasterAudit(OTMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OTMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OTMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ServiceDepartment(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	service_department = models.CharField(max_length=100)
	description = models.TextField(blank=True, null=True,)
	isactive = models.BooleanField(default=True, )

	class Meta:
		abstract = True

class ServiceDepartmentLive(ServiceDepartment):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ServiceDepartmentlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ServiceDepartmentlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.service_department


class ServiceDepartmentTemp(ServiceDepartment):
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


class ServiceDepartmentHistory(ServiceDepartment):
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



class ServiceDepartmentAudit(ServiceDepartment):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ServiceDepartment_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ServiceDepartment_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ServiceSubDepartment(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    service_department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_service_category',blank=True, null=True)
    service_sub_department = models.CharField(max_length=100,)
    description = models.TextField(blank=True, null=True,)

    class Meta:
        abstract = True
  
class ServiceSubDepartmentLive(ServiceSubDepartment):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ServiceSubDepartmentlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ServiceSubDepartmentlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.service_sub_department


class ServiceSubDepartmentTemp(ServiceSubDepartment):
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


class ServiceSubDepartmentHistory(ServiceSubDepartment):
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



class ServiceSubDepartmentAudit(ServiceSubDepartment):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ServiceSubDepartment_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ServiceSubDepartment_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class RoomNumberMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	room_no = models.IntegerField(unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class RoomNumberMasterLive(RoomNumberMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    room_no = models.IntegerField(unique=True ,)
    created_by = models.ForeignKey(User, related_name='RoomNumberMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='RoomNumberMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class RoomNumberMasterTemp(RoomNumberMaster):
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


class RoomNumberMasterHistory(RoomNumberMaster):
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



class RoomNumberMasterAudit(RoomNumberMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='RoomNumberMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='RoomNumberMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class WingMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	wing_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
class WingMasterLive(WingMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    wing_name = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='WingMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='WingMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class WingMasterTemp(WingMaster):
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


class WingMasterHistory(WingMaster):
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



class WingMasterAudit(WingMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='WingMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='WingMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InsuranceSchemeMaster(models.Model):
    code = models.CharField(max_length=50, primary_key=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    scheme_name = models.CharField(max_length=255)
    insurance_name = models.ForeignKey('master.CorporateMasterLive', on_delete=models.CASCADE)
    copay_type = models.CharField(max_length=20, choices=[('percentage', 'Percentage'), ('amount', 'Amount')])
    copay_value = models.FloatField(default=0.0)
    description = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='InsuranceSchemeMaster_created_by')
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='InsuranceSchemeMaster_updated_by')
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    is_deactivate = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.scheme_name} - {self.insurance_name}"


class TariffMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    tariff_name = models.CharField(max_length=255,unique=False ,)
    description = models.TextField(blank=True, null=True,)
    # default_claim_percent = models.FloatField(default=0.0)  # 🔹 Default claimable %
    InsuranceSchemeMaster = models.ForeignKey('master.InsuranceSchemeMaster', on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        abstract = True

class TariffMasterLive(TariffMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    tariff_name = models.CharField(max_length=255,unique=True ,)
    created_by = models.ForeignKey(User, related_name='TariffMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TariffMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.tariff_name


class TariffMasterTemp(TariffMaster):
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


class TariffMasterHistory(TariffMaster):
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



class TariffMasterAudit(TariffMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TariffMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TariffMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class GenderMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	gender = models.CharField(max_length=200,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class GenderMasterLive(GenderMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='GenderMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='GenderMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.gender


class GenderMasterTemp(GenderMaster):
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


class GenderMasterHistory(GenderMaster):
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



class GenderMasterAudit(GenderMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='GenderMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='GenderMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BloodMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	blood_group_id = models.IntegerField()
	blood_group = models.CharField(max_length=100,)
	blood_group_description = models.CharField(max_length=200,)

	class Meta:
		abstract = True

class BloodMasterLive(BloodMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BloodMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BloodMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.blood_group


class BloodMasterTemp(BloodMaster):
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


class BloodMasterHistory(BloodMaster):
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



class BloodMasterAudit(BloodMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class GroupMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	group_id = models.IntegerField(primary_key=False ,)
	group_name = models.CharField(max_length=200,)

	class Meta:
		abstract = True

class GroupMasterLive(GroupMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='GroupMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='GroupMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class GroupMasterTemp(GroupMaster):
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


class GroupMasterHistory(GroupMaster):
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



class GroupMasterAudit(GroupMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='GroupMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='GroupMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class LocationMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	location_name = models.CharField(max_length=50,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class LocationMasterLive(LocationMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='LocationMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LocationMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.location_name


class LocationMasterTemp(LocationMaster):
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


class LocationMasterHistory(LocationMaster):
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



class LocationMasterAudit(LocationMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='LocationMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='LocationMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Designation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	designation = models.CharField(max_length=200,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class DesignationLive(Designation):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='Designationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Designationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    

    def __str__(self):
        return self.code


class DesignationTemp(Designation):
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


class DesignationHistory(Designation):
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

class DesignationAudit(Designation):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Designation_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Designation_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DietTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	diet_type = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class DietTypeMasterLive(DietTypeMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DietTypeMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DietTypeMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.diet_type

class DietTypeMasterTemp(DietTypeMaster):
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


class DietTypeMasterHistory(DietTypeMaster):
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



class DietTypeMasterAudit(DietTypeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DietTypeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DietTypeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class TitleMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	initial = models.CharField(max_length=50,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class TitleMasterLive(TitleMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='TitleMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TitleMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.initial


class TitleMasterTemp(TitleMaster):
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


class TitleMasterHistory(TitleMaster):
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



class TitleMasterAudit(TitleMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TitleMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TitleMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CountryMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	country = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class CountryMasterLive(CountryMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CountryMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CountryMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.country


class CountryMasterTemp(CountryMaster):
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


class CountryMasterHistory(CountryMaster):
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



class CountryMasterAudit(CountryMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CountryMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CountryMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

# def department_qr_upload_path(instance, filename):
#         return os.path.join("department_qrcodes", f"{instance.code}.png")


class DepartmentMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    department_name = models.CharField(max_length=100,unique=False ,)
    description = models.TextField(blank=True, null=True,)
    # qr_code_image = models.ImageField(upload_to=department_qr_upload_path, blank=True, null=True)
    # floor = models.ForeignKey('master.FloorMasterLive', on_delete=models.SET_NULL, null=True, blank=True)
    # room_no = models.ForeignKey('master.RoomMasterLive', on_delete=models.SET_NULL, null=True, blank=True)
    # wing = models.ForeignKey('master.WingMasterLive', on_delete=models.SET_NULL, null=True, blank=True)

    # location = models.CharField(max_length=255, blank=True, null=True)
    # landmark = models.CharField(max_length=255, blank=True, null=True)
    # qr_token = models.UUIDField(default=uuid.uuid4, editable=False, blank=True,null=True)

    class Meta:
        abstract = True

    
class DepartmentMasterLive(DepartmentMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    # department_name = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='DepartmentMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DepartmentMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    


    def __str__(self):
        return self.code


class DepartmentMasterTemp(DepartmentMaster):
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


class DepartmentMasterHistory(DepartmentMaster):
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



class DepartmentMasterAudit(DepartmentMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DepartmentMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DepartmentMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PaymentMode(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	payment_mode = models.CharField(max_length=100,)
	description = models.CharField(max_length=200,blank=True, null=True ,)

	class Meta:
		abstract = True

class PaymentModeLive(PaymentMode):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PaymentModelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PaymentModelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PaymentModeTemp(PaymentMode):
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


class PaymentModeHistory(PaymentMode):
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



class PaymentModeAudit(PaymentMode):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PaymentMode_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PaymentMode_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InventoryItemMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    name = models.CharField(max_length=100,)
    desc = models.CharField(max_length=100,blank=True, null=True ,)
    price = models.FloatField(null=True, blank=True)

    class Meta:
        abstract = True

class InventoryItemMasterLive(InventoryItemMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='InventoryItemMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='InventoryItemMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class InventoryItemMasterTemp(InventoryItemMaster):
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


class InventoryItemMasterHistory(InventoryItemMaster):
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



class InventoryItemMasterAudit(InventoryItemMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InventoryItemMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InventoryItemMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

from django.db import models

class BedCharge(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(
        Branch, on_delete=models.CASCADE, null=True, blank=True
    )
    ward_type = models.ForeignKey(
        'master.AdmissionWardTypeLive',
        on_delete=models.CASCADE,
        related_name='%(class)s_ward_type',
        null=True,
        blank=True
    )
    ward_cat = models.ForeignKey(
        'master.AdmissionWardCateLive',
        on_delete=models.CASCADE,
        related_name='%(class)s_ward_category',
        null=True,
        blank=True
    )
    bed_no = models.ForeignKey(
        'master.BedMasterLive',
        on_delete=models.CASCADE,
        related_name='%(class)s_bed_master',
        null=True,
        blank=True
    )
    bed_charge = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        abstract = True

class BedChargeLive(BedCharge):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BedChargelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BedChargelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class BedChargeTemp(BedCharge):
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


class BedChargeHistory(BedCharge):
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



class BedChargeAudit(BedCharge):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BedCharge_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BedCharge_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ScheduleMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	schedule_name = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class ScheduleMasterLive(ScheduleMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ScheduleMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ScheduleMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ScheduleMasterTemp(ScheduleMaster):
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


class ScheduleMasterHistory(ScheduleMaster):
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



class ScheduleMasterAudit(ScheduleMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ScheduleMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ScheduleMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class MaritalStatusMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	marital_status = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class MaritalStatusMasterLive(MaritalStatusMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='MaritalStatusMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='MaritalStatusMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.marital_status


class MaritalStatusMasterTemp(MaritalStatusMaster):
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


class MaritalStatusMasterHistory(MaritalStatusMaster):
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



class MaritalStatusMasterAudit(MaritalStatusMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='MaritalStatusMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='MaritalStatusMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ReferredByMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	staff_name = models.CharField(max_length=100,)
	description = models.CharField(max_length=500,)

	class Meta:
		abstract = True

class ReferredByMasterLive(ReferredByMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ReferredByMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ReferredByMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.staff_name


class ReferredByMasterTemp(ReferredByMaster):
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


class ReferredByMasterHistory(ReferredByMaster):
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



class ReferredByMasterAudit(ReferredByMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ReferredByMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ReferredByMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class RelationMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	relation_name = models.CharField(max_length=200,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class RelationMasterLive(RelationMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='RelationMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='RelationMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.relation_name


class RelationMasterTemp(RelationMaster):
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


class RelationMasterHistory(RelationMaster):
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



class RelationMasterAudit(RelationMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='RelationMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='RelationMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class VisitTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	visit_type = models.CharField(max_length=100,unique=False ,)
	description = models.TextField()

	class Meta:
		abstract = True

class VisitTypeMasterLive(VisitTypeMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    visit_type = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='VisitTypeMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='VisitTypeMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class VisitTypeMasterTemp(VisitTypeMaster):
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


class VisitTypeMasterHistory(VisitTypeMaster):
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



class VisitTypeMasterAudit(VisitTypeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='VisitTypeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='VisitTypeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ServiceCategory(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	service_category = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class ServiceCategoryLive(ServiceCategory):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ServiceCategorylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ServiceCategorylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.service_category


class ServiceCategoryTemp(ServiceCategory):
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


class ServiceCategoryHistory(ServiceCategory):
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



class ServiceCategoryAudit(ServiceCategory):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ServiceCategory_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ServiceCategory_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ServiceSubCategory(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    service_category = models.ForeignKey('master.ServiceCategoryLive', on_delete=models.CASCADE, related_name='%(class)s_service_category',blank=True, null=True)
    service_sub_category = models.CharField(max_length=100,)
    description = models.TextField(blank=True, null=True,)

    class Meta:
        abstract = True

class ServiceSubCategoryLive(ServiceSubCategory):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ServiceSubCategorylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ServiceSubCategorylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.service_sub_category


class ServiceSubCategoryTemp(ServiceSubCategory):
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


class ServiceSubCategoryHistory(ServiceSubCategory):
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



class ServiceSubCategoryAudit(ServiceSubCategory):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ServiceSubCategory_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ServiceSubCategory_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PermanentAccessMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	name = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class PermanentAccessMasterLive(PermanentAccessMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PermanentAccessMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PermanentAccessMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PermanentAccessMasterTemp(PermanentAccessMaster):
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


class PermanentAccessMasterHistory(PermanentAccessMaster):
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



class PermanentAccessMasterAudit(PermanentAccessMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PermanentAccessMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PermanentAccessMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AccessSite(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	access_site = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class AccessSiteLive(AccessSite):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='AccessSitelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='AccessSitelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class AccessSiteTemp(AccessSite):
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


class AccessSiteHistory(AccessSite):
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



class AccessSiteAudit(AccessSite):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AccessSite_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AccessSite_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysisStatusMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialysis_status = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialysisStatusMasterLive(DialysisStatusMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialysisStatusMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialysisStatusMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class DialysisStatusMasterTemp(DialysisStatusMaster):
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


class DialysisStatusMasterHistory(DialysisStatusMaster):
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



class DialysisStatusMasterAudit(DialysisStatusMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialysisStatusMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialysisStatusMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ClosingAttendent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	closing_attendent = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class ClosingAttendentLive(ClosingAttendent):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ClosingAttendentlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ClosingAttendentlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ClosingAttendentTemp(ClosingAttendent):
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


class ClosingAttendentHistory(ClosingAttendent):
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



class ClosingAttendentAudit(ClosingAttendent):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ClosingAttendent_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ClosingAttendent_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CompletionStatusMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	completion_status = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class CompletionStatusMasterLive(CompletionStatusMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CompletionStatusMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CompletionStatusMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class CompletionStatusMasterTemp(CompletionStatusMaster):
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


class CompletionStatusMasterHistory(CompletionStatusMaster):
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



class CompletionStatusMasterAudit(CompletionStatusMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CompletionStatusMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CompletionStatusMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysisShiftMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialysis_shift1 = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialysisShiftMasterLive(DialysisShiftMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialysisShiftMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialysisShiftMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialysisShiftMasterTemp(DialysisShiftMaster):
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


class DialysisShiftMasterHistory(DialysisShiftMaster):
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



class DialysisShiftMasterAudit(DialysisShiftMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialysisShiftMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialysisShiftMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialyzerRatingMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialyzer_rating = models.CharField(max_length=60,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialyzerRatingMasterLive(DialyzerRatingMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialyzerRatingMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialyzerRatingMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialyzerRatingMasterTemp(DialyzerRatingMaster):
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


class DialyzerRatingMasterHistory(DialyzerRatingMaster):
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



class DialyzerRatingMasterAudit(DialyzerRatingMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialyzerRatingMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialyzerRatingMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BruitThrill(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	bruit_thrill = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class BruitThrillLive(BruitThrill):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BruitThrilllive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BruitThrilllive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class BruitThrillTemp(BruitThrill):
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


class BruitThrillHistory(BruitThrill):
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



class BruitThrillAudit(BruitThrill):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BruitThrill_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BruitThrill_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysisAccessMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialysis_access = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialysisAccessMasterLive(DialysisAccessMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialysisAccessMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialysisAccessMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialysisAccessMasterTemp(DialysisAccessMaster):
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


class DialysisAccessMasterHistory(DialysisAccessMaster):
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



class DialysisAccessMasterAudit(DialysisAccessMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialysisAccessMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialysisAccessMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysisDuration(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	duration = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialysisDurationLive(DialysisDuration):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialysisDurationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialysisDurationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialysisDurationTemp(DialysisDuration):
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


class DialysisDurationHistory(DialysisDuration):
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



class DialysisDurationAudit(DialysisDuration):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialysisDuration_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialysisDuration_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PrimaryDialysisTheropist(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	pri_dial_therop = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class PrimaryDialysisTheropistLive(PrimaryDialysisTheropist):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PrimaryDialysisTheropistlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PrimaryDialysisTheropistlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PrimaryDialysisTheropistTemp(PrimaryDialysisTheropist):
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


class PrimaryDialysisTheropistHistory(PrimaryDialysisTheropist):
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



class PrimaryDialysisTheropistAudit(PrimaryDialysisTheropist):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PrimaryDialysisTheropist_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PrimaryDialysisTheropist_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class SecondryDialysisTheropist(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	sec_dial_therop = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class SecondryDialysisTheropistLive(SecondryDialysisTheropist):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SecondryDialysisTheropistlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SecondryDialysisTheropistlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class SecondryDialysisTheropistTemp(SecondryDialysisTheropist):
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


class SecondryDialysisTheropistHistory(SecondryDialysisTheropist):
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



class SecondryDialysisTheropistAudit(SecondryDialysisTheropist):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SecondryDialysisTheropist_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SecondryDialysisTheropist_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AssetType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	asset_type = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class AssetTypeLive(AssetType):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='AssetTypelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='AssetTypelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class AssetTypeTemp(AssetType):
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


class AssetTypeHistory(AssetType):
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



class AssetTypeAudit(AssetType):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AssetType_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AssetType_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IsoUf(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	iso_uf = models.CharField(max_length=60,)
	description = models.TextField()

	class Meta:
		abstract = True

class IsoUfLive(IsoUf):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='IsoUflive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='IsoUflive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class IsoUfTemp(IsoUf):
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


class IsoUfHistory(IsoUf):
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



class IsoUfAudit(IsoUf):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IsoUf_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IsoUf_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysateType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialysis_type = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialysateTypeLive(DialysateType):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialysateTypelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialysateTypelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialysateTypeTemp(DialysateType):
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


class DialysateTypeHistory(DialysateType):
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



class DialysateTypeAudit(DialysateType):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialysateType_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialysateType_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class NeedleType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	needle_type = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class NeedleTypeLive(NeedleType):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='NeedleTypelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='NeedleTypelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class NeedleTypeTemp(NeedleType):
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


class NeedleTypeHistory(NeedleType):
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



class NeedleTypeAudit(NeedleType):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='NeedleType_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='NeedleType_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Dialyzer(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialyzer = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialyzerLive(Dialyzer):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='Dialyzerlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Dialyzerlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialyzerTemp(Dialyzer):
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


class DialyzerHistory(Dialyzer):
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



class DialyzerAudit(Dialyzer):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Dialyzer_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Dialyzer_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Rating(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	rating = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class RatingLive(Rating):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='Ratinglive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Ratinglive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class RatingTemp(Rating):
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


class RatingHistory(Rating):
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



class RatingAudit(Rating):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Rating_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Rating_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Anticoagulation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	anticoagulation_name = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class AnticoagulationLive(Anticoagulation):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='Anticoagulationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Anticoagulationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class AnticoagulationTemp(Anticoagulation):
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


class AnticoagulationHistory(Anticoagulation):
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



class AnticoagulationAudit(Anticoagulation):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Anticoagulation_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Anticoagulation_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class HeparinType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	heparine_name = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class HeparinTypeLive(HeparinType):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='HeparinTypelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='HeparinTypelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class HeparinTypeTemp(HeparinType):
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


class HeparinTypeHistory(HeparinType):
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



class HeparinTypeAudit(HeparinType):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='HeparinType_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='HeparinType_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreEquipPreparationMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	name = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
  
class PreEquipPreparationMasterLive(PreEquipPreparationMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PreEquipPreparationMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PreEquipPreparationMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PreEquipPreparationMasterTemp(PreEquipPreparationMaster):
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


class PreEquipPreparationMasterHistory(PreEquipPreparationMaster):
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



class PreEquipPreparationMasterAudit(PreEquipPreparationMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreEquipPreparationMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreEquipPreparationMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class FrequencyMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	frequency_name = models.CharField(max_length=50,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class FrequencyMasterLive(FrequencyMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='FrequencyMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='FrequencyMasterlive_Updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class FrequencyMasterTemp(FrequencyMaster):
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


class FrequencyMasterHistory(FrequencyMaster):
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



class FrequencyMasterAudit(FrequencyMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='FrequencyMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='FrequencyMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysisDayMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialysis_day1 = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialysisDayMasterLive(DialysisDayMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialysisDayMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialysisDayMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialysisDayMasterTemp(DialysisDayMaster):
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


class DialysisDayMasterHistory(DialysisDayMaster):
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



class DialysisDayMasterAudit(DialysisDayMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialysisDayMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialysisDayMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class WeeklyFrequency(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	weekly_frequency = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True

class WeeklyFrequencyLive(WeeklyFrequency):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='WeeklyFrequencylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='WeeklyFrequencylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class WeeklyFrequencyTemp(WeeklyFrequency):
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


class WeeklyFrequencyHistory(WeeklyFrequency):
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



class WeeklyFrequencyAudit(WeeklyFrequency):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='WeeklyFrequency_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='WeeklyFrequency_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysisMembraneMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	dialysis_membrance = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True

class DialysisMembraneMasterLive(DialysisMembraneMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DialysisMembraneMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DialysisMembraneMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DialysisMembraneMasterTemp(DialysisMembraneMaster):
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


class DialysisMembraneMasterHistory(DialysisMembraneMaster):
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



class DialysisMembraneMasterAudit(DialysisMembraneMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DialysisMembraneMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DialysisMembraneMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class WardName(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	ward_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class WardNameLive(WardName):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    ward_name = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='WardNamelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='WardNamelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class WardNameTemp(WardName):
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


class WardNameHistory(WardName):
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



class WardNameAudit(WardName):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='WardName_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='WardName_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class NursingStationCounter(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	counter_name = models.CharField(max_length=100,unique=False ,)
	inactive = models.BooleanField()
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class NursingStationCounterLive(NursingStationCounter):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    counter_name = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='NursingStationCounterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='NursingStationCounterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class NursingStationCounterTemp(NursingStationCounter):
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


class NursingStationCounterHistory(NursingStationCounter):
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



class NursingStationCounterAudit(NursingStationCounter):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='NursingStationCounter_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='NursingStationCounter_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class FloorMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing_name')
	floor_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
  
class FloorMasterLive(FloorMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    floor_name = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='FloorMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='FloorMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class FloorMasterTemp(FloorMaster):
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


class FloorMasterHistory(FloorMaster):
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



class FloorMasterAudit(FloorMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='FloorMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='FloorMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BillingGroupTariffLink(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	tariff = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff')
	billing_group_name = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_billing_group_name')
	inactive = models.BooleanField()

	class Meta:
		abstract = True

class BillingGroupTariffLinkLive(BillingGroupTariffLink):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BillingGroupTariffLinklive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BillingGroupTariffLinklive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code




class BillingGroupTariffLinkTemp(BillingGroupTariffLink):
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

class BillingGroupTariffLinkHistory(BillingGroupTariffLink):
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



class BillingGroupTariffLinkAudit(BillingGroupTariffLink):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BillingGroupTariffLink_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BillingGroupTariffLink_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BranchMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	group_id = models.ForeignKey('master.GroupMasterLive', on_delete=models.CASCADE, related_name='%(class)s_group_id')
	branch_id = models.IntegerField(primary_key=False ,)
	branch_name = models.CharField(max_length=200,)
	branch_type = models.CharField(max_length=200,choices=[('HOSPITAL', 'Hospital'), ('CLINIC', 'Clinic'), ('PHARMACY', 'Pharmacy'), ('LAB', 'Lab')],)

	class Meta:
		abstract = True

class BranchMasterLive(BranchMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BranchMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BranchMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class BranchMasterTemp(BranchMaster):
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


class BranchMasterHistory(BranchMaster):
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



class BranchMasterAudit(BranchMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BranchMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BranchMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CannulationNurse(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	nurse_name = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')

	class Meta:
		abstract = True

class CannulationNurseLive(CannulationNurse):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CannulationNurselive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CannulationNurselive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class CannulationNurseTemp(CannulationNurse):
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


class CannulationNurseHistory(CannulationNurse):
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



class CannulationNurseAudit(CannulationNurse):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CannulationNurse_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CannulationNurse_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CompanySetting(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	name = models.CharField(max_length=100,)
	email_id = models.EmailField()
	phone_no = models.PositiveBigIntegerField()
	doctor_sign = models.CharField(max_length=3,choices=[('Yes', 'Yes'), ('No', 'No')],default="No", )
	head_office_location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_head_office_location')

	class Meta:
		abstract = True

class CompanySettingLive(CompanySetting):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CompanySettinglive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CompanySettinglive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.head_office_location.location_name


class CompanySettingTemp(CompanySetting):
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


class CompanySettingHistory(CompanySetting):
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



class CompanySettingAudit(CompanySetting):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CompanySetting_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CompanySetting_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class LocationLogoMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_location')
	header_logo = models.ImageField(upload_to="logos/header/", blank=True, null=True,)
	footer_logo = models.ImageField(upload_to="logos/footer/", blank=True, null=True,)
	report_logo = models.ImageField(upload_to="logos/report/", blank=True, null=True,)
	location_logo = models.ImageField(upload_to="logos/location/", blank=True, null=True,)

	class Meta:
		abstract = True

class LocationLogoMasterLive(LocationLogoMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='LocationLogoMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LocationLogoMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class LocationLogoMasterTemp(LocationLogoMaster):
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


class LocationLogoMasterHistory(LocationLogoMaster):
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



class LocationLogoMasterAudit(LocationLogoMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='LocationLogoMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='LocationLogoMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class TPAMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	tpa_name = models.CharField(max_length=100,blank=True, null=True ,)
	description = models.CharField(max_length=100,)
	comment = models.TextField(blank=True, null=True,)
	con_person_name = models.CharField(max_length=100,blank=True, null=True ,)
	email_id = models.EmailField(blank=True, null=True,)
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')

	class Meta:
		abstract = True

class TPAMasterLive(TPAMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='TPAMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TPAMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class TPAMasterTemp(TPAMaster):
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


class TPAMasterHistory(TPAMaster):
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



class TPAMasterAudit(TPAMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TPAMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TPAMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class StateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	country = models.ForeignKey('master.CountryMasterLive', on_delete=models.CASCADE, related_name='%(class)s_country')
	state = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class StateMasterLive(StateMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='StateMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='StateMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.state


class StateMasterTemp(StateMaster):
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


class StateMasterHistory(StateMaster):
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



class StateMasterAudit(StateMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='StateMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='StateMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ServiceMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True ,)
	service_name = models.CharField(max_length=100,blank=True, null=True ,)
	service_category = models.ForeignKey('master.ServiceCategoryLive', on_delete=models.CASCADE, related_name='%(class)s_service_category',blank=True, null=True)
	service_sub_category = models.ForeignKey('master.ServiceSubCategoryLive', on_delete=models.CASCADE, related_name='%(class)s_service_sub_category',blank=True, null=True)
	service_department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_service_department',blank=True, null=True)
	service_sub_department = models.ForeignKey('master.ServiceSubDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_service_sub_department',blank=True, null=True)
	service_title = models.CharField(max_length=100,blank=True, null=True )
	service_short_name = models.CharField(max_length=100,blank=True, null=True )
	unit = models.IntegerField(blank=True, null=True ,)
	consent = models.BooleanField(blank=True, null=True ,)
	consent_name = models.CharField(max_length=100,blank=True, null=True ,)
	ipd = models.BooleanField(blank=True, null=True )
	nursing_charges = models.BooleanField(blank=True, null=True )
	opd = models.BooleanField(blank=True, null=True )
	preventing_health_check_up = models.BooleanField(blank=True, null=True )
	discount = models.BooleanField(blank=True, null=True )
	outsource = models.BooleanField(blank=True, null=True )
	emergency = models.BooleanField(blank=True, null=True )
	emergency_percentage = models.FloatField(blank=True, null=True,)
	tally_ledger = models.BooleanField(blank=True, null=True )
	inactive = models.BooleanField(blank=True, null=True )
	due_not_allowed = models.BooleanField(blank=True, null=True )
	is_procedure = models.BooleanField(blank=True, null=True )
	editable_serv_charge = models.BooleanField(blank=True, null=True )
	service_type = models.CharField(max_length=100,choices=[('ipd_package', 'Ipd_package'), ('opd_package', 'Opd_package'), ('Both', 'Both')],blank=True, null=True )
	card_discount_per = models.FloatField(blank=True, null=True,)
	billing_group_service_code = models.CharField(max_length=100,blank=True, null=True ,)
	charges = models.FloatField(blank=True, null=True,default="0.0", )

	class Meta:
		abstract = True



class ServiceMasterLive(ServiceMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ServiceMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ServiceMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.service_name or self.service_title or str(self.code)




class ServiceMasterTemp(ServiceMaster):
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


class ServiceMasterHistory(ServiceMaster):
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



class ServiceMasterAudit(ServiceMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ServiceMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ServiceMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class RoomMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing_name')
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
	room_number = models.CharField(max_length=40,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
  
class RoomMasterLive(RoomMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='RoomMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='RoomMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class RoomMasterTemp(RoomMaster):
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


class RoomMasterHistory(RoomMaster):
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



class RoomMasterAudit(RoomMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='RoomMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='RoomMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class DoctorTable(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    doctor_name = models.CharField(max_length=100,)
    # doctor_belongs_to = models.ForeignKey('master.BranchMasterLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_belongs_to')
    doctor_belongs_to = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='%(class)s_doctor_belongs_to',null=True, blank=True)
    doctor_email_address = models.EmailField()
    doctor_phone_no = models.PositiveIntegerField(blank=True,null=True)
    doctor_profile_image = models.ImageField(upload_to="images/", blank=True, null=True,)
    doctor_sign_image = models.ImageField(upload_to="images/", blank=True, null=True,)
    doctor_appointment = models.DateField(blank=True, null=True,)
    doctor_address = models.TextField(blank=True, null=True,)
    doctor_location = models.TextField(blank=True, null=True,)
    doctor_date_of_birth = models.DateField(blank=True, null=True,)
    cleanical_department = models.ForeignKey('master.ClinicalDepartmentLive',on_delete=models.SET_NULL, related_name='%(class)s_doctor_department',blank=True, null=True)
    doctor_department = models.CharField(max_length=100,null=True,blank=True)
    doctor_fee = models.FloatField(blank=True, null=True,default="0.0", )
    doctor_registration_no = models.CharField(max_length=200,blank=True, null=True ,)
    registration_expire_date = models.DateField(blank=True, null=True,)
    doctor_register_by = models.CharField(max_length=200,blank=True, null=True ,)
    location = models.ForeignKey('master.LocationMasterLive', on_delete=models.SET_NULL,blank=True,null=True, related_name='%(class)s_location')
    doctor_online_fee = models.FloatField(blank=True, null=True,default="0.0", )
    experience = models.CharField(max_length=100,null=True,blank=True)
    language = models.CharField(max_length=100,null=True,blank=True)
    doctor_qualification = models.TextField(blank=True, null=True,)
    doctor_about = models.TextField(blank=True, null=True,)

    class Meta:
        abstract = True


class DoctorTableLive(DoctorTable):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DoctorTablelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DoctorTablelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    


    def __str__(self):
        return self.doctor_name




class DoctorTableTemp(DoctorTable):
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


class DoctorTableHistory(DoctorTable):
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



class DoctorTableAudit(DoctorTable):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DoctorTable_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DoctorTable_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ReportSetting(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	company_name = models.ForeignKey('master.CompanySettingLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_company_name')
	report_id = models.CharField(max_length=100,blank=True, null=True ,)
	doctor_sign = models.CharField(max_length=3,choices=[('Yes', 'Yes'), ('No', 'No')],default="No", )
	old_report_doctor_sign = models.CharField(max_length=3,blank=True, null=True ,choices=[('Yes', 'Yes'), ('No', 'No')],default="Yes", )
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_location')

	class Meta:
		abstract = True

class ReportSettingLive(ReportSetting):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ReportSettinglive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ReportSettinglive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ReportSettingTemp(ReportSetting):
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


class ReportSettingHistory(ReportSetting):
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



class ReportSettingAudit(ReportSetting):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ReportSetting_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ReportSetting_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DistrictMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	state = models.ForeignKey('master.StateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_state')
	district = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class DistrictMasterLive(DistrictMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DistrictMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DistrictMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    

    def __str__(self):
        return self.district


class DistrictMasterTemp(DistrictMaster):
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


class DistrictMasterHistory(DistrictMaster):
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



class DistrictMasterAudit(DistrictMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DistrictMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DistrictMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdPackageMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	package_name = models.CharField(max_length=50 , blank=True, null=True) 
	package_amount = models.FloatField(blank=True, null=True,)
	service_department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_department')
	service_sub_department = models.ForeignKey('master.ServiceSubDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_sub_department')
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class OpdPackageMasterLive(OpdPackageMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OpdPackageMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OpdPackageMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OpdPackageMasterTemp(OpdPackageMaster):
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


class OpdPackageMasterHistory(OpdPackageMaster):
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



class OpdPackageMasterAudit(OpdPackageMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdPackageMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdPackageMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdPackageService(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	package_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_package_name')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	service_department = models.CharField(max_length=50,blank=True, null=True)
	service_sub_department = models.CharField(max_length=50,blank=True, null=True)
	description = models.TextField(blank=True, null=True,)
	class Meta:
		abstract = True

class OpdPackageServiceLive(OpdPackageService):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OpdPackageServicelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OpdPackageServicelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OpdPackageServiceTemp(OpdPackageService):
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


class OpdPackageServiceHistory(OpdPackageService):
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



class OpdPackageServiceAudit(OpdPackageService):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdPackageService_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdPackageService_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ProfileMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	profile_name = models.CharField(max_length=100)
	profile_amount = models.FloatField(blank=True, null=True,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class ProfileMasterLive(ProfileMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ProfileMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ProfileMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ProfileMasterTemp(ProfileMaster):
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


class ProfileMasterHistory(ProfileMaster):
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



class ProfileMasterAudit(ProfileMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ProfileMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ProfileMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class RadiologyTemplateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE)
	content = models.TextField()

	class Meta:
		abstract = True

class RadiologyTemplateMasterLive(RadiologyTemplateMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='RadiologyTemplateMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='RadiologyTemplateMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class RadiologyTemplateMasterTemp(RadiologyTemplateMaster):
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


class RadiologyTemplateMasterHistory(RadiologyTemplateMaster):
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



class RadiologyTemplateMasterAudit(RadiologyTemplateMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='RadiologyTemplateMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='RadiologyTemplateMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


from laboratory.models import *
class ServiceTest(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    test_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_test_name')
    infant_range = models.CharField(max_length=100,blank=True, null=True ,)
    chield_range = models.CharField(max_length=100,blank=True, null=True ,)
    male_range = models.CharField(max_length=100,blank=True, null=True ,)
    female_range = models.CharField(max_length=100,blank=True, null=True ,)
    units = models.CharField(max_length=100,)
    sample_type = models.ForeignKey("master.SampleMasterLive",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='%(class)s_sample_type',
    )
    tube_type = models.ForeignKey(
        "laboratory.TubeTypeMaster",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='%(class)s_tube_type',
    )
    methodology = models.CharField(max_length=100,)

    class Meta:
        abstract = True



class ServiceTestLive(ServiceTest):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ServiceTestlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ServiceTestlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ServiceTestTemp(ServiceTest):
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


class ServiceTestHistory(ServiceTest):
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



class ServiceTestAudit(ServiceTest):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ServiceTest_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ServiceTest_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AdmissionWardType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
	room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
	ward_type = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class AdmissionWardTypeLive(AdmissionWardType):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    ward_type = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='AdmissionWardTypelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='AdmissionWardTypelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.ward_type


class AdmissionWardTypeTemp(AdmissionWardType):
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


class AdmissionWardTypeHistory(AdmissionWardType):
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



class AdmissionWardTypeAudit(AdmissionWardType):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AdmissionWardType_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AdmissionWardType_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DoctorScheduleTable(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	select_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_select_doctor01')
	doctor_schedule_date = models.DateField(null=True,blank=True)
	doctor_schedule_start_time = models.TimeField()
	doctor_schedule_end_time = models.TimeField()
	average_consulting_time = models.TimeField()

	class Meta:
		abstract = True
  
  

class DoctorScheduleTableLive(DoctorScheduleTable):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DoctorScheduleTablelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DoctorScheduleTablelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DoctorScheduleTableTemp(DoctorScheduleTable):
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


class DoctorScheduleTableHistory(DoctorScheduleTable):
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



class DoctorScheduleTableAudit(DoctorScheduleTable):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DoctorScheduleTable_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DoctorScheduleTable_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
    


class CityMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	district = models.ForeignKey('master.DistrictMasterLive', on_delete=models.CASCADE, related_name='%(class)s_district')
	city = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class CityMasterLive(CityMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CityMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CityMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.city


class CityMasterTemp(CityMaster):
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


class CityMasterHistory(CityMaster):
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



class CityMasterAudit(CityMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CityMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CityMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdPackageServiceMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	package_id = models.CharField(max_length=100,)
	package_name = models.ForeignKey('master.OpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package_name')
	total_services = models.IntegerField()
	before_total_amt = models.FloatField()
	total_discount = models.FloatField()
	after_total_amt = models.FloatField()

	class Meta:
		abstract = True

class OpdPackageServiceMainLive(OpdPackageServiceMain):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OpdPackageServiceMainlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TOpdPackageServiceMainlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    

    def __str__(self):
        return self.code


class OpdPackageServiceMainTemp(OpdPackageServiceMain):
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


class OpdPackageServiceMainHistory(OpdPackageServiceMain):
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



class OpdPackageServiceMainAudit(OpdPackageServiceMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdPackageServiceMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdPackageServiceMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdPackageServiceTemp_temp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	package_id = models.CharField(max_length=100,)
	package_name = models.ForeignKey('master.OpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package_name')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	quantity = models.IntegerField()
	discount = models.FloatField()
	rate = models.FloatField()
	net_amount = models.FloatField()

	class Meta:
		abstract = True

class OpdPackageServiceTempLive(OpdPackageServiceTemp_temp):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OpdPackageServiceTemplive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OpdPackageServiceTemplive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OpdPackageServiceTempTemp(OpdPackageServiceTemp_temp):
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


class OpdPackageServiceTempHistory(OpdPackageServiceTemp_temp):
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



class OpdPackageServiceTempAudit(OpdPackageServiceTemp_temp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdPackageServiceTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdPackageServiceTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class LabTemplateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	profile_name = models.ForeignKey('master.ProfileMasterLive', on_delete=models.CASCADE, related_name='%(class)s_profile_name')
	content = models.TextField()

	class Meta:
		abstract = True

class LabTemplateMasterLive(LabTemplateMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='LabTemplateMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LabTemplateMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class LabTemplateMasterTemp(LabTemplateMaster):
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


class LabTemplateMasterHistory(LabTemplateMaster):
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



class LabTemplateMasterAudit(LabTemplateMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='LabTemplateMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='LabTemplateMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ProfileService(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    profile_id = models.CharField(max_length=100,)
    profile_name = models.ForeignKey('master.ProfileMasterLive', on_delete=models.CASCADE, related_name='%(class)s_profile_name',blank=True, null=True)
    service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name',blank=True, null=True)
    infant_range = models.CharField(max_length=100,blank=True, null=True ,)
    child_range = models.CharField(max_length=100,blank=True, null=True ,)
    male_range = models.CharField(max_length=100,blank=True, null=True ,)
    female_range = models.CharField(max_length=100,blank=True, null=True ,)
    units = models.CharField(max_length=100,blank=True, null=True ,)
    outsource = models.BooleanField(default=False, )
    tariff_id = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_id',blank=True, null=True)
 

    class Meta:
        abstract = True

class ProfileServiceLive(ProfileService):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ProfileServicelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ProfileServicelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ProfileServiceTemp(ProfileService):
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


class ProfileServiceHistory(ProfileService):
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



class ProfileServiceAudit(ProfileService):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ProfileService_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ProfileService_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ProfileServiceMain(models.Model):
    profile = models.ForeignKey(ProfileMasterLive, on_delete=models.CASCADE,
                                related_name='mains', blank=True, null=True)
    service_department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE,
                                            blank=True, null=True,
                                            related_name='profile_service_mains')
    service_sub_department = models.ForeignKey('master.ServiceSubDepartmentLive', on_delete=models.CASCADE,
                                                blank=True, null=True,
                                                related_name='profile_service_mains_sub')
    tariff_id = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_id',blank=True, null=True)

    total_services = models.PositiveIntegerField(blank=True, null=True)
    outsource = models.BooleanField(default=False)

    def __str__(self):
        profile_name = self.profile.profile_name if self.profile else "N/A"
        department_name = self.service_department if self.service_department else "N/A"
        return f"{profile_name} - {department_name}"


class AdmissionWardCate(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
	room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_ward_type')
	category_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class AdmissionWardCateLive(AdmissionWardCate):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    category_name = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='AdmissionWardCatelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='AdmissionWardCatelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.category_name


class AdmissionWardCateTemp(AdmissionWardCate):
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


class AdmissionWardCateHistory(AdmissionWardCate):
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



class AdmissionWardCateAudit(AdmissionWardCate):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AdmissionWardCate_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AdmissionWardCate_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CorporateMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    corporate_id = models.IntegerField()
    corporate_name = models.CharField(max_length=255,unique=False ,)
    valid_upto = models.DateField()
    email_id = models.EmailField()  
    remark = models.CharField(max_length=200,blank=True, null=True ,)
    cash_credit = models.CharField(max_length=30,blank=True, null=True ,choices=[('Cash', 'Cash'), ('Credit', 'Credit')],)
    inactive = models.BooleanField()
    office_location_name = models.CharField(max_length=200,)
    auth_person = models.CharField(max_length=200,)
    designation = models.ForeignKey('master.DesignationLive', on_delete=models.CASCADE, related_name='%(class)s_designation')
    address = models.TextField()
    city = models.ForeignKey('master.CityMasterLive', on_delete=models.CASCADE, related_name='%(class)s_city')
    pin_code = models.IntegerField()
    fax = models.CharField(max_length=100,blank=True, null=True ,)
    phone_no = models.BigIntegerField(blank=True, null=True ,)
    tpa_name = models.ManyToManyField('master.TPAMasterLive',blank=True)
    class Meta:
        abstract = True

class CorporateMasterLive(CorporateMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    corporate_name = models.CharField(max_length=255,unique=True ,)
    created_by = models.ForeignKey(User, related_name='CorporateMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CorporateMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.corporate_name



class CorporateMasterTemp(CorporateMaster):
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

class CorporateMasterHistory(CorporateMaster):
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

class CorporateMasterAudit(CorporateMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CorporateMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CorporateMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BedMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing_name')
    floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
    room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
    bed_no = models.CharField(max_length=30,)
    ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_ward_type')
    ward_category = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, related_name='%(class)s_ward_category')
    bed_location = models.CharField(max_length=100,choices=[('WINDOWS SIDE', 'Windows side'), ('CENTER', 'Center'), ('LEFT SIDE', 'Left side'), ('RIGHT SIDE', 'Right side')],)
    status = models.CharField(max_length=100,choices=[('Active', 'Active'), ('Inactive', 'Inactive'), ('occupied', 'Occupied'), ('un_occupied', 'Un_occupied')],default="Active",null=True,blank=True)
    description = models.TextField(blank=True, null=True,)

    class Meta:
        abstract = True

class BedMasterLive(BedMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BedMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BedMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class BedMasterTemp(BedMaster):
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


class BedMasterHistory(BedMaster):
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



class BedMasterAudit(BedMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BedMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BedMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IpdPackageMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	package_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_package_name')
	department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_department')
	req_ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_type')
	req_ward_cate = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_cate')
	package_amount = models.FloatField(default="0.0", )
	duration = models.IntegerField()
	status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class IpdPackageMasterLive(IpdPackageMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='IpdPackageMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class IpdPackageMasterTemp(IpdPackageMaster):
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


class IpdPackageMasterHistory(IpdPackageMaster):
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



class IpdPackageMasterAudit(IpdPackageMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IpdPackageMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ProfileChargeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	tariff_id = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_id',blank=True, null=True)
	profile_id = models.ForeignKey('master.ProfileMasterLive', on_delete=models.CASCADE,blank=True, null=True)
	profile_charge = models.CharField(max_length=50,)
	applicable_date = models.DateField()
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_type')
	ward_category = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_category')
	service_category = models.ForeignKey('master.ServiceCategoryLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_category')
	service_sub_category = models.ForeignKey('master.ServiceSubCategoryLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_sub_category')
	desc = models.CharField(max_length=100,blank=True, null=True ,)
	ipd_opd = models.CharField(max_length=100,blank=True, null=True ,)    
	inactive = models.BooleanField(blank=True, null=True,default=False, )

	class Meta:
		abstract = True



class ProfileChargeMasterLive(ProfileChargeMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ProfileChargeMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ProfileChargeMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ProfileChargeMasterTemp(ProfileChargeMaster):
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


class ProfileChargeMasterHistory(ProfileChargeMaster):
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



class ProfileChargeMasterAudit(ProfileChargeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ProfileChargeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ProfileChargeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class RoomDefination(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_ward_type')
	ward_name = models.ForeignKey('master.WardNameLive', on_delete=models.CASCADE, related_name='%(class)s_ward_name')
	ward_cate = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, related_name='%(class)s_ward_cate')
	wing = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing')
	floor = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor')
	department = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_department')
	nursing_counter = models.ForeignKey('master.NursingStationCounterLive', on_delete=models.CASCADE, related_name='%(class)s_nursing_counter')
	room_no = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_no')
	gender = models.ForeignKey('master.GenderMasterLive', on_delete=models.CASCADE, related_name='%(class)s_gender')
	bed_charge_not_applicable = models.BooleanField()
	inactive = models.BooleanField()

	class Meta:
		abstract = True

class RoomDefinationLive(RoomDefination):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='RoomDefinationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='RoomDefinationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class RoomDefinationTemp(RoomDefination):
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


class RoomDefinationHistory(RoomDefination):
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



class RoomDefinationAudit(RoomDefination):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='RoomDefination_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='RoomDefination_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ServiceChargeMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    tariff_name = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_name',blank=True, null=True)
    service_service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_service',blank=True, null=True)
    service_charge = models.FloatField(default="0", )
    applicable_date = models.DateField()
    ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_type')
    ward_category = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_category')
    desc = models.CharField(max_length=100,blank=True, null=True ,)
    ipd_opd = models.CharField(max_length=100,blank=True, null=True ,choices=[('IPD', 'Ipd'), ('OPD', 'Opd'),('BOTH', 'Both')],)
    inactive = models.BooleanField(blank=True, null=True,default=False, )
    location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
    insurance_claimable_percent = models.FloatField(blank=True, null=True) 
    class Meta:
        abstract = True

class ServiceChargeMasterLive(ServiceChargeMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ServiceChargeMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ServiceChargeMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return str(self.service_service)


class ServiceChargeMasterTemp(ServiceChargeMaster):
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


class ServiceChargeMasterHistory(ServiceChargeMaster):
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



class ServiceChargeMasterAudit(ServiceChargeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ServiceChargeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ServiceChargeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BillingGroupCorporateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	corporate_name = models.ForeignKey('master.CorporateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_corporate_name')
	biiling_group = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_biiling_group')
	inactive = models.BooleanField()

	class Meta:
		abstract = True

class BillingGroupCorporateMasterLive(BillingGroupCorporateMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BillingGroupCorporateMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BillingGroupCorporateMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class BillingGroupCorporateMasterTemp(BillingGroupCorporateMaster):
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


class BillingGroupCorporateMasterHistory(BillingGroupCorporateMaster):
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



class BillingGroupCorporateMasterAudit(BillingGroupCorporateMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BillingGroupCorporateMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BillingGroupCorporateMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IpdPackageMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package')
	duration = models.IntegerField()
	status = models.CharField(max_length=50,)
	refernce_id = models.CharField(max_length=50,)

	class Meta:
		abstract = True

class IpdPackageMainLive(IpdPackageMain):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='IpdPackageMainlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageMainlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class IpdPackageMainTemp(IpdPackageMain):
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


class IpdPackageMainHistory(IpdPackageMain):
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



class IpdPackageMainAudit(IpdPackageMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IpdPackageMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IpdPackageSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	ipd_package_main = models.ForeignKey('master.IpdPackageMainLive', on_delete=models.CASCADE, related_name='%(class)s_ipd_package_main')
	package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package')
	service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service')
	medicine = models.ForeignKey('master.InventoryItemMasterLive', on_delete=models.CASCADE, blank=True, null=True, related_name='%(class)s_medicine')
	bed_charge = models.ForeignKey('master.BedChargeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bed_charge')
	qty = models.IntegerField()
	discount = models.FloatField(default="0.0", )
	rate = models.FloatField(default="0.0", )
	net_amount = models.FloatField(default="0.0", )

	class Meta:
		abstract = True

class IpdPackageSubLive(IpdPackageSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='IpdPackageSublive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class IpdPackageSubTemp(IpdPackageSub):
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


class IpdPackageSubHistory(IpdPackageSub):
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



class IpdPackageSubAudit(IpdPackageSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IpdPackageSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IpdPackageTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package')
	service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service')
	qty = models.IntegerField()
	discount = models.FloatField(default="0.0", )
	rate = models.FloatField(default="0.0", )
	net_amount = models.FloatField(default="0.0", )

	class Meta:
		abstract = True

class IpdPackageTempLive(IpdPackageTemp):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='IpdPackageTemplive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageTemplive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class IpdPackageTempTemp(IpdPackageTemp):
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


class IpdPackageTempHistory(IpdPackageTemp):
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



class IpdPackageTempAudit(IpdPackageTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IpdPackageTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IpdPackageTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class HolidayMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	holiday_id = models.IntegerField(blank=True, null=True,)
	holiday_type = models.CharField(max_length=200,)
	holiday_date = models.DateField()
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class HolidayMasterLive(HolidayMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='HolidayMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='HolidayMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class HolidayMasterTemp(HolidayMaster):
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


class HolidayMasterHistory(HolidayMaster):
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



class HolidayMasterAudit(HolidayMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='HolidayMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='HolidayMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class WardType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	ward_type = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class WardTypeLive(WardType):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='WardTypelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='WardTypelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class WardTypeTemp(WardType):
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


class WardTypeHistory(WardType):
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



class WardTypeAudit(WardType):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='WardType_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='WardType_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ShiftMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	shift_name = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class ShiftMasterLive(ShiftMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ShiftMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ShiftMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ShiftMasterTemp(ShiftMaster):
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


class ShiftMasterHistory(ShiftMaster):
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



class ShiftMasterAudit(ShiftMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ShiftMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ShiftMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DiagnosisMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	diagnosis_id = models.IntegerField(unique=False ,)
	diagnosis_name = models.CharField(max_length=200,unique=False ,)
	icd_10_code = models.CharField(max_length=50,)
	icd_11_code = models.CharField(max_length=50,)

	class Meta:
		abstract = True

class DiagnosisMasterLive(DiagnosisMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    diagnosis_id = models.IntegerField(unique=True ,)
    diagnosis_name = models.CharField(max_length=200,unique=True ,)
    created_by = models.ForeignKey(User, related_name='DiagnosisMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DiagnosisMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DiagnosisMasterTemp(DiagnosisMaster):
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


class DiagnosisMasterHistory(DiagnosisMaster):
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



class DiagnosisMasterAudit(DiagnosisMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DiagnosisMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DiagnosisMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BedLocation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	location_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class BedLocationLive(BedLocation):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    location_name = models.CharField(max_length=100,unique=True ,)
    created_by = models.ForeignKey(User, related_name='BedLocationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BedLocationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class BedLocationTemp(BedLocation):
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


class BedLocationHistory(BedLocation):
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



class BedLocationAudit(BedLocation):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BedLocation_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BedLocation_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ProlongedBleedingAtPuncturedSites(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	prolonged = models.CharField(max_length=60,)
	description = models.TextField()

	class Meta:
		abstract = True

class ProlongedBleedingAtPuncturedSitesLive(ProlongedBleedingAtPuncturedSites):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ProlongedBleedingAtPuncturedSiteslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ProlongedBleedingAtPuncturedSiteslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ProlongedBleedingAtPuncturedSitesTemp(ProlongedBleedingAtPuncturedSites):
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


class ProlongedBleedingAtPuncturedSitesHistory(ProlongedBleedingAtPuncturedSites):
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



class ProlongedBleedingAtPuncturedSitesAudit(ProlongedBleedingAtPuncturedSites):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ProlongedBleedingAtPuncturedSites_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ProlongedBleedingAtPuncturedSites_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BankMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	bank_id = models.IntegerField()
	bank_name = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class BankMasterLive(BankMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='BankMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='BankMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class BankMasterTemp(BankMaster):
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


class BankMasterHistory(BankMaster):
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



class BankMasterAudit(BankMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BankMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BankMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class MostCommonDocumentTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	document_type = models.CharField(max_length=200,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class MostCommonDocumentTypeMasterLive(MostCommonDocumentTypeMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='MostCommonDocumentTypeMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='MostCommonDocumentTypeMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class MostCommonDocumentTypeMasterTemp(MostCommonDocumentTypeMaster):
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


class MostCommonDocumentTypeMasterHistory(MostCommonDocumentTypeMaster):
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



class MostCommonDocumentTypeMasterAudit(MostCommonDocumentTypeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='MostCommonDocumentTypeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='MostCommonDocumentTypeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class VolumeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	volume = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class VolumeMasterLive(VolumeMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='VolumeMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='VolumeMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class VolumeMasterTemp(VolumeMaster):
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


class VolumeMasterHistory(VolumeMaster):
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



class VolumeMasterAudit(VolumeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='VolumeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='VolumeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InsDocument(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	doc_name = models.CharField(max_length=100,)
	description = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class InsDocumentLive(InsDocument):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='InsDocumentlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='InsDocumentlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class InsDocumentTemp(InsDocument):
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


class InsDocumentHistory(InsDocument):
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



class InsDocumentAudit(InsDocument):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InsDocument_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InsDocument_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PatientTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	patient_type = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class PatientTypeMasterLive(PatientTypeMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PatientTypeMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientTypeMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PatientTypeMasterTemp(PatientTypeMaster):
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


class PatientTypeMasterHistory(PatientTypeMaster):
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



class PatientTypeMasterAudit(PatientTypeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PatientTypeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PatientTypeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class SampleMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	sample_name = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class SampleMasterLive(SampleMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SampleMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SampleMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class SampleMasterTemp(SampleMaster):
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


class SampleMasterHistory(SampleMaster):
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



class SampleMasterAudit(SampleMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SampleMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SampleMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class WardCategory(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	category = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class WardCategoryLive(WardCategory):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='WardCategorylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='WardCategorylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class WardCategoryTemp(WardCategory):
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


class WardCategoryHistory(WardCategory):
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



class WardCategoryAudit(WardCategory):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='WardCategory_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='WardCategory_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status




#maniii

class TemporaryAccessMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	name = models.CharField(max_length=100,)
	description = models.TextField()

	class Meta:
		abstract = True

class TemporaryAccessMasterLive(TemporaryAccessMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='TemporaryAccessMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TemporaryAccessMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class TemporaryAccessMasterTemp(TemporaryAccessMaster):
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


class TemporaryAccessMasterHistory(TemporaryAccessMaster):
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



class TemporaryAccessMasterAudit(TemporaryAccessMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TemporaryAccessMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TemporaryAccessMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class PostEquipPreparationMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	post_equip_name = models.CharField(max_length=100,)
	description = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class PostEquipPreparationMasterLive(PostEquipPreparationMaster):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PostEquipPreparationMasterlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PostEquipPreparationMasterlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PostEquipPreparationMasterTemp(PostEquipPreparationMaster):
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


class PostEquipPreparationMasterHistory(PostEquipPreparationMaster):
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
class PostEquipPreparationMasterAudit(PostEquipPreparationMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp'))
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PostEquipPreparationMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PostEquipPreparationMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class PostEquipPreparation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
	post_preparation = models.ManyToManyField('master.PostEquipPreparationMasterLive', related_name='%(class)s_post_preparation')

	class Meta:
		abstract = True

class PostEquipPreparationLive(PostEquipPreparation):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PostEquipPreparationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PostEquipPreparationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PostEquipPreparationTemp(PostEquipPreparation):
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


class PostEquipPreparationHistory(PostEquipPreparation):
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



class PostEquipPreparationAudit(PostEquipPreparation):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PostEquipPreparation_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PostEquipPreparation_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DialysisDishchargeMedicine(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
    main_id=models.ForeignKey('nephrology.PostDialysisDischargeSheetLive',on_delete=models.CASCADE, blank=True, null=True)
    med_name=models.CharField(max_length=100,null=True,blank=True)
    dosage=models.CharField(max_length=100,null=True,blank=True)

class DialysisPrescription(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
    main_id=models.ForeignKey('nephrology.PostDialysisDischargeSheetLive',on_delete=models.CASCADE, blank=True, null=True)
    namw1=models.CharField(max_length=100, blank=True, null=True)
    name2=models.CharField(max_length=100, blank=True, null=True)

class PostDialysisDishchargeMedicine(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
    main_id=models.ForeignKey('nephrology.PostDialysisDischargeSheetLive',on_delete=models.CASCADE, blank=True, null=True)
    post_med_name=models.ForeignKey('master.InventoryItemMasterLive',on_delete=models.CASCADE,null=True,blank=True)
    outs_ource_med_name=models.CharField(max_length=100,null=True,blank=True)
    
    
    
    
# 27/06 tamil

#==================New models=============


# class Patient(models.Model):
#     uhid = models.CharField(max_length=20, unique=True)
#     first_name = models.CharField(max_length=100)
#     last_name = models.CharField(max_length=100, blank=True)
#     date_of_birth = models.DateField(null=True, blank=True)
#     age = models.IntegerField(null=True, blank=True) 
#     gender = models.CharField(
#         max_length=10,
#         choices=[
#             ('Female', 'Female'),
#             ('Other', 'Other'),
#         ]
#     )
#     phone_number = models.CharField(max_length=20, blank=True)
#     address = models.TextField(blank=True)
#     marital_status = models.CharField(max_length=10, choices=[
#     ('Single', 'Single'),
#     ('Married', 'Married'),
#     ('Divorced', 'Divorced'),
#     ('Widowed', 'Widowed'),], blank=True)
#     occupation = models.CharField(max_length=100, blank=True)

class BasicInfo(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE)
    age = models.IntegerField()
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    height_cm = models.DecimalField(max_digits=5, decimal_places=2)
    bmi = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    bp_systolic = models.IntegerField()
    bp_diastolic = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

class ReproductiveHistory(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE)
    gravida = models.IntegerField()
    para = models.IntegerField()
    abortions = models.IntegerField()
    live_births = models.IntegerField()
    pregnancy_status = models.CharField(max_length=50, choices=[('Pregnant', 'Pregnant'), ('Not Pregnant', 'Not Pregnant'),('Postpartum','Postpartum')])
    last_menstrual_period = models.DateField(null=True, blank=True)
    menstrual_cycle_regular = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)


class MedicalHistory(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE)
    chronic_conditions = models.CharField(max_length=50,choices=[
    ('Diabetes', 'Diabetes'),
    ('Hypertension', 'Hypertension'),
    ('Epilepsy', 'Epilepsy'),('Asthma','Asthma'),('Thyroid Disorder','Thyroid Disorder'),('Heart Disease','Heart Disease'),('Kidney Disease','Kidney Disease'),('Mental Health Condition','Mental Health Condition')
], blank=True, null=True)
    allergies = models.TextField(blank=True)
    prior_pregnancy_complications = models.CharField(max_length=50,choices=[('Gestational Diabetes', 'Gestational Diabetes'),
    ('Preeclampsia', 'Preeclampsia'),('Postpartum Hemorrhage','Postpartum Hemorrhage'),('Eclampsia','Eclampsia'),('Placenta Previa','Placenta Previa'),('Preterm Labor','Preterm Labor')
    ], blank=True, null=True)
    current_medications = models.TextField(blank=True)
    prenatal_supplements = models.TextField(blank=True)
    immunizations = models.CharField(max_length=50,choices=[('Tetanus', 'Tetanus'),
    ('Influenza', 'Influenza'),('Covid19','Covid19'),('Hepatitis B','Hepatitis B'),('Rubella','Rubella')], blank=True, null=True)
    symptoms = models.ManyToManyField('Symptom')
    created_at = models.DateTimeField(auto_now_add=True)

class Lifestyle(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', related_name='EstimateBillSub_created_by',on_delete=models.CASCADE)
    contraception_history = models.CharField(max_length=50,choices=[('Oral Contraceptives', 'Oral Contraceptives'),
    ('IUD', 'IUD'),
    ('Implant', 'Implant'),('Injection','Injection'),('Barrier Methods','Barrier Methods'),('Natural Methods','Natural Methods'),('Sterilization','Sterilization'),('None','None')], blank=True, null=True)
    physical_activity_minutes_per_week = models.IntegerField(blank=True, null=True)
    breast_self_exam_frequency = models.CharField(max_length=50, choices=[('Monthly', 'Monthly'),
    ('Occasionally', 'Occasionally'),
    ('Rarely', 'Rarely'),('Never','Never')], blank=True)
    nutrition_habits = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class SocialFactors(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', related_name='patient_created_by',on_delete=models.CASCADE)
    insurance_status = models.CharField(max_length=50, choices=[('Insured', 'Insured'),
    ('Uninsured', 'Uninsured'),('Government Coverage','Government Coverage'),('Unknown','Unknown')], blank=True)
    employment_status = models.CharField(max_length=50, choices=[('Employed', 'Employed'),
    ('Unemployed', 'Unemployed'),('Student', 'Student'),('Retired','Retired'),('Other','Other')], blank=True)
    education_level = models.CharField(max_length=50, choices=[('None', 'None'),
    ('Primary Education', 'Primary Education'),
    ('Secondary Education', 'Secondary Education'),
    ('Vocational Training', 'Vocational Training'),('University', 'University'),('Postgraduate','Postgraduate')], blank=True)
    distance_to_clinic_km = models.DecimalField(max_digits=5, decimal_places=2)
    menopause_status = models.CharField(max_length=50, choices=[('Pre-menopause', 'Pre-menopause'),('Perimenopause', 'Perimenopause'),
    ('Post-menopause', 'Post-menopause'),('Unknown', 'Unknown')], default='Unknown')
    created_at = models.DateTimeField(auto_now_add=True)

class WomenHealthScreening(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive',related_name='patient_one_created_by', on_delete=models.CASCADE)
    screening_date = models.DateField(auto_now_add=True)
    basic_info = models.OneToOneField(BasicInfo, on_delete=models.CASCADE)
    reproductive_history = models.OneToOneField(ReproductiveHistory, on_delete=models.CASCADE)
    medical_history = models.OneToOneField(MedicalHistory, on_delete=models.CASCADE)
    lifestyle = models.OneToOneField(Lifestyle, on_delete=models.CASCADE)
    social_factors = models.OneToOneField(SocialFactors, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


# class Screening(models.Model):
#     patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='screenings')
#     screening_date = models.DateField(auto_now_add=True)
#     qr_code = models.CharField(max_length=255, blank=True)  
#     age = models.IntegerField()
#     regular_menstrual_cycle = models.BooleanField(null=True, blank=True)
#     last_menstrual_period = models.DateField(null=True, blank=True)
#     pregnancy_status = models.CharField(max_length=20, blank=True)
#     weight = models.FloatField(null=True, blank=True)
#     height = models.FloatField(null=True, blank=True)


class Symptom(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)


class ScreeningSymptom(models.Model):
    screening = models.ForeignKey(MedicalHistory, on_delete=models.CASCADE, related_name='screening_symptoms')
    symptom = models.ForeignKey(Symptom, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class ANCVisit(models.Model):
    RISK_STATUS_CHOICES = [
        ('Normal', 'Normal'),
        ('High Risk', 'High Risk'),
        ('Critical', 'Critical'),
    ]

    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive',related_name='anvc_visit', on_delete=models.CASCADE)
    visit_number = models.IntegerField()
    visit_date = models.DateField()
    gestational_age_weeks = models.IntegerField()
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    bp_systolic = models.IntegerField()
    bp_diastolic = models.IntegerField()
    fundal_height_cm = models.DecimalField(max_digits=5, decimal_places=2)
    fetal_heart_rate_bpm = models.IntegerField()
    ultrasound_performed = models.BooleanField(default=False)

    # Flags
    danger_signs = models.ManyToManyField('DangerSign')
    lab_tests_ordered = models.ManyToManyField('LabTest')
    education_topics = models.ManyToManyField('EducationTopic')

    counseling_provided = models.TextField(blank=True)
    visit_findings = models.TextField(blank=True)
    special_instructions = models.TextField(blank=True)
    next_visit_date = models.DateField(null=True, blank=True)

    risk_status = models.CharField(max_length=20, choices=RISK_STATUS_CHOICES, default='Normal')
    created_at = models.DateTimeField(auto_now_add=True)

class DangerSign(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class LabTest(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class EducationTopic(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)


class PatientEducationContent(models.Model):
    patient_uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive',related_name='patienthistory', on_delete=models.CASCADE)
    content_type = models.CharField(max_length=50, choices=[
        ('Video', 'Video'),
        ('Brochure', 'Brochure'),
        ('Infographic', 'Infographic'),
        ('Article', 'Article'),
        ('Webinar', 'Webinar'),
    ])
    category = models.CharField(max_length=100,choices= [
        ('Prenatal Care', 'Prenatal Care'),
        ('Nutrition', 'Nutrition'),
        ('Mental Health', 'Mental Health'),
        ('Family Planning', 'Family Planning'),
        ('Breastfeeding', 'Breastfeeding'),
        ('Postnatal Care', 'Postnatal Care'),
    ]) 
    content_title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    
    delivery_method = models.CharField(max_length=50, choices=[
        ('SMS', 'SMS'),
        ('Email', 'Email'),
        ('WhatsApp', 'WhatsApp'),
        ('In Person', 'In Person'),
        ('Mobile App', 'Mobile App'),
    ])
    priority_level = models.CharField(max_length=10, choices=[
        ('English', 'English'),
        ('Swahili', 'Swahili'),
        ('Kikuyu', 'Kikuyu'),
        ('Luo', 'Luo'),
    ])
    
    gestational_age_weeks = models.PositiveIntegerField()
    language = models.CharField(max_length=50)
    
    created_at = models.DateTimeField(auto_now_add=True)
    delivered = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.patient_uhid} - {self.content_title}"


class EducationDeliveryLog(models.Model):
    education_content = models.ForeignKey(PatientEducationContent, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=[('Sent', 'Sent'), ('Failed', 'Failed'), ('Pending', 'Pending')])
    delivery_timestamp = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)

# 11/07 tamil

class DoctorScheduleTimeTable(models.Model):
    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]

    CONSULTATION_TYPE_CHOICES = [
        ('Online', 'Online'),
        ('In-Person', 'In-Person'),
        ('Both', 'Both Online & In-Person'),
    ]
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    select_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_select_doctor')
    doctor_schedule_day = models.CharField(max_length=10, choices=DAY_CHOICES)
    doctor_schedule_date = models.DateField(null=True,blank=True)
    doctor_schedule_start_time = models.TimeField()
    doctor_schedule_end_time = models.TimeField()
    average_consulting_time = models.IntegerField(null=True, blank=True, help_text="Consulting time in minutes")
    consultation_type = models.CharField(max_length=20, choices=CONSULTATION_TYPE_CHOICES)

    class Meta:
        abstract = True
        

class DoctorScheduleTimeTableLive(DoctorScheduleTimeTable):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DoctorScheduleTimeTablelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DoctorScheduleTimeTablelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code



class DoctorSlotTable(models.Model):
    doctor = models.ForeignKey('DoctorScheduleTimeTableLive', on_delete=models.CASCADE, related_name='slots')
    slot_start_time = models.TimeField()
    slot_end_time = models.TimeField()
    token_number = models.PositiveIntegerField()  # Token like 1, 2, 3...
    is_booked = models.BooleanField(default=False)
    is_break = models.BooleanField(default=False)  # optional, if used for break slot identification
    include_break_time = models.BooleanField(default=False)
    break_start_time = models.TimeField(blank=True, null=True)
    break_end_time = models.TimeField(blank=True, null=True)
    
    class Meta:
        abstract = True
    # def __str__(self):
    #     return f"Token {self.token_number}: {self.slot_start_time} - {self.slot_end_time}"


class DoctorSlotTableLive(DoctorSlotTable):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DoctorSlotTablelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DoctorSlotTablelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    

    def __str__(self):
        return self.code



# LabTokenOrder

from django.db import models

class LabTestOrder(models.Model):
    PRIORITY_CHOICES = [
        ('routine', 'Routine'),
        ('urgent', 'Urgent'),
        ('stat', 'STAT'),
    ]
    lab_testorder_one = models.ForeignKey('laboratory.LabPendingInvestigationLive', related_name='LabPendingInvestigationLives', on_delete=models.SET_NULL,null=True,blank=True)

    # Hematology Tests
    cbc = models.BooleanField(default=False, verbose_name="Complete Blood Count (CBC)")
    esr = models.BooleanField(default=False, verbose_name="Erythrocyte Sedimentation Rate (ESR)")
    platelet = models.BooleanField(default=False, verbose_name="Platelet Count")
    hba1c = models.BooleanField(default=False, verbose_name="Hemoglobin A1C")
    coagulation = models.BooleanField(default=False, verbose_name="Coagulation Studies (PT/PTT)")
    
    # Chemistry Tests
    bmp = models.BooleanField(default=False, verbose_name="Basic Metabolic Panel")
    cmp = models.BooleanField(default=False, verbose_name="Comprehensive Metabolic Panel")
    lipid = models.BooleanField(default=False, verbose_name="Lipid Panel")
    liver = models.BooleanField(default=False, verbose_name="Liver Function Tests")
    kidney = models.BooleanField(default=False, verbose_name="Kidney Function Panel")
    thyroid = models.BooleanField(default=False, verbose_name="Thyroid Function Tests")
    cardiac = models.BooleanField(default=False, verbose_name="Cardiac Enzymes (Troponin, CK-MB)")
    glucose = models.BooleanField(default=False, verbose_name="Blood Glucose")
    electrolytes = models.BooleanField(default=False, verbose_name="Electrolytes")
    
    # Microbiology Tests
    blood_culture = models.BooleanField(default=False, verbose_name="Blood Culture")
    urine_culture = models.BooleanField(default=False, verbose_name="Urine Culture")
    throat_culture = models.BooleanField(default=False, verbose_name="Throat Culture")
    stool_culture = models.BooleanField(default=False, verbose_name="Stool Culture")
    wound_culture = models.BooleanField(default=False, verbose_name="Wound Culture")
    
    # Immunology Tests
    crp = models.BooleanField(default=False, verbose_name="C-Reactive Protein (CRP)")
    rheumatoid = models.BooleanField(default=False, verbose_name="Rheumatoid Factor")
    ana = models.BooleanField(default=False, verbose_name="Anti-Nuclear Antibodies (ANA)")
    hepatitis = models.BooleanField(default=False, verbose_name="Hepatitis Panel")
    hiv = models.BooleanField(default=False, verbose_name="HIV Test")
    
    # Imaging Tests
    chest_xray = models.BooleanField(default=False, verbose_name="Chest X-ray")
    abdominal_xray = models.BooleanField(default=False, verbose_name="Abdominal X-ray")
    ct_scan = models.BooleanField(default=False, verbose_name="CT Scan")
    mri = models.BooleanField(default=False, verbose_name="MRI")
    ultrasound = models.BooleanField(default=False, verbose_name="Ultrasound")
    echo = models.BooleanField(default=False, verbose_name="Echocardiogram")
    ekg = models.BooleanField(default=False, verbose_name="ECG/EKG")
    
    # Specialized Tests
    tumor_markers = models.BooleanField(default=False, verbose_name="Tumor Markers")
    drug_levels = models.BooleanField(default=False, verbose_name="Drug Levels")
    allergy = models.BooleanField(default=False, verbose_name="Allergy Testing")
    genetic = models.BooleanField(default=False, verbose_name="Genetic Testing")
    hormonal = models.BooleanField(default=False, verbose_name="Hormonal Assays")
    
    # Order Details
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='routine',
        verbose_name="Priority"
    )
    fasting = models.BooleanField(default=False, verbose_name="Fasting Required")
    urgent_results = models.BooleanField(default=False, verbose_name="Urgent Results")
    clinical_indication = models.TextField(
        blank=True,
        null=True,
        verbose_name="Clinical Indication",
        help_text="Reason for ordering tests..."
    )
    special_instructions = models.TextField(
        blank=True,
        null=True,
        verbose_name="Special Instructions",
        help_text="Any special instructions for the lab..."
    ) 
    
    
    class Meta:
        abstract = True
        

class LabTestOrderLive(LabTestOrder):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='Labtestorderlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Labtestorderlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class LabTestResultLiveVersion(models.Model):
    code = models.CharField(max_length=50, primary_key=True)
    
    is_deactivate = models.BooleanField(default=False)
    
    
    lab_testorder_new = models.ForeignKey(LabTestOrderLive, related_name='LabTestOrderLive_by_two_three', on_delete=models.SET_NULL,null=True,blank=True)
    # Hematology Test Results
    cbc = models.FloatField(null=True, blank=True, verbose_name="CBC Result (g/dL)")
    esr = models.FloatField(null=True, blank=True, verbose_name="ESR (mm/hr)")
    platelet = models.IntegerField(null=True, blank=True, verbose_name="Platelet Count (/μL)")
    hba1c = models.FloatField(null=True, blank=True, verbose_name="HbA1c (%)")
    coagulation = models.FloatField(null=True, blank=True, verbose_name="Coagulation Time (sec)")

    # Chemistry Test Results
    bmp = models.FloatField(null=True, blank=True)
    cmp = models.FloatField(null=True, blank=True)
    lipid = models.FloatField(null=True, blank=True)
    liver = models.FloatField(null=True, blank=True)
    kidney = models.FloatField(null=True, blank=True)
    thyroid = models.FloatField(null=True, blank=True)
    cardiac = models.FloatField(null=True, blank=True)
    glucose = models.FloatField(null=True, blank=True)
    electrolytes = models.FloatField(null=True, blank=True)

    # Microbiology Test Results
    blood_culture = models.CharField(max_length=255, null=True, blank=True)
    urine_culture = models.CharField(max_length=255, null=True, blank=True)
    throat_culture = models.CharField(max_length=255, null=True, blank=True)
    stool_culture = models.CharField(max_length=255, null=True, blank=True)
    wound_culture = models.CharField(max_length=255, null=True, blank=True)

    # Immunology Test Results
    crp = models.FloatField(null=True, blank=True)
    rheumatoid = models.FloatField(null=True, blank=True)
    ana = models.CharField(max_length=255, null=True, blank=True)
    hepatitis = models.CharField(max_length=255, null=True, blank=True)
    hiv = models.CharField(max_length=255, null=True, blank=True)

    # Imaging Results (can store descriptions or image file paths)
    chest_xray = models.TextField(null=True, blank=True)
    abdominal_xray = models.TextField(null=True, blank=True)
    ct_scan = models.TextField(null=True, blank=True)
    mri = models.TextField(null=True, blank=True)
    ultrasound = models.TextField(null=True, blank=True)
    echo = models.TextField(null=True, blank=True)
    ekg = models.TextField(null=True, blank=True)

    # Specialized Test Results
    tumor_markers = models.FloatField(null=True, blank=True)
    drug_levels = models.FloatField(null=True, blank=True)
    allergy = models.TextField(null=True, blank=True)
    genetic = models.TextField(null=True, blank=True)
    hormonal = models.FloatField(null=True, blank=True)

    additional_notes = models.TextField(null=True, blank=True)
    interpretation = models.CharField(
        max_length=50,
        choices=[
            ("normal", "Normal"),
            ("abnormal", "Abnormal"),
            ("critical", "Critical"),
            ("pending", "Pending Review")
        ],
        null=True, blank=True
    )

    quality_control_passed = models.BooleanField(default=False)
    results_verified = models.BooleanField(default=False)

    result_entered_at = models.DateTimeField(auto_now=True,null=True, blank=True)
    uploaded_file = models.FileField(upload_to='lab_orders/files/', null=True, blank=True)

    created_by = models.ForeignKey(User, related_name='LabTestResultliveversion_created_by_two', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LabTestResultliveversion_updated_by_two', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code
    # /////////////////////////////////////////
    


# This model is not used (LabTestResultversion_two) but is kept for reference.
class LabTestResultversion_two(models.Model):
    
    lab_testorder = models.ForeignKey(LabTestOrderLive, related_name='LabTestOrderLive_by_two', on_delete=models.SET_NULL,null=True,blank=True)
    # Hematology Test Results
    cbc = models.FloatField(null=True, blank=True, verbose_name="CBC Result (g/dL)")
    esr = models.FloatField(null=True, blank=True, verbose_name="ESR (mm/hr)")
    platelet = models.IntegerField(null=True, blank=True, verbose_name="Platelet Count (/μL)")
    hba1c = models.FloatField(null=True, blank=True, verbose_name="HbA1c (%)")
    coagulation = models.FloatField(null=True, blank=True, verbose_name="Coagulation Time (sec)")

    # Chemistry Test Results
    bmp = models.FloatField(null=True, blank=True)
    cmp = models.FloatField(null=True, blank=True)
    lipid = models.FloatField(null=True, blank=True)
    liver = models.FloatField(null=True, blank=True)
    kidney = models.FloatField(null=True, blank=True)
    thyroid = models.FloatField(null=True, blank=True)
    cardiac = models.FloatField(null=True, blank=True)
    glucose = models.FloatField(null=True, blank=True)
    electrolytes = models.FloatField(null=True, blank=True)

    # Microbiology Test Results
    blood_culture = models.CharField(max_length=255, null=True, blank=True)
    urine_culture = models.CharField(max_length=255, null=True, blank=True)
    throat_culture = models.CharField(max_length=255, null=True, blank=True)
    stool_culture = models.CharField(max_length=255, null=True, blank=True)
    wound_culture = models.CharField(max_length=255, null=True, blank=True)

    # Immunology Test Results
    crp = models.FloatField(null=True, blank=True)
    rheumatoid = models.FloatField(null=True, blank=True)
    ana = models.CharField(max_length=255, null=True, blank=True)
    hepatitis = models.CharField(max_length=255, null=True, blank=True)
    hiv = models.CharField(max_length=255, null=True, blank=True)

    # Imaging Results (can store descriptions or image file paths)
    chest_xray = models.TextField(null=True, blank=True)
    abdominal_xray = models.TextField(null=True, blank=True)
    ct_scan = models.TextField(null=True, blank=True)
    mri = models.TextField(null=True, blank=True)
    ultrasound = models.TextField(null=True, blank=True)
    echo = models.TextField(null=True, blank=True)
    ekg = models.TextField(null=True, blank=True)

    # Specialized Test Results
    tumor_markers = models.FloatField(null=True, blank=True)
    drug_levels = models.FloatField(null=True, blank=True)
    allergy = models.TextField(null=True, blank=True)
    genetic = models.TextField(null=True, blank=True)
    hormonal = models.FloatField(null=True, blank=True)

    additional_notes = models.TextField(null=True, blank=True)
    interpretation = models.CharField(
        max_length=50,
        choices=[
            ("normal", "Normal"),
            ("abnormal", "Abnormal"),
            ("critical", "Critical"),
            ("pending", "Pending Review")
        ],
        null=True, blank=True
    )

    quality_control_passed = models.BooleanField(default=False)
    results_verified = models.BooleanField(default=False)

    result_entered_at = models.DateTimeField(auto_now=True,null=True, blank=True)
    uploaded_file = models.FileField(upload_to='lab_orders/files/', null=True, blank=True)

    class meta:
        abstract = True
        
        
class PrescriptionMedication(models.Model):
    code = models.CharField(max_length=50, blank=True, null=True)  
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)

    # Medication reference
    medication = models.ForeignKey(
        'master.GenericMedicine',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name="prescription_medications"
    )
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
    doctor = models.ForeignKey(DoctorTableLive, on_delete=models.CASCADE, related_name="prescriptionmedication",blank=True, null=True)
    # Non-required fields (all optional)
    dosage = models.CharField(max_length=100, blank=True, null=True)
    frequency = models.CharField(max_length=50, blank=True, null=True)
    duration = models.CharField(max_length=50, blank=True, null=True)  # e.g., "7 days"
    food_relations = models.CharField(max_length=50, blank=True, null=True)
    instructions = models.TextField(blank=True, null=True)
    additional_notes = models.TextField(blank=True, null=True)

    created_by = models.ForeignKey(User, related_name='PrescriptionMedication_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PrescriptionMedication_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    def __str__(self):
        return f"{self.medication.Medicine_name if self.medication else 'Medication'} ({self.code})"
    
    
class GenericMedicine(models.Model):
    code = models.CharField(max_length=50,blank=True,null=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)

    # Medicine details
    Medicine_name = models.CharField(max_length=100, blank=True, null=True)   # Medicine name
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='GenericMedicine_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='GenericMedicine_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)
    
    def __str__(self):
        return self.Medicine_name if self.Medicine_name else self.code
    
class TimeTaken(models.Model):
    doctor_name=models.CharField(max_length=200,null=True,blank=True)
    patient_id=models.CharField(max_length=200,null=True,blank=True)
    start_time=models.CharField(max_length=20,null=True,blank=True)
    end_time=models.CharField(max_length=20,null=True,blank=True)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    branch=models.ForeignKey(Branch,on_delete=models.CASCADE, null = True, blank=True)



#manii


class DoctorScheduleTemp(models.Model):
    doctor = models.ForeignKey(DoctorTableLive, on_delete=models.CASCADE, related_name="schedule_temps")
    selected_date = models.DateField()
    branch=models.ForeignKey(Branch,on_delete=models.CASCADE, null = True, blank=True)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)    
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        db_table = "doctor_schedule_temp"
        verbose_name = "Doctor Schedule Temp"
        verbose_name_plural = "Doctor Schedule Temps"

    def __str__(self):
        return f"{self.doctor.doctor_name} - {self.selected_date}"



#manii
