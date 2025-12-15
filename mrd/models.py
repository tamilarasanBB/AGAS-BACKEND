from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class ChecklistComplaintsMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	complaints = models.CharField(max_length=100,)
	status = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
class ChecklistComplaintsMasterLive(ChecklistComplaintsMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ChecklistComplaintsMasterTemp(ChecklistComplaintsMaster):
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


class ChecklistComplaintsMasterHistory(ChecklistComplaintsMaster):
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



class ChecklistComplaintsMasterAudit(ChecklistComplaintsMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ChecklistComplaintsMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ChecklistComplaintsMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class MRDRackMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_wing_name')
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_floor_name')
	room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_room_number')
	rack_no = models.CharField(max_length=100,)

	class Meta:
		abstract = True
class MRDRackMasterLive(MRDRackMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class MRDRackMasterTemp(MRDRackMaster):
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


class MRDRackMasterHistory(MRDRackMaster):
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



class MRDRackMasterAudit(MRDRackMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='MRDRackMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='MRDRackMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BirthRegistrations(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	birth_id = models.CharField(max_length=100,)
	first_name = models.CharField(max_length=100,)
	middle_name = models.CharField(max_length=100,blank=True, null=True ,)
	last_name = models.CharField(max_length=100,blank=True, null=True ,)
	suffix = models.CharField(max_length=100,)
	gender = models.ForeignKey('master.GenderMasterLive', on_delete=models.CASCADE, related_name='%(class)s_gender')
	birthdate = models.DateField()
	birth_time = models.TimeField()
	place_of_birth = models.CharField(max_length=100,)
	address = models.TextField(blank=True, null=True,)
	city = models.ForeignKey('master.CityMasterLive', on_delete=models.CASCADE, related_name='%(class)s_city')
	state = models.ForeignKey('master.StateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_state')
	zip_code = models.IntegerField(blank=True, null=True,)
	type_of_birth = models.CharField(max_length=700,blank=True, null=True ,)
	birth_order = models.CharField(max_length=700,)
	body_weight = models.CharField(max_length=700,)
	mother_name = models.CharField(max_length=700,)
	mother_dob = models.DateTimeField(blank=True, null=True,)
	father_name = models.CharField(max_length=700,)
	father_dob = models.DateTimeField(blank=True, null=True,)
	mobile_number = models.IntegerField(blank=True, null=True,)
	parents_address = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
class BirthRegistrationsLive(BirthRegistrations):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BirthRegistrationsTemp(BirthRegistrations):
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


class BirthRegistrationsHistory(BirthRegistrations):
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



class BirthRegistrationsAudit(BirthRegistrations):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BirthRegistrations_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BirthRegistrations_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DeathRegistrations(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	death_id = models.CharField(max_length=100,)
	first_name = models.CharField(max_length=100,)
	middle_name = models.CharField(max_length=100,blank=True, null=True ,)
	last_name = models.CharField(max_length=100,blank=True, null=True ,)
	gender = models.ForeignKey('master.GenderMasterLive', on_delete=models.CASCADE, related_name='%(class)s_gender')
	date_of_death = models.DateField(blank=True, null=True,)
	death_time = models.TimeField(blank=True, null=True,)
	age = models.IntegerField(blank=True, null=True,)
	address = models.TextField(blank=True, null=True,)
	city = models.ForeignKey('master.CityMasterLive', on_delete=models.CASCADE, related_name='%(class)s_city')
	state = models.ForeignKey('master.StateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_state')
	zip_code = models.IntegerField(blank=True, null=True,)
	material_status = models.CharField(max_length=700,blank=True, null=True ,)
	mother_name = models.CharField(max_length=700,)
	father_name = models.CharField(max_length=700,)
	surviving_spouse = models.CharField(max_length=700,blank=True, null=True ,)
	place_of_death = models.CharField(max_length=700,blank=True, null=True ,)
	type_of_place_of_death = models.CharField(max_length=700,blank=True, null=True ,)
	death_occupied_hospital = models.CharField(max_length=100,blank=True, null=True ,)
	method_deposition = models.CharField(max_length=700,blank=True, null=True ,)
	death_address = models.TextField(blank=True, null=True,)
	disposition_address = models.TextField(blank=True, null=True,)
	disposition_zipcode = models.IntegerField(blank=True, null=True,)
	name_funeral = models.CharField(max_length=700,blank=True, null=True ,)
	name_funeral_service_agent = models.CharField(max_length=700,blank=True, null=True ,)
	license_no = models.CharField(max_length=700,blank=True, null=True ,)
	funeral_facility_address = models.CharField(max_length=700,blank=True, null=True ,)
	funeral_facility_zipcode = models.IntegerField(blank=True, null=True,)
	case_death = models.CharField(max_length=700,blank=True, null=True ,)
	autopsy = models.BooleanField(blank=True, null=True,)
	autopsy_find_reason = models.CharField(max_length=700,blank=True, null=True ,)
	manner_of_death = models.CharField(max_length=700,blank=True, null=True ,)
	name_of_certifier = models.CharField(max_length=700,blank=True, null=True ,)
	license_number = models.IntegerField(blank=True, null=True,)
	date_signed = models.DateTimeField(blank=True, null=True,)

	class Meta:
		abstract = True
class DeathRegistrationsLive(DeathRegistrations):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class DeathRegistrationsTemp(DeathRegistrations):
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


class DeathRegistrationsHistory(DeathRegistrations):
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



class DeathRegistrationsAudit(DeathRegistrations):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DeathRegistrations_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DeathRegistrations_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class FileRequest(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	file_request_id = models.CharField(max_length=100,blank=True, null=True ,)
	complaint_name = models.ForeignKey('mrd.ChecklistComplaintsMasterLive', on_delete=models.CASCADE, related_name='%(class)s_complaint_name')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor')
	requested_date = models.DateTimeField(auto_now_add=True,)
	sended_date = models.DateTimeField(blank=True, null=True,)
	received_date = models.DateTimeField(blank=True, null=True,)
	requester_name = models.CharField(max_length=100,)
	request_reason = models.CharField(max_length=100,)
	reason_canceled = models.CharField(max_length=100,)

	class Meta:
		abstract = True
class FileRequestLive(FileRequest):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class FileRequestTemp(FileRequest):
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


class FileRequestHistory(FileRequest):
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



class FileRequestAudit(FileRequest):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='FileRequest_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='FileRequest_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class FileRequestMRDComplaints(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	file_request_id = models.CharField(max_length=100,)
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	complaint_name = models.ForeignKey('mrd.ChecklistComplaintsMasterLive', on_delete=models.CASCADE, related_name='%(class)s_complaint_name')
	sending_date = models.DateTimeField(blank=True, null=True,)
	received_date = models.DateTimeField(blank=True, null=True,)

	class Meta:
		abstract = True
class FileRequestMRDComplaintsLive(FileRequestMRDComplaints):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class FileRequestMRDComplaintsTemp(FileRequestMRDComplaints):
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


class FileRequestMRDComplaintsHistory(FileRequestMRDComplaints):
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



class FileRequestMRDComplaintsAudit(FileRequestMRDComplaints):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='FileRequestMRDComplaints_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='FileRequestMRDComplaints_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ChecklistParent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	file_no = models.CharField(max_length=100,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor')
	requested_id = models.ForeignKey('appointment.FileRequestMRDLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_requested_id')

	class Meta:
		abstract = True
class ChecklistParentLive(ChecklistParent):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ChecklistParentTemp(ChecklistParent):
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


class ChecklistParentHistory(ChecklistParent):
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



class ChecklistParentAudit(ChecklistParent):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ChecklistParent_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ChecklistParent_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ChecklistChild(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	file_no = models.ForeignKey('mrd.ChecklistParentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_file_no')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	complaints = models.ForeignKey('mrd.ChecklistComplaintsMasterLive', on_delete=models.CASCADE, related_name='%(class)s_complaints')
	requested_id = models.ForeignKey('appointment.FileRequestMRDLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_requested_id')

	class Meta:
		abstract = True
class ChecklistChildLive(ChecklistChild):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ChecklistChildTemp(ChecklistChild):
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


class ChecklistChildHistory(ChecklistChild):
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



class ChecklistChildAudit(ChecklistChild):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ChecklistChild_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ChecklistChild_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class FileLocation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	file = models.ForeignKey('mrd.ChecklistParentLive', on_delete=models.CASCADE, related_name='%(class)s_file')
	wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing_name')
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
	room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
	rack_no = models.ForeignKey('mrd.MRDRackMasterLive', on_delete=models.CASCADE, related_name='%(class)s_rack_no')
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True
class FileLocationLive(FileLocation):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class FileLocationTemp(FileLocation):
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


class FileLocationHistory(FileLocation):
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



class FileLocationAudit(FileLocation):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='FileLocation_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='FileLocation_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
