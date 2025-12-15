from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from datetime import datetime
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class BedMasterMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	wing_name = models.CharField(max_length=40,)
	floor_name = models.CharField(max_length=40,)
	room_number = models.CharField(max_length=40,)
	bed_no = models.CharField(max_length=30,)
	ward_type = models.CharField(max_length=40,)
	ward_category = models.CharField(max_length=40,)
	bed_location = models.CharField(max_length=40,)
	status = models.CharField(max_length=100,choices=[('Active', 'Active'), ('Inactive', 'Inactive'), ('occupied', 'Occupied'), ('un_occupied', 'Un_occupied')],default="Active", )
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
class BedMasterMainLive(BedMasterMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BedMasterMainTemp(BedMasterMain):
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


class BedMasterMainHistory(BedMasterMain):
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



class BedMasterMainAudit(BedMasterMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BedMasterMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BedMasterMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BedAllotments(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bed_id = models.CharField(max_length=20,unique=False ,)
	room_nos = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_nos')
	bed_nos = models.CharField(max_length=20,unique=False ,)

	class Meta:
		abstract = True
class BedAllotmentsLive(BedAllotments):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	bed_id = models.CharField(max_length=20,unique=True ,)
	bed_nos = models.CharField(max_length=20,unique=True ,)

	def __str__(self):
		return self.code


class BedAllotmentsTemp(BedAllotments):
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


class BedAllotmentsHistory(BedAllotments):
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



class BedAllotmentsAudit(BedAllotments):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BedAllotments_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BedAllotments_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AdmissionWardCategory(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_ward_type')
	ward_category = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
class AdmissionWardCategoryLive(AdmissionWardCategory):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	ward_category = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class AdmissionWardCategoryTemp(AdmissionWardCategory):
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


class AdmissionWardCategoryHistory(AdmissionWardCategory):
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



class AdmissionWardCategoryAudit(AdmissionWardCategory):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AdmissionWardCategory_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AdmissionWardCategory_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class AdmissionTracking(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE ,null=True,blank=True )
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',null=True,blank=True)
    admission_id = models.CharField(max_length=100,unique=False ,null=True,blank=True)
    admission_datetime = models.DateTimeField(auto_now_add=True,null=True,blank=True,)
    admission_type = models.CharField(max_length=50,choices=[('Normal Admission', 'Normal admission'), ('Emergency Admission', 'Emergency admission'), ('Online Admission', 'Online admission'), ('Offline Admission', 'Offline admission')],null=True,blank=True)
    req_ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_type')
    req_ward_cate = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_cate')
    infected = models.BooleanField( blank=True , null=True)
    mlc = models.BooleanField( blank=True , null=True)
    mlc_no = models.CharField(max_length=50,blank=True, null=True )
    primary_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_primary_doctor')
    department = models.ForeignKey('master.ClinicalDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_department')
    secondary_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_secondary_doctor',null=True,blank=True)
    ref_hospital = models.ForeignKey('master.HospitalMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ref_hospital')
    admission_charge = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_charge')
    schedule_id = models.CharField(max_length=100,blank=True, null=True ,)
    bed_no = models.ForeignKey('master.BedMasterLive', on_delete=models.CASCADE, related_name='%(class)s_bed_no',null=True,blank=True,)
    status = models.CharField(max_length=100,default="admitted", )
    discharge_date = models.DateTimeField(blank=True, null=True,)
    co_pay = models.FloatField(blank=True, null=True,default="0", )
    co_pay_patient = models.ForeignKey('master.CoPayMasterLive', on_delete=models.CASCADE, related_name='%(class)s_co_pay_patient',null=True,blank=True)
    tariff_name = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_name',null=True,blank=True)
    insurance_name = models.ForeignKey('master.CorporateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_insurance_name',null=True,blank=True)
    package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_package')
    is_discharged = models.BooleanField(default=False,blank=True, null=True)
    
    def __str__(self):
        return self.uhid


class AdmissionInfos(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE ,null=True,blank=True )
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',null=True,blank=True)
    admission_id = models.CharField(max_length=100,unique=False ,null=True,blank=True)
    admission_datetime = models.DateTimeField(auto_now_add=True,null=True,blank=True,)
    admission_type = models.CharField(max_length=50,choices=[('Normal Admission', 'Normal admission'), ('Emergency Admission', 'Emergency admission'), ('Online Admission', 'Online admission'), ('Offline Admission', 'Offline admission')],null=True,blank=True)
    req_ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_type')
    req_ward_cate = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_cate')
    infected = models.BooleanField( blank=True , null=True)
    mlc = models.BooleanField( blank=True , null=True)
    mlc_no = models.CharField(max_length=50,blank=True, null=True )
    primary_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_primary_doctor')
    department = models.ForeignKey('master.ClinicalDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_department')
    secondary_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_secondary_doctor',null=True,blank=True)
    ref_hospital = models.ForeignKey('master.HospitalMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ref_hospital')
    admission_charge = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_charge')
    schedule_id = models.CharField(max_length=100,blank=True, null=True ,)
    bed_no = models.ForeignKey('master.BedMasterLive', on_delete=models.CASCADE, related_name='%(class)s_bed_no',null=True,blank=True,)
    status = models.CharField(max_length=100,default="admitted", )
    discharge_date = models.DateTimeField(blank=True, null=True,)
    co_pay = models.FloatField(blank=True, null=True,default="0", )
    co_pay_patient = models.ForeignKey('master.CoPayMasterLive', on_delete=models.CASCADE, related_name='%(class)s_co_pay_patient',null=True,blank=True)
    tariff_name = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_name',null=True,blank=True)
    insurance_name = models.ForeignKey('master.CorporateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_insurance_name',null=True,blank=True)
    package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_package')
    is_discharged = models.BooleanField(default=False,blank=True, null=True)


    class Meta:
        abstract = True
        
class AdmissionInfosLive(AdmissionInfos):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	# admission_id = models.CharField(max_length=100,unique=True ,blank=True , null=True)

	def __str__(self):
		return self.code


class AdmissionInfosTemp(AdmissionInfos):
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


class AdmissionInfosHistory(AdmissionInfos):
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



class AdmissionInfosAudit(AdmissionInfos):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AdmissionInfos_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AdmissionInfos_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AdmissionStatus(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	status = models.CharField(max_length=100,)
	schedule_id = models.CharField(max_length=100,blank=True, null=True ,)
	desc = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True
class AdmissionStatusLive(AdmissionStatus):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class AdmissionStatusTemp(AdmissionStatus):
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


class AdmissionStatusHistory(AdmissionStatus):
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



class AdmissionStatusAudit(AdmissionStatus):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AdmissionStatus_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AdmissionStatus_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BedTransfer(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
    admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
    bed_transfer_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
    from_ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_from_ward_type')
    from_ward_cat = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, related_name='%(class)s_from_ward_cat')
    # from_bed_no = models.ForeignKey('in_patient.BedMasterMainLive', on_delete=models.CASCADE, related_name='%(class)s_from_bed_no')
    from_bed_no = models.ForeignKey('master.BedMasterLive', on_delete=models.CASCADE, related_name='%(class)s_from_bed_no',null=True,blank=True,)
    to_ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_to_ward_type')
    to_ward_cat = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, related_name='%(class)s_to_ward_cat')
    to_bed_no = models.ForeignKey('master.BedMasterLive', on_delete=models.CASCADE, related_name='%(class)s_to_bed_no',null=True,blank=True,)
    transfer_datatime = models.DateTimeField(auto_now_add=True,)

    class Meta:
        abstract = True
class BedTransferLive(BedTransfer):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	bed_transfer_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)

	def __str__(self):
		return self.code


class BedTransferTemp(BedTransfer):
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


class BedTransferHistory(BedTransfer):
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



class BedTransferAudit(BedTransfer):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BedTransfer_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BedTransfer_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ConsultationMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	consultation_id = models.CharField(max_length=100,unique=False ,)
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	service_charge = models.FloatField(default="0.0", )
	qty = models.IntegerField()
	cons_date = models.DateField()
	requisition_id = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True
class ConsultationMainLive(ConsultationMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	consultation_id = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class ConsultationMainTemp(ConsultationMain):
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


class ConsultationMainHistory(ConsultationMain):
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



class ConsultationMainAudit(ConsultationMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ConsultationMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ConsultationMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ConsultationTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	qty = models.IntegerField()
	service_charge = models.FloatField(default="0.0", )

	class Meta:
		abstract = True
class ConsultationTempLive(ConsultationTemp):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ConsultationTempTemp(ConsultationTemp):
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


class ConsultationTempHistory(ConsultationTemp):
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



class ConsultationTempAudit(ConsultationTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ConsultationTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ConsultationTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DoctorTransfer(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	doctor_transfer_id = models.CharField(max_length=50,unique=False , blank=True, null=True)
	from_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_from_doctor')
	from_department = models.ForeignKey('master.ClinicalDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_from_department')
	to_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_to_doctor')
	to_department = models.ForeignKey('master.ClinicalDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_to_department')
	transfer_datatime = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True
class DoctorTransferLive(DoctorTransfer):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	doctor_transfer_id = models.CharField(max_length=50,unique=True, blank=True, null=True)

	def __str__(self):
		return self.code


class DoctorTransferTemp(DoctorTransfer):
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


class DoctorTransferHistory(DoctorTransfer):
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



class DoctorTransferAudit(DoctorTransfer):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DoctorTransfer_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DoctorTransfer_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InvestigationMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	investigation_id = models.CharField(max_length=100,unique=False ,)
	service_name = models.ForeignKey('master.ServiceChargeMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	qty = models.IntegerField()
	service_type = models.CharField(max_length=100,)
	service_charge = models.FloatField(default=True, )
	requisition_id = models.CharField(max_length=100,blank=True, null=True ,)
	date_time = models.DateField()

	class Meta:
		abstract = True
class InvestigationMainLive(InvestigationMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	investigation_id = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class InvestigationMainTemp(InvestigationMain):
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


class InvestigationMainHistory(InvestigationMain):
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



class InvestigationMainAudit(InvestigationMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InvestigationMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InvestigationTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	service_name = models.ForeignKey('master.ServiceChargeMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	qty = models.IntegerField()
	service_charge = models.FloatField(default="0.0", )

	class Meta:
		abstract = True
class InvestigationTempLive(InvestigationTemp):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class InvestigationTempTemp(InvestigationTemp):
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


class InvestigationTempHistory(InvestigationTemp):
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



class InvestigationTempAudit(InvestigationTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InvestigationTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IpdAdvancdPay(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	receipt_no = models.CharField(max_length=100,unique=False ,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	adv_amt = models.FloatField()
	mode_type = models.ForeignKey('master.PaymentModeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_mode_type')
	bank_no = models.CharField(max_length=100,blank=True, null=True ,)
	card_no = models.CharField(max_length=100,blank=True, null=True ,)
	paid_by = models.CharField(max_length=100,blank=True, null=True ,)
	ref_number = models.CharField(max_length=100,blank=True, null=True ,)
	card_holder_name = models.CharField(max_length=100,blank=True, null=True ,)
	remark = models.TextField(blank=True, null=True,)
	status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],default="active", )

	class Meta:
		abstract = True
class IpdAdvancdPayLive(IpdAdvancdPay):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	receipt_no = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class IpdAdvancdPayTemp(IpdAdvancdPay):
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


class IpdAdvancdPayHistory(IpdAdvancdPay):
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



class IpdAdvancdPayAudit(IpdAdvancdPay):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IpdAdvancdPay_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IpdAdvancdPay_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IpdAdvancedPay(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	receipt_no = models.CharField(max_length=100,unique=False ,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	advance_amount = models.FloatField()
	mode_type = models.CharField(max_length=100,blank=True, null=True ,)
	bank_no = models.CharField(max_length=100,blank=True, null=True ,)
	card_no = models.CharField(max_length=100,blank=True, null=True ,)
	paid_by = models.CharField(max_length=100,blank=True, null=True ,)
	reference_number = models.CharField(max_length=100,blank=True, null=True ,)
	mobile_number = models.IntegerField(blank=True, null=True,)
	card_holder_name = models.CharField(max_length=100,blank=True, null=True ,)
	remark = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
class IpdAdvancedPayLive(IpdAdvancedPay):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	receipt_no = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class IpdAdvancedPayTemp(IpdAdvancedPay):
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


class IpdAdvancedPayHistory(IpdAdvancedPay):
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



class IpdAdvancedPayAudit(IpdAdvancedPay):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IpdAdvancedPay_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IpdAdvancedPay_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IPDBillingMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.OneToOneField('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	ipd_bill_no = models.CharField(max_length=100,unique=False ,)
	service_charge = models.FloatField(default="0", )
	discount = models.FloatField(default="0", )
	net_amt = models.FloatField(default="0", )
	paid_amt = models.FloatField(default="0", )
	payable_amt = models.FloatField(default="0", )
	outstanding_amt = models.FloatField(default="0", )
	tot_qty = models.IntegerField(blank=True, null=True,)
	remark = models.TextField(blank=True, null=True,)
	advance_paid_amt = models.FloatField(blank=True, null=True,default="0", )
	refund_amt_to_patient = models.FloatField(blank=True, null=True,default="0", )
	patient_due_amt = models.FloatField(blank=True, null=True,default="0", )
	bill_status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],default="active", )
	bill_types = models.CharField(max_length=50,choices=[('cash', 'Cash'), ('credit', 'Credit'), ('advacnce_payment', 'Advacnce_payment'), ('cash bill settlement', 'Cash bill settlement'), ('credit bill settlement', 'Credit bill settlement')],)
	checklist_status = models.CharField(max_length=50,blank=True, null=True ,default="pending", )
	claim_status = models.CharField(max_length=50,blank=True, null=True ,default="pending", )
	claim_amt_status = models.CharField(max_length=50,blank=True, null=True ,default="pending", )
	lou_no = models.CharField(max_length=50,blank=True, null=True ,)
	claim_no = models.CharField(max_length=50,blank=True, null=True ,)
	batch_no = models.CharField(max_length=50,blank=True, null=True ,)
	paid_claim_amt = models.IntegerField(blank=True, null=True,default="0", )
	insurance_amt = models.FloatField(blank=True, null=True,default="0", )
	inside_package_amt = models.FloatField(blank=True, null=True,default="0", )
	out_side_amt = models.FloatField(blank=True, null=True,default="0", )
	bp_payable_amt = models.FloatField(blank=True, null=True,default="0", )
	package_dis_amt = models.FloatField(blank=True, null=True,default="0", )
	bp_net_amt = models.FloatField(blank=True, null=True,default="0", )

	class Meta:
		abstract = True
class IPDBillingMainLive(IPDBillingMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	ipd_bill_no = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class IPDBillingMainTemp(IPDBillingMain):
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


class IPDBillingMainHistory(IPDBillingMain):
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



class IPDBillingMainAudit(IPDBillingMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IPDBillingMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IPDBillingMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IPDBillingTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	temp_bill_no = models.CharField(max_length=100,)
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	service_charge = models.FloatField(default="0", )
	qty = models.IntegerField(blank=True, null=True,)
	discount = models.FloatField(default="0", )
	net_amt = models.FloatField(default="0", )
	payable_amt = models.FloatField(default="0", )
	paid_amt = models.FloatField(default="0", )
	outstanding_amt = models.FloatField(default="0", )
	requisition_id = models.CharField(max_length=100,blank=True, null=True ,)
	remark = models.TextField(blank=True, null=True,)
	status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],default="active", )
	package_status = models.IntegerField(default="0", )

	class Meta:
		abstract = True
class IPDBillingTempLive(IPDBillingTemp):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class IPDBillingTempTemp(IPDBillingTemp):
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


class IPDBillingTempHistory(IPDBillingTemp):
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



class IPDBillingTempAudit(IPDBillingTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IPDBillingTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IPDBillingTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class MedicationMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	medication_id = models.CharField(max_length=100,unique=False ,)
	mediaction_name = models.ForeignKey('master.InventoryItemMasterLive', on_delete=models.CASCADE, related_name='%(class)s_mediaction_name')
	qty = models.IntegerField()
	medidicine_charge = models.FloatField(default="0.0", )
	status = models.CharField(max_length=100,)
	date_time = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True
class MedicationMainLive(MedicationMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	medication_id = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class MedicationMainTemp(MedicationMain):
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


class MedicationMainHistory(MedicationMain):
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



class MedicationMainAudit(MedicationMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='MedicationMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='MedicationMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class MedicationTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	mediaction_name = models.ForeignKey('master.InventoryItemMasterLive', on_delete=models.CASCADE, related_name='%(class)s_mediaction_name')
	qty = models.IntegerField()
	medidicine_charge = models.FloatField(default="0.0", )

	class Meta:
		abstract = True
class MedicationTempLive(MedicationTemp):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class MedicationTempTemp(MedicationTemp):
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


class MedicationTempHistory(MedicationTemp):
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



class MedicationTempAudit(MedicationTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='MedicationTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='MedicationTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ProcedureMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	procedure_id = models.CharField(max_length=100,unique=False ,)
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	qty = models.IntegerField()
	service_charge = models.FloatField(default="0.0", )
	requisition_id = models.CharField(max_length=100,blank=True, null=True ,)
	pro_date = models.DateField()
	package_status = models.IntegerField(default="0.0", )

	class Meta:
		abstract = True
class ProcedureMainLive(ProcedureMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	procedure_id = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class ProcedureMainTemp(ProcedureMain):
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


class ProcedureMainHistory(ProcedureMain):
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



class ProcedureMainAudit(ProcedureMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ProcedureMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ProcedureMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ProcedureTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	qty = models.IntegerField()
	service_charge = models.FloatField(default="0.0", )

	class Meta:
		abstract = True
class ProcedureTempLive(ProcedureTemp):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ProcedureTempTemp(ProcedureTemp):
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


class ProcedureTempHistory(ProcedureTemp):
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



class ProcedureTempAudit(ProcedureTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ProcedureTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ProcedureTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IpdBillingPayDetail(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	receipt_no = models.CharField(max_length=100,unique=False ,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	ipd_bill_no = models.ForeignKey('in_patient.IPDBillingMainLive', on_delete=models.CASCADE, related_name='%(class)s_ipd_bill_no')
	payable_amt = models.FloatField(default="0", )
	paid_amt = models.FloatField(default="0", )
	due_amt = models.FloatField(default="0", )
	advance_amt = models.FloatField(default="0", )
	refund_amt = models.FloatField(default="0", )
	mode_type = models.ForeignKey('master.PaymentModeLive', on_delete=models.CASCADE, related_name='%(class)s_mode_type')
	bank_no = models.CharField(max_length=100,blank=True, null=True ,)
	card_no = models.CharField(max_length=100,blank=True, null=True ,)
	paid_by = models.CharField(max_length=100,blank=True, null=True ,)
	ref_number = models.CharField(max_length=100,blank=True, null=True ,)
	card_holder_name = models.CharField(max_length=100,blank=True, null=True ,)
	remark = models.TextField(blank=True, null=True,)
	bill_status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],default="active", )
	bill_types = models.CharField(max_length=50,choices=[('cash', 'Cash'), ('credit', 'Credit'), ('advacnce_payment', 'Advacnce_payment'), ('cash bill settlement', 'Cash bill settlement'), ('credit bill settlement', 'Credit bill settlement')],blank=True, null=True)

	class Meta:
		abstract = True
class IpdBillingPayDetailLive(IpdBillingPayDetail):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)
	receipt_no = models.CharField(max_length=100,unique=True ,)

	def __str__(self):
		return self.code


class IpdBillingPayDetailTemp(IpdBillingPayDetail):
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


class IpdBillingPayDetailHistory(IpdBillingPayDetail):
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



class IpdBillingPayDetailAudit(IpdBillingPayDetail):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IpdBillingPayDetail_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IpdBillingPayDetail_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IPDBillingSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	ipd_bill_no = models.ForeignKey('in_patient.IPDBillingMainLive', on_delete=models.CASCADE, related_name='%(class)s_ipd_bill_no')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	service_request_date = models.DateTimeField(blank=True, null=True,)
	service_charge = models.FloatField(default="0", )
	discount = models.FloatField(default="0", )
	net_amt = models.FloatField(default="0", )
	payabl_amt = models.FloatField(default="0", )
	outstanding_amt = models.FloatField(default="0", )
	qty = models.IntegerField(blank=True, null=True,)
	requition = models.CharField(max_length=100,blank=True, null=True ,)
	remark = models.TextField(blank=True, null=True,)
	bill_status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],default="active", )
	package_status = models.IntegerField(default="0", )

	class Meta:
		abstract = True
class IPDBillingSubLive(IPDBillingSub):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class IPDBillingSubTemp(IPDBillingSub):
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


class IPDBillingSubHistory(IPDBillingSub):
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



class IPDBillingSubAudit(IPDBillingSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IPDBillingSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IPDBillingSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
