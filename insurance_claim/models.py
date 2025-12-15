from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class InsurancePaymentDetailMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	receipt_no = models.CharField(max_length=50,)
	pay_type = models.ForeignKey('master.PaymentModeLive', on_delete=models.CASCADE, related_name='%(class)s_pay_type')
	location_id = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_location_id')
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	patient_type = models.CharField(max_length=15,)
	date_time = models.DateTimeField(auto_now_add=True,)
	total_payable_amt = models.FloatField()
	total_paid_amt = models.FloatField()

	class Meta:
		abstract = True
class InsurancePaymentDetailMainLive(InsurancePaymentDetailMain):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class InsurancePaymentDetailMainTemp(InsurancePaymentDetailMain):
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


class InsurancePaymentDetailMainHistory(InsurancePaymentDetailMain):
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



class InsurancePaymentDetailMainAudit(InsurancePaymentDetailMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InsurancePaymentDetailMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InsurancePaymentDetailMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IPDInsuranceChecklistParent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	checklist_no = models.CharField(max_length=255,)
	checklist_date = models.DateField()
	bill_no = models.ForeignKey('in_patient.IPDBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')

	class Meta:
		abstract = True
class IPDInsuranceChecklistParentLive(IPDInsuranceChecklistParent):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class IPDInsuranceChecklistParentTemp(IPDInsuranceChecklistParent):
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


class IPDInsuranceChecklistParentHistory(IPDInsuranceChecklistParent):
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



class IPDInsuranceChecklistParentAudit(IPDInsuranceChecklistParent):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IPDInsuranceChecklistParent_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IPDInsuranceChecklistParent_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InsuranceChecklistParent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	checklist_no = models.CharField(max_length=255,)
	checklist_date = models.DateField()
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	lou_no = models.CharField(max_length=255,)
	claim_no = models.CharField(max_length=255,)
	batch_no = models.CharField(max_length=255,)
	bill_datetime = models.DateTimeField()
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	bill_amt = models.FloatField()
	net_amt = models.FloatField()

	class Meta:
		abstract = True
class InsuranceChecklistParentLive(InsuranceChecklistParent):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class InsuranceChecklistParentTemp(InsuranceChecklistParent):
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


class InsuranceChecklistParentHistory(InsuranceChecklistParent):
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



class InsuranceChecklistParentAudit(InsuranceChecklistParent):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InsuranceChecklistParent_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InsuranceChecklistParent_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InsuranceRaisingQueries(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	bill_datetime = models.DateTimeField()
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	bill_amt = models.FloatField()
	net_amt = models.FloatField()
	question = models.CharField(max_length=50,)
	answer = models.CharField(max_length=50,)

	class Meta:
		abstract = True
class InsuranceRaisingQueriesLive(InsuranceRaisingQueries):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class InsuranceRaisingQueriesTemp(InsuranceRaisingQueries):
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


class InsuranceRaisingQueriesHistory(InsuranceRaisingQueries):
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



class InsuranceRaisingQueriesAudit(InsuranceRaisingQueries):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InsuranceRaisingQueries_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InsuranceRaisingQueries_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InsurancePaymentBillDetail(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	receipt_no = models.CharField(max_length=50,)
	bill_id = models.CharField(max_length=50,)
	claim_amount = models.FloatField()
	paid_amount = models.FloatField()
	date_time = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True
class InsurancePaymentBillDetailLive(InsurancePaymentBillDetail):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class InsurancePaymentBillDetailTemp(InsurancePaymentBillDetail):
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

class InsurancePaymentBillDetailHistory(InsurancePaymentBillDetail):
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

class InsurancePaymentBillDetailAudit(InsurancePaymentBillDetail):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InsurancePaymentBillDetail_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InsurancePaymentBillDetail_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InsuranceCheckListMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	checklist_name = models.CharField(max_length=255,)
	description = models.TextField()

	class Meta:
		abstract = True
class InsuranceCheckListMasterLive(InsuranceCheckListMaster):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class InsuranceCheckListMasterTemp(InsuranceCheckListMaster):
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

class InsuranceCheckListMasterHistory(InsuranceCheckListMaster):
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

class InsuranceCheckListMasterAudit(InsuranceCheckListMaster):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InsuranceCheckListMaster_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InsuranceCheckListMaster_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IPDInsuranceChecklistChild(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	checklist_no = models.CharField(max_length=255,)
	checklist_date = models.DateField()
	document_name = models.CharField(max_length=255,)
	prepare_status = models.CharField(max_length=50,)

	class Meta:
		abstract = True
class IPDInsuranceChecklistChildLive(IPDInsuranceChecklistChild):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class IPDInsuranceChecklistChildTemp(IPDInsuranceChecklistChild):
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


class IPDInsuranceChecklistChildHistory(IPDInsuranceChecklistChild):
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


class IPDInsuranceChecklistChildAudit(IPDInsuranceChecklistChild):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IPDInsuranceChecklistChild_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IPDInsuranceChecklistChild_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InsuranceChecklistChild(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	checklist_no = models.CharField(max_length=255,)
	checklist_date = models.DateField()
	document_name = models.CharField(max_length=255,)
	prepare_status = models.CharField(max_length=50,)

	class Meta:
		abstract = True
class InsuranceChecklistChildLive(InsuranceChecklistChild):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class InsuranceChecklistChildTemp(InsuranceChecklistChild):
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


class InsuranceChecklistChildHistory(InsuranceChecklistChild):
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


class InsuranceChecklistChildAudit(InsuranceChecklistChild):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InsuranceChecklistChild_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InsuranceChecklistChild_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Insurance_Claim_Acknowledge(models.Model):
    bill_no=models.CharField(max_length=255)
    bill_datetime=models.DateTimeField()
    uhid=models.CharField(max_length=50)
    bill_amt=models.CharField(max_length=50)
    net_amt=models.CharField(max_length=50)
    claim_amt=models.CharField(max_length=50)
    acknowledge=models.CharField(max_length=50)
    status=models.CharField(max_length=50)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)


class InsuranceMailTemplate(models.Model):
    code = models.CharField(max_length=50, primary_key=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)

    template_name = models.CharField(max_length=255)
    subject = models.CharField(max_length=255, blank=True)
    content = models.TextField()

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.template_name














#  ashwin additional models.py
# class InsuranceSettlement(models.Model):
#     SETTLEMENT_TYPES = [
#         ('full_insurance', 'Full Insurance Settlement'),
#         ('partial', 'Partial Settlement'),
#         ('patient_only', 'Patient Settlement'),
#         ('writeoff', 'Write-Off'),
#         ('bad_debt', 'Bad Debt'),
#     ]
    
#     bill = models.OneToOneField('registration.OpdBillingMainLive', on_delete=models.CASCADE, related_name='settlement')
#     settlement_type = models.CharField(max_length=20, choices=SETTLEMENT_TYPES)
    
#     # Amounts
#     total_amount = models.DecimalField(max_digits=10, decimal_places=2)
#     insurance_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
#     patient_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
#     writeoff_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
#     balance_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
#     # Details
#     settlement_date = models.DateField()
#     settled_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
#     notes = models.TextField(blank=True)
    
#     # Status
#     is_completed = models.BooleanField(default=False)
#     created_at = models.DateTimeField(auto_now_add=True)
    
#     def save(self, *args, **kwargs):
#         # Calculate balance
#         self.balance_amount = self.total_amount - (self.insurance_paid + self.patient_paid + self.writeoff_amount)
        
#         # Check if settled
#         if self.balance_amount <= 0:
#             self.is_completed = True
#             self.bill.claim_status = 'settled'
#             self.bill.save()
        
#         super().save(*args, **kwargs)
    
#     def __str__(self):
#         return f"{self.bill.bill_no} - {self.settlement_type}"

# class WriteOffRequest(models.Model):
#     STATUS_CHOICES = [
#         ('pending', 'Pending Approval'),
#         ('approved', 'Approved'),
#         ('rejected', 'Rejected'),
#         ('reversed', 'Reversed'),
#     ]
    
#     bill = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE)
#     requested_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='writeoff_requests')
#     requested_date = models.DateTimeField(auto_now_add=True)
#     writeoff_amount = models.DecimalField(max_digits=10, decimal_places=2)
#     reason = models.TextField()
#     supporting_docs = models.FileField(upload_to='writeoff_docs/', blank=True)
    
    
#     approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_writeoffs')
#     approved_date = models.DateTimeField(null=True, blank=True)
#     approval_notes = models.TextField(blank=True)
#     status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
#     created_at = models.DateTimeField(auto_now_add=True)
    
#     def __str__(self):
#         return f"Write-off {self.bill.bill_no} - {self.status}"





