from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class BloodComponentsDaysChoices(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	days_choices = models.CharField(max_length=50,)
	blood_group_description = models.TextField()

	class Meta:
		abstract = True
  
class BloodComponentsDaysChoicesLive(BloodComponentsDaysChoices):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodComponentsDaysChoicesTemp(BloodComponentsDaysChoices):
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


class BloodComponentsDaysChoicesHistory(BloodComponentsDaysChoices):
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



class BloodComponentsDaysChoicesAudit(BloodComponentsDaysChoices):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodComponentsDaysChoices_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodComponentsDaysChoices_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DonorTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	donor_type = models.CharField(max_length=50,)
	donor_type_description = models.TextField()

	class Meta:
		abstract = True
class DonorTypeMasterLive(DonorTypeMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class DonorTypeMasterTemp(DonorTypeMaster):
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


class DonorTypeMasterHistory(DonorTypeMaster):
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



class DonorTypeMasterAudit(DonorTypeMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DonorTypeMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DonorTypeMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BloodComponent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	component_id = models.CharField(max_length=50,)
	datetime = models.DateTimeField(auto_now_add=True,)
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	expiry_date = models.CharField(max_length=50,)
	component_unit = models.DateField()

	class Meta:
		abstract = True
class BloodComponentLive(BloodComponent):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodComponentTemp(BloodComponent):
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


class BloodComponentHistory(BloodComponent):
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



class BloodComponentAudit(BloodComponent):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodComponent_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodComponent_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class BloodComponentsMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	blood_component_name = models.CharField(max_length=50,)
	expiry_days = models.IntegerField()
	year = models.ForeignKey('blood_bank.BloodComponentsDaysChoicesLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_year')
	blood_components_description = models.TextField()

	class Meta:
		abstract = True
class BloodComponentsMasterLive(BloodComponentsMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodComponentsMasterTemp(BloodComponentsMaster):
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


class BloodComponentsMasterHistory(BloodComponentsMaster):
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



class BloodComponentsMasterAudit(BloodComponentsMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodComponentsMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodComponentsMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class ComponentSeparationParent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	separation_id = models.CharField(max_length=50,)
	datetime = models.DateTimeField(auto_now_add=True,)
	component_id = models.ForeignKey('blood_bank.BloodComponentLive', on_delete=models.CASCADE, related_name='%(class)s_component_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	expiry_date = models.CharField(max_length=50,)
	request_component_unit = models.IntegerField(blank=True, null=True,)

	class Meta:
		abstract = True
class ComponentSeparationParentLive(ComponentSeparationParent):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ComponentSeparationParentTemp(ComponentSeparationParent):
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


class ComponentSeparationParentHistory(ComponentSeparationParent):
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



class ComponentSeparationParentAudit(ComponentSeparationParent):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ComponentSeparationParent_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ComponentSeparationParent_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ComponentSeparationChild(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	separation_id = models.CharField(max_length=50,)
	datetime = models.DateTimeField(auto_now_add=True,)
	blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_components')
	component_unit = models.IntegerField(blank=True, null=True,)
	expiry_date = models.DateField()
	available_stock = models.IntegerField(blank=True, null=True,)

	class Meta:
		abstract = True
class ComponentSeparationChildLive(ComponentSeparationChild):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ComponentSeparationChildTemp(ComponentSeparationChild):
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


class ComponentSeparationChildHistory(ComponentSeparationChild):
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



class ComponentSeparationChildAudit(ComponentSeparationChild):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ComponentSeparationChild_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ComponentSeparationChild_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ComponentTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	expiry_date = models.CharField(max_length=50,)
	request_component_unit = models.IntegerField(blank=True, null=True,)
	blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_components')
	component_unit = models.IntegerField(blank=True, null=True,)

	class Meta:
		abstract = True
class ComponentTempLive(ComponentTemp):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ComponentTempTemp(ComponentTemp):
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


class ComponentTempHistory(ComponentTemp):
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



class ComponentTempAudit(ComponentTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ComponentTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ComponentTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DonorRegistrations(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
	title = models.ForeignKey('master.TitleMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_title')
	first_name = models.CharField(max_length=100,)
	middle_name = models.CharField(max_length=100,blank=True, null=True ,)
	last_name = models.CharField(max_length=100,)
	age = models.IntegerField()
	dob = models.DateField()
	gender = models.ForeignKey('master.GenderMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_gender')
	patient_profile = models.ImageField(upload_to="images/", blank=True, null=True,)
	registration_date_and_time = models.DateTimeField(auto_now_add=True,blank=True, null=True,)
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_group')
	marital_status = models.CharField(max_length=50,)
	father_or_husband_name = models.CharField(max_length=100,)
	mother_name = models.CharField(max_length=100,blank=True, null=True ,)
	mobile_number = models.IntegerField(blank=True, null=True,)
	address = models.TextField()
	referred_by = models.ForeignKey('master.ReferredByMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_referred_by')
	city = models.ForeignKey('master.CityMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_city')
	state = models.ForeignKey('master.StateMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_state')
	country = models.ForeignKey('master.CountryMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_country')
	pin_code = models.IntegerField(blank=True, null=True,)
	aadhar_card = models.IntegerField(blank=True, null=True,)
	pan_card = models.IntegerField(blank=True, null=True,)
	next_of_kin = models.CharField(max_length=100,blank=True, null=True ,)
	next_of_kin_mob_no = models.IntegerField(blank=True, null=True,)
	alternate_contact_number = models.CharField(max_length=20,)
	nationality = models.CharField(max_length=100,)
	email = models.EmailField()

	class Meta:
		abstract = True
class DonorRegistrationsLive(DonorRegistrations):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class DonorRegistrationsTemp(DonorRegistrations):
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


class DonorRegistrationsHistory(DonorRegistrations):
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



class DonorRegistrationsAudit(DonorRegistrations):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DonorRegistrations_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DonorRegistrations_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DonorVisit(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    donor_visit_id = models.CharField(max_length=50,)
    date = models.DateField()
    screen_status=models.CharField(max_length=100,default='pending')
    result_status=models.CharField(max_length=100,default='pending')
    donor_id = models.ForeignKey('blood_bank.DonorRegistrationsLive', on_delete=models.CASCADE, related_name='%(class)s_donor_id')
    donor_type = models.ForeignKey('blood_bank.DonorTypeMasterLive', on_delete=models.CASCADE, related_name='%(class)s_donor_type', blank=True, null=True)

    class Meta:
        abstract = True
class DonorVisitLive(DonorVisit):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class DonorVisitTemp(DonorVisit):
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


class DonorVisitHistory(DonorVisit):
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



class DonorVisitAudit(DonorVisit):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DonorVisit_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DonorVisit_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ExternalBloodRequest(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    request_id = models.CharField(max_length=50,)
    request_date = models.DateTimeField(auto_now_add=True,)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
    blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
    request = models.IntegerField(blank=True, null=True,)
    blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_components')
    unit_of_blood = models.IntegerField(blank=True, null=True,)
    previous_trans = models.IntegerField(blank=True, null=True,)
    hospital_name = models.CharField(max_length=50,)
    doctor_in_charge = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor_in_charge')
    hospital_mob_no = models.CharField(max_length=50,)
    purpose = models.CharField(max_length=50,blank=True, null=True ,)
    issue_status=models.CharField(max_length=50,default='pending')
    received_blood_unit = models.IntegerField(default="0.0",blank=True, null=True)

    class Meta:
        abstract = True
class ExternalBloodRequestLive(ExternalBloodRequest):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ExternalBloodRequestTemp(ExternalBloodRequest):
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


class ExternalBloodRequestHistory(ExternalBloodRequest):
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



class ExternalBloodRequestAudit(ExternalBloodRequest):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ExternalBloodRequest_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ExternalBloodRequest_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BloodDiscard(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	discard_id = models.CharField(max_length=50,)
	datetime = models.DateTimeField(auto_now_add=True,)
	donor_visit_id = models.ForeignKey('blood_bank.DonorVisitLive', on_delete=models.CASCADE, related_name='%(class)s_donor_visit_id')
	donor_id = models.ForeignKey('blood_bank.DonorRegistrationsLive', on_delete=models.CASCADE, related_name='%(class)s_donor_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_components')
	discard_unit = models.IntegerField(blank=True, null=True,)
	discard_type = models.CharField(max_length=50,)
	expiry_date = models.DateField()
	reason = models.CharField(max_length=50,blank=True, null=True ,)

	class Meta:
		abstract = True
class BloodDiscardLive(BloodDiscard):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodDiscardTemp(BloodDiscard):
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


class BloodDiscardHistory(BloodDiscard):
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



class BloodDiscardAudit(BloodDiscard):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodDiscard_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodDiscard_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BloodStock(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	collect_id = models.CharField(max_length=50,)
	datetime = models.DateTimeField(auto_now_add=True,)
	donor_visit_id = models.ForeignKey('blood_bank.DonorVisitLive', on_delete=models.CASCADE, related_name='%(class)s_donor_visit_id')
	donor_id = models.ForeignKey('blood_bank.DonorRegistrationsLive', on_delete=models.CASCADE, related_name='%(class)s_donor_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	blood_unit = models.IntegerField(blank=True, null=True,)
	available_stock = models.IntegerField(blank=True, null=True,)
	expiry_date = models.DateField(blank=True, null=True,)

	class Meta:
		abstract = True
class BloodStockLive(BloodStock):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodStockTemp(BloodStock):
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


class BloodStockHistory(BloodStock):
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



class BloodStockAudit(BloodStock):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodStock_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodStock_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CollectBloodEntry(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	collect_id = models.CharField(max_length=50,)
	datetime = models.DateTimeField(auto_now_add=True,)
	donor_visit_id = models.ForeignKey('blood_bank.DonorVisitLive', on_delete=models.CASCADE, related_name='%(class)s_donor_visit_id')
	donor_id = models.ForeignKey('blood_bank.DonorRegistrationsLive', on_delete=models.CASCADE, related_name='%(class)s_donor_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	blood_unit = models.CharField(max_length=50,)
	expiry_date = models.DateField(blank=True, null=True,)

	class Meta:
		abstract = True

        
class CollectBloodEntryLive(CollectBloodEntry):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class CollectBloodEntryTemp(CollectBloodEntry):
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


class CollectBloodEntryHistory(CollectBloodEntry):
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



class CollectBloodEntryAudit(CollectBloodEntry):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CollectBloodEntry_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CollectBloodEntry_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CollectPlateletEntry(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	collect_id = models.CharField(max_length=50,)
	datetime = models.DateTimeField(auto_now_add=True,)
	donor_visit_id = models.ForeignKey('blood_bank.DonorVisitLive', on_delete=models.CASCADE, related_name='%(class)s_donor_visit_id')
	donor_id = models.ForeignKey('blood_bank.DonorRegistrationsLive', on_delete=models.CASCADE, related_name='%(class)s_donor_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	platelet_unit = models.CharField(max_length=50,)
	expiry_date = models.DateField(blank=True, null=True,)

	class Meta:
		abstract = True
class CollectPlateletEntryLive(CollectPlateletEntry):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class CollectPlateletEntryTemp(CollectPlateletEntry):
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


class CollectPlateletEntryHistory(CollectPlateletEntry):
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



class CollectPlateletEntryAudit(CollectPlateletEntry):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CollectPlateletEntry_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CollectPlateletEntry_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ComponentsStock(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	collect_id = models.CharField(max_length=50,)
	separation_id = models.CharField(max_length=50,blank=True, null=True ,)
	datetime = models.DateTimeField(auto_now_add=True,)
	donor_visit_id = models.ForeignKey('blood_bank.DonorVisitLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_donor_visit_id')
	donor_id = models.ForeignKey('blood_bank.DonorRegistrationsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_donor_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_components')
	component_unit = models.IntegerField(blank=True, null=True,)
	available_stock = models.IntegerField(blank=True, null=True,)
	expiry_date = models.DateField(blank=True, null=True,)

	class Meta:
		abstract = True
class ComponentsStockLive(ComponentsStock):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ComponentsStockTemp(ComponentsStock):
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


class ComponentsStockHistory(ComponentsStock):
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



class ComponentsStockAudit(ComponentsStock):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ComponentsStock_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ComponentsStock_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DonorResultDetail(models.Model):
    code = models.CharField(max_length=50,blank=True, null=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    result_id = models.CharField(max_length=50,blank=True, null=True)
    donor_visit_id = models.ForeignKey('blood_bank.DonorVisitLive', on_delete=models.CASCADE, related_name='%(class)s_donor_visit_id')
    date = models.DateField(blank=True, null=True,)
    donor_id = models.ForeignKey('blood_bank.DonorRegistrationsLive', on_delete=models.CASCADE, related_name='%(class)s_donor_id')
    weight = models.CharField(max_length=50,blank=True, null=True,)
    pulse = models.CharField(max_length=50,blank=True, null=True,)
    hb = models.CharField(max_length=50,blank=True, null=True,)
    blood_pressure = models.CharField(max_length=50,blank=True, null=True,)
    temperature = models.CharField(max_length=50,blank=True, null=True,)
    donate_previous = models.CharField(max_length=50,)
    last_time_donate_date = models.DateField(blank=True, null=True,)
    had_anything = models.JSONField(blank=True, null=True,)
    blood_service = models.JSONField(blank=True, null=True,)
    service_result = models.JSONField(blank=True, null=True,)
    blood_sample = models.CharField(max_length=50,blank=True, null=True ,)
    result_status=models.CharField(max_length=100,default='pending')

    class Meta:
        abstract = True
class   DonorResultDetailLive(DonorResultDetail):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class DonorResultDetailTemp(DonorResultDetail):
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


class DonorResultDetailHistory(DonorResultDetail):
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



class DonorResultDetailAudit(DonorResultDetail):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DonorResultDetail_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DonorResultDetail_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BloodRequestWard(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    request_id = models.CharField(max_length=50,)
    request_date = models.DateTimeField(auto_now_add=True,)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
    admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
    blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
    blood_unit = models.IntegerField(blank=True, null=True,)
    received_blood_unit = models.IntegerField(blank=True, null=True,default="0.0", )
    purpose = models.CharField(max_length=50,blank=True, null=True ,)
    request = models.IntegerField(blank=True, null=True,)
    blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_components')
    issue_status=models.CharField(max_length=50,null=True,blank=True)

    class Meta:
        abstract = True

        
class BloodRequestWardLive(BloodRequestWard):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodRequestWardTemp(BloodRequestWard):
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


class BloodRequestWardHistory(BloodRequestWard):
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



class BloodRequestWardAudit(BloodRequestWard):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodRequestWard_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodRequestWard_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ExternalBloodIssue(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	issue_id = models.CharField(max_length=50,)
	issue_date = models.DateTimeField(auto_now_add=True,)
	request_id = models.ForeignKey('blood_bank.ExternalBloodRequestLive', on_delete=models.CASCADE, related_name='%(class)s_request_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	issued_blood_unit = models.IntegerField(blank=True, null=True,)
	request_blood_unit = models.IntegerField(blank=True, null=True,)
	blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_components')

	class Meta:
		abstract = True
class ExternalBloodIssueLive(ExternalBloodIssue):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class ExternalBloodIssueTemp(ExternalBloodIssue):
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


class ExternalBloodIssueHistory(ExternalBloodIssue):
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



class ExternalBloodIssueAudit(ExternalBloodIssue):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ExternalBloodIssue_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ExternalBloodIssue_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BloodIssueMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	issue_id = models.CharField(max_length=50,)
	issue_date = models.DateTimeField(auto_now_add=True,)
	enter_request_id = models.ForeignKey('blood_bank.ExternalBloodRequestLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_enter_request_id')
	inter_request_id = models.ForeignKey('blood_bank.BloodRequestWardLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_inter_request_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	issued_blood_unit = models.IntegerField(blank=True, null=True,)
	request_blood_unit = models.IntegerField(blank=True, null=True,)
	blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_components')
	issue_type = models.CharField(max_length=50,)

	class Meta:
		abstract = True
class BloodIssueMainLive(BloodIssueMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodIssueMainTemp(BloodIssueMain):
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


class BloodIssueMainHistory(BloodIssueMain):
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



class BloodIssueMainAudit(BloodIssueMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodIssueMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodIssueMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InternalBloodIssue(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	issue_id = models.CharField(max_length=50,)
	issue_date = models.DateTimeField(auto_now_add=True,)
	request_id = models.ForeignKey('blood_bank.BloodRequestWardLive', on_delete=models.CASCADE, related_name='%(class)s_request_id')
	blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group')
	issued_blood_unit = models.IntegerField(blank=True, null=True,)
	request_blood_unit = models.IntegerField(blank=True, null=True,)
	blood_components = models.ForeignKey('blood_bank.BloodComponentsMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_blood_components')

	class Meta:
		abstract = True
class InternalBloodIssueLive(InternalBloodIssue):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class InternalBloodIssueTemp(InternalBloodIssue):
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


class InternalBloodIssueHistory(InternalBloodIssue):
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



class InternalBloodIssueAudit(InternalBloodIssue):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InternalBloodIssue_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InternalBloodIssue_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class BloodServiceMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	service_name = models.CharField(max_length=50,)
	blood_service_description = models.TextField()

	class Meta:
		abstract = True
class BloodServiceMasterLive(BloodServiceMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class BloodServiceMasterTemp(BloodServiceMaster):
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


class BloodServiceMasterHistory(BloodServiceMaster):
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



class BloodServiceMasterAudit(BloodServiceMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='BloodServiceMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='BloodServiceMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status



