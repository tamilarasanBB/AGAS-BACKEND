from django.db import models
#from django.contrib.auth.models import User
from user_management.models import *


# MS setup models
class MSRegistration(models.Model):
    mservice_id = models.CharField(max_length=20,primary_key=True)
    mservice_name = models.CharField(max_length=100)
    arguments = models.JSONField(null=True,blank=True)
    arguments_list = models.TextField(null=True,blank=True)
    required_parameter = models.TextField(null=True,blank=True)
    optional_parameter = models.TextField(null=True,blank=True)
    is_authenticate = models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
	
    def formatted_mservice_name(self):
        # Replace underscores with spaces in mservice_name
        return self.mservice_name.replace('_', ' ')
    def __str__(self):
        return str(self.mservice_id)
    
class ModuleRegistration(models.Model):
    module_name = models.CharField(max_length=250,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def str(self):
        return str(self.module_name)

class MsToModuleMapping(models.Model):
    mservice_id = models.OneToOneField(MSRegistration,on_delete=models.CASCADE,related_name='ms_id')
    module_id = models.ForeignKey(ModuleRegistration,on_delete=models.CASCADE,related_name='module_id')

    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def str(self):
        return str(self.module_id)	


class AppRegistration(models.Model):
    app_name = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.app_name)


class ModelRegistration(models.Model):
    app_name = models.ForeignKey(AppRegistration, on_delete=models.CASCADE, related_name='app_name_model_reg')
    model_name = models.CharField(max_length=100, )

    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.model_name)


class IdGenSetUp(models.Model):
    app_name = models.ForeignKey(AppRegistration, on_delete=models.CASCADE, related_name='app_name_registration',null=True,blank=True)
    model_name = models.OneToOneField(ModelRegistration, on_delete=models.CASCADE, related_name='model_name_idgsu')
    prefix = models.CharField(max_length=10, )
    id_padding = models.PositiveIntegerField()
    SUFFIX_TYPE = (
        ('alpha_numeric', 'Alpha Numeric'),
        ('alpha', 'Alpha'),
        ('numeric', 'Numeric'),
        ('YYYYMMDD', 'YYYYMMDD'),
        ('YYMMDD', 'YYMMDD'),
        ('YYMM', 'YYMM')
    )
    suffix_type = models.CharField(max_length=15, choices=SUFFIX_TYPE)
    suffix_length = models.PositiveIntegerField()
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    created_by = models.ForeignKey(User, related_name='IdGenSetUp_created_by', on_delete=models.CASCADE,null=True)
    updated_by = models.ForeignKey(User, related_name='IdGenSetUp_updated_by', on_delete=models.CASCADE,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.prefix)


class IdGeneration(models.Model):
    id_gen_setup=models.ForeignKey(IdGenSetUp, on_delete=models.CASCADE,null=True,blank=True)
    next_id = models.CharField(max_length=100, )
    current_id = models.CharField(max_length=100, )
    previous_id = models.CharField(max_length=100, )
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    created_by = models.ForeignKey(User, related_name='IdGeneration_created_by', on_delete=models.CASCADE,null=True)
    updated_by = models.ForeignKey(User, related_name='IdGeneration_updated_by', on_delete=models.CASCADE,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Next Id {self.next_id} | Current Id {self.current_id} | Previous Id {self.previous_id}'


class DelegateRecords(models.Model):
    """
    This is common model for all the models to record the delegates details
    """
    # add if any extra fields needed
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    custom_record_id = models.CharField(max_length=50, primary_key=True)
    table_name = models.ForeignKey(ModelRegistration, on_delete=models.CASCADE, related_name='model_name_mcd')
    delegate_to = models.ForeignKey(User, on_delete=models.CASCADE, related_name="delegate_to")

    def __str__(self):
        return self.custom_record_id


class AuthorizeRequest(models.Model):
    WORKFLOW_TYPE = (
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete')
    )
    table_name = models.ForeignKey(ModelRegistration, on_delete=models.CASCADE, related_name='table_name_approval')
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    record_id = models.CharField(max_length=100)
    workflow_type = models.CharField(max_length=15, choices=WORKFLOW_TYPE,null=True,blank=True)
    sender_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sender_user')
    approval_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='approval_user')
    next_approval_user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, related_name='approval_user_next')
    is_authorized = models.BooleanField(default=False)
    is_authorized_return = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

