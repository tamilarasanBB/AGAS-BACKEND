from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class IncidentTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	incident_type = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True
class IncidentTypeMasterLive(IncidentTypeMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class IncidentTypeMasterTemp(IncidentTypeMaster):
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


class IncidentTypeMasterHistory(IncidentTypeMaster):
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



class IncidentTypeMasterAudit(IncidentTypeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IncidentTypeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IncidentTypeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ContributingFactorsMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	contributing_factor = models.CharField(max_length=50,)
	description = models.TextField()

	class Meta:
		abstract = True
class ContributingFactorsMasterLive(ContributingFactorsMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ContributingFactorsMasterTemp(ContributingFactorsMaster):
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


class ContributingFactorsMasterHistory(ContributingFactorsMaster):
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



class ContributingFactorsMasterAudit(ContributingFactorsMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ContributingFactorsMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ContributingFactorsMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IncidentCreationForm(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	incident_id = models.CharField(max_length=50,)
	submitter_name = models.CharField(max_length=50,)
	incident_reported_date = models.CharField(max_length=50,)
	incident_date = models.DateField()
	incident_type = models.ForeignKey('incident_management.IncidentTypeMasterLive', on_delete=models.CASCADE, related_name='%(class)s_incident_type')
	incident_location = models.CharField(max_length=50,)
	affected_people = models.CharField(max_length=50,)
	responsible_department = models.CharField(max_length=50,)
	incident_description = models.TextField()

	class Meta:
		abstract = True
class IncidentCreationFormLive(IncidentCreationForm):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class IncidentCreationFormTemp(IncidentCreationForm):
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


class IncidentCreationFormHistory(IncidentCreationForm):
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



class IncidentCreationFormAudit(IncidentCreationForm):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IncidentCreationForm_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IncidentCreationForm_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InvestigationForm(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	investigation_id = models.CharField(max_length=50,)
	incident_id = models.ForeignKey('incident_management.IncidentCreationFormLive', on_delete=models.CASCADE, related_name='%(class)s_incident_id')
	investigation_date = models.DateField()
	supervisor_name = models.CharField(max_length=50,)
	comments_by_supervisor = models.CharField(max_length=50,)
	comments_by_quality_manager = models.CharField(max_length=50,)
	risk_assessment_score = models.CharField(max_length=50,)
	contributing_factors = models.ForeignKey('incident_management.ContributingFactorsMasterLive', on_delete=models.CASCADE, related_name='%(class)s_contributing_factors')
	investigation_done_by = models.CharField(max_length=50,)
	investigation_outcome = models.CharField(max_length=50,)
	final_summary = models.CharField(max_length=255,)

	class Meta:
		abstract = True
class InvestigationFormLive(InvestigationForm):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class InvestigationFormTemp(InvestigationForm):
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


class InvestigationFormHistory(InvestigationForm):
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



class InvestigationFormAudit(InvestigationForm):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InvestigationForm_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationForm_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
