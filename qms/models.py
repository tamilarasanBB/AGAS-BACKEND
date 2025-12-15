from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class CentralisedAdminView(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	date = models.DateField()
	room_number = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
	doc_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doc_name')
	max_token = models.IntegerField()
	token_issued = models.IntegerField()
	current_in = models.IntegerField()
	next_waiting = models.IntegerField()

	class Meta:
		abstract = True
class CentralisedAdminViewLive(CentralisedAdminView):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CentralisedAdminViewlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CentralisedAdminViewlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class CentralisedAdminViewTemp(CentralisedAdminView):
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


class CentralisedAdminViewHistory(CentralisedAdminView):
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



class CentralisedAdminViewAudit(CentralisedAdminView):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CentralisedAdminView_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CentralisedAdminView_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ReplicatedTokenMasterConf(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	date = models.DateField()
	doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_name')
	status = models.CharField(max_length=20,)
	room_no = models.IntegerField(blank=True, null=True,)
	max_token_assigned = models.IntegerField(blank=True, null=True,)

	class Meta:
		abstract = True


class ReplicatedTokenMasterConfLive(ReplicatedTokenMasterConf):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ReplicatedTokenMasterConflive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ReplicatedTokenMasterConflive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ReplicatedTokenMasterConfTemp(ReplicatedTokenMasterConf):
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


class ReplicatedTokenMasterConfHistory(ReplicatedTokenMasterConf):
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



class ReplicatedTokenMasterConfAudit(ReplicatedTokenMasterConf):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ReplicatedTokenMasterConf_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ReplicatedTokenMasterConf_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class TokenCreationDone(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	date = models.DateField()
	doct_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doct_name')
	speciality = models.CharField(max_length=100,)
	pt_id = models.CharField(max_length=100,)
	pt_name = models.CharField(max_length=200,)
	token_no = models.IntegerField()
	room_no = models.IntegerField()
	status = models.CharField(max_length=100,default="WAITING", )
	class Meta:
		abstract = True
class TokenCreationDoneLive(TokenCreationDone):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='TokenCreationDonelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TokenCreationDonelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class TokenCreationDoneTemp(TokenCreationDone):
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


class TokenCreationDoneHistory(TokenCreationDone):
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



class TokenCreationDoneAudit(TokenCreationDone):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TokenCreationDone_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TokenCreationDone_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class TokenMasterConf(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	date = models.DateField()
	doct_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doct_name')
	status = models.CharField(max_length=20,choices=[('IN', 'In'), ('OUT', 'Out'), ('WAITING', 'Waiting'), ('MISSED', 'Missed')],)
	room_no = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_no')
	max_token_assigned = models.IntegerField()

	class Meta:
		abstract = True

class TokenMasterConfLive(TokenMasterConf):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='TokenMasterConflive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TokenMasterConflive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class TokenMasterConfTemp(TokenMasterConf):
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


class TokenMasterConfHistory(TokenMasterConf):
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



class TokenMasterConfAudit(TokenMasterConf):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TokenMasterConf_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TokenMasterConf_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class TokenCreations(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	date = models.DateField()
	doct_id = models.CharField(max_length=100,)
	doct_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doct_name')
	speciality = models.CharField(max_length=100,)
	patient_name = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_patient_name')
	token_no = models.CharField(max_length=20,)
	room_no = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_no')

	class Meta:
		abstract = True

class TokenCreationsLive(TokenCreations):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='TokenCreationslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TokenCreationslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class TokenCreationsTemp(TokenCreations):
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


class TokenCreationsHistory(TokenCreations):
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



class TokenCreationsAudit(TokenCreations):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TokenCreations_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TokenCreations_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class SlipCreation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	select_token_number = models.ForeignKey('qms.TokenCreationsLive', on_delete=models.CASCADE, related_name='%(class)s_select_token_number')
	patient_id = models.CharField(max_length=20,)
	patient_name = models.CharField(max_length=200,)
	doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_name')
	room_no = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_no')

	class Meta:
		abstract = True

class SlipCreationLive(SlipCreation):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SlipCreationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SlipCreationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class SlipCreationTemp(SlipCreation):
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


class SlipCreationHistory(SlipCreation):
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



class SlipCreationAudit(SlipCreation):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SlipCreation_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SlipCreation_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
    