class WorkflowMapping(models.Model):
    WORKFLOW_TYPE = (
        ('create', 'Create'),
        ('update', 'Update'),
        ('delete', 'Delete')
    )
    table_name = models.ForeignKey(ModelRegistration, on_delete=models.CASCADE, related_name='table_name_workflow_mapping')
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    self_authorized = models.BooleanField(default=False)
    same_user_authorized = models.BooleanField(default=False)
    send_to_authorized = models.BooleanField(default=False)
    workflow = models.ForeignKey('workflow.WorkflowSetup', on_delete=models.CASCADE, related_name='workflow_setup_workflow_mapping',null=True,blank=True)
    workflow_authorize = models.BooleanField(default=False)
    workflow_type = models.CharField(max_length=15, choices=WORKFLOW_TYPE,null=True,blank=True)
    update_by = models.ForeignKey('user_management.User', on_delete=models.CASCADE, blank=True, null=True,related_name="workflow_mapping_update_by")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

class ApprovalRecords(models.Model):
    STATUS_TYPE = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('started processing', 'Started Processing'),
    )
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    model_name = models.ForeignKey(ModelRegistration, on_delete=models.CASCADE, related_name='table_name_approval_records')
    record_id = models.CharField(max_length=100)
    approval_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='approval_records_user')
    record_status = models.CharField(max_length=40, choices=STATUS_TYPE,default='pending')
 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)



class GenericReport(models.Model):
    name = models.CharField(max_length=50)
    view_msname = models.CharField(max_length=100)
    filter_ms_name = models.CharField(max_length=100)
    filters = models.JSONField()
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)

    created_by = models.ForeignKey('user_management.User',on_delete=models.CASCADE)
    updated_by = models.ForeignKey('user_management.User',on_delete=models.CASCADE,blank=True,null=True,related_name="genericreport_updated_by")
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
class ModelPrefixConfigure(models.Model):
    model_name = models.ForeignKey(ModelRegistration, on_delete=models.CASCADE, related_name='model_name_prefix')  # Store model reference
    prefix = models.CharField(max_length=20)  # Define a prefix for IDs
    date_format = models.CharField(max_length=20, choices=[('YYYYMMDD', 'YYYYMMDD'),('YYMMDD', 'YYMMDD'), ('YYMM', 'YYMM')], default='YYYYMMDD')  # Date format choice
    length = models.PositiveIntegerField(default=6)  # Length of the generated ID
    previous_id = models.CharField(max_length=20,null=True,blank=True,editable=False)
    def __str__(self):
        return f"{self.model_name} - {self.prefix}"
    
    
import time, random

def generate_hybrid_id(name):
    """
    Generates a highly unique ID:
    - 3-letter prefix from model name
    - 7 digits from microsecond timestamp
    - 3 random digits
    Example: AUD-4839205123
    """
    pre = name[:3].upper()

    # 7 digits from microseconds (0–9,999,999)
    time_part = int(time.time() * 1000000) % 10000000

    # 3-digit random number (100–999)
    random_part = random.randint(100, 999)

    return f"{pre}-{time_part:07d}{random_part:03d}"
    
    
class AuditLog(models.Model):
	id = models.CharField(max_length=25,primary_key=True, unique=True, blank=True, editable=False)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, related_name="%(class)s_user")
	action = models.CharField(max_length=20,blank=True, null=True ,)
	model_name = models.CharField(max_length=100,blank=True, null=True ,)
	object_id = models.CharField(max_length=50,blank=True, null=True ,)
	description = models.TextField(blank=True, null=True,)
	ip_address = models.GenericIPAddressField(protocol="both", unpack_ipv4=True, blank=True, null=True,)
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='AuditLogcreated_by',null=True,blank=True)
	updated_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='AuditLogupdated_by',null=True,blank=True)
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def _str_(self):
		return self.action
	def save(self, *args, **kwargs):
		if not self.id:
			self.id =  generate_hybrid_id("AuditLog")
			new =  True
		super().save(*args, **kwargs)



class DataChangeLog(models.Model):
    id = models.CharField(max_length=25,primary_key=True, unique=True, blank=True, editable=False)
    audit_log = models.ForeignKey('mainapp.AuditLog', on_delete=models.CASCADE, blank=True, null=True, related_name='%(class)s_audit_log')
    field_name = models.CharField(max_length=100, blank=True, null=True)
    old_value = models.TextField(blank=True, null=True)
    new_value = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='DataChangeLogcreated_by', null=True, blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='DataChangeLogupdated_by', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.field_name or ""

    def save(self, *args, **kwargs):
        if not self.id:
            self.id = generate_hybrid_id("DataChangeLog")
        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at']
