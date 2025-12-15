from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class RISReport(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	description = models.TextField()
	conclusion = models.TextField()
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')

	class Meta:
		abstract = True

class RISReportLive(RISReport):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='RISReportlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='RISReportlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class RISReportTemp(RISReport):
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


class RISReportHistory(RISReport):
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



class RISReportAudit(RISReport):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='RISReport_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='RISReport_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class LabPendingInvestigation(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True,null=True)
    ptid = models.CharField(max_length=100,unique=False ,)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
    admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
    bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
    select_test = models.ForeignKey('master.LabTestOrderLive', on_delete=models.CASCADE, related_name='%(class)s_select_doctor',blank=True,null=True)
    doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_select_doctor',blank=True,null=True)
    outsource = models.BooleanField(default=False, )
    investigation_status_2 = models.CharField(max_length=100,blank=True, null=True ,)
    investigation_status = models.CharField(max_length=100,blank=True, null=True ,choices=[('waiting', 'Waiting'), ('completed', 'Completed')],)
    source_status = models.CharField(max_length=100,blank=True, null=True ,)
    service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
    order_date_time = models.DateTimeField(auto_now_add=True,)
    validated_at = models.DateTimeField(blank=True, null=True,)
    result_entry_at = models.DateTimeField(blank=True, null=True,)
    report_generated_at = models.DateTimeField(blank=True, null=True,)

    class Meta:
        abstract = True

class LabPendingInvestigationLive(LabPendingInvestigation):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    ptid = models.CharField(max_length=100,unique=False ,)
    created_by = models.ForeignKey(User, related_name='LabPendingInvestigationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LabPendingInvestigationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class LabPendingInvestigationTemp(LabPendingInvestigation):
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


class LabPendingInvestigationHistory(LabPendingInvestigation):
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



class LabPendingInvestigationAudit(LabPendingInvestigation):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='LabPendingInvestigation_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='LabPendingInvestigation_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class PendingInvestigationIPD(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ptid = models.CharField(max_length=100,)
	test_id = models.CharField(max_length=100,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	profile_id = models.CharField(max_length=100,blank=True, null=True ,)
	profile_name = models.ForeignKey('master.ProfileChargeMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_profile_name')
	service_name = models.ForeignKey('master.ServiceChargeMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_admission_id')
	service_category = models.ForeignKey('master.ServiceCategoryLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_category')
	service_sub_category = models.ForeignKey('master.ServiceSubCategoryLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_sub_category')
	service_department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_department')
	service_sub_department = models.ForeignKey('master.ServiceSubDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_sub_department')
	date_time = models.DateTimeField(auto_now_add=True,)
	status = models.CharField(max_length=100,blank=True, null=True ,choices=[('waiting', 'Waiting'), ('completed', 'Completed')],)
	source_status = models.CharField(max_length=100,blank=True, null=True ,)
	validated_at = models.DateTimeField(blank=True, null=True,)
	result_entry_at_ipd = models.DateTimeField(blank=True, null=True,)
	outsource = models.BooleanField(default=False, )
	status_2 = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class PendingInvestigationIPDLive(PendingInvestigationIPD):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PendingInvestigationIPDlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PendingInvestigationIPDlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PendingInvestigationIPDTemp(PendingInvestigationIPD):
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


class PendingInvestigationIPDHistory(PendingInvestigationIPD):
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



class PendingInvestigationIPDAudit(PendingInvestigationIPD):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PendingInvestigationIPD_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PendingInvestigationIPD_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PendingInvestigationmain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ptid = models.CharField(max_length=100,)
	test_id = models.CharField(max_length=100,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	profile_id = models.CharField(max_length=100,)
	profile_name = models.CharField(max_length=100,)
	department = models.CharField(max_length=100,)
	sub_department = models.CharField(max_length=100,)
	outsource = models.BooleanField(default=False, )
	date_time = models.DateTimeField()
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	requisition_id = models.CharField(max_length=500,blank=True, null=True ,)

	class Meta:
		abstract = True

class PendingInvestigationmainLive(PendingInvestigationmain):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PendingInvestigationmainlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PendingInvestigationmainlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PendingInvestigationmainTemp(PendingInvestigationmain):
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


class PendingInvestigationmainHistory(PendingInvestigationmain):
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



class PendingInvestigationmainAudit(PendingInvestigationmain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PendingInvestigationmain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PendingInvestigationmain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class RISPendingInvestigationmain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	test_id = models.CharField(max_length=100,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
	service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service')
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')

	class Meta:
		abstract = True

class RISPendingInvestigationmainLive(RISPendingInvestigationmain):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='RISPendingInvestigationmainlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='RISPendingInvestigationmainlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class RISPendingInvestigationmainTemp(RISPendingInvestigationmain):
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


class RISPendingInvestigationmainHistory(RISPendingInvestigationmain):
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



class RISPendingInvestigationmainAudit(RISPendingInvestigationmain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='RISPendingInvestigationmain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='RISPendingInvestigationmain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status





class SampleCollected(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    ptid = models.CharField(max_length=100,)
    test_id = models.CharField(max_length=100,)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
    bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
    service_name = models.CharField(max_length=100,)
    profile_name = models.CharField(max_length=100,)
    package_name = models.CharField(max_length=100,)
    date_time = models.DateTimeField(auto_now_add=True,)
    department = models.CharField(max_length=100,)
    sub_department = models.CharField(max_length=100,)
    status = models.CharField(max_length=100,choices=[('waiting', 'Waiting'), ('completed', 'Completed')],)
    source_status = models.CharField(max_length=100,blank=True, null=True ,)
    validated_at = models.DateTimeField(blank=True, null=True,)
    result_entry_at = models.DateTimeField(blank=True, null=True,)
    doctor_id = models.CharField(max_length=100,)
    outsource = models.BooleanField(default=False, )
    location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
    requisition_id = models.CharField(max_length=500,blank=True, null=True ,)

    class Meta:
        abstract = True

class SampleCollectedLive(SampleCollected):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SampleCollectedlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SampleCollectedlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class SampleCollectedTemp(SampleCollected):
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


class SampleCollectedHistory(SampleCollected):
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



class SampleCollectedAudit(SampleCollected):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SampleCollected_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SampleCollected_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class SampleCollectedIPD(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ptid = models.CharField(max_length=100,)
	test_id = models.CharField(max_length=100,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	profile_id = models.CharField(max_length=100,blank=True, null=True ,)
	profile_name = models.CharField(max_length=100,blank=True, null=True ,)
	date_time = models.DateTimeField(auto_now_add=True,)
	department = models.CharField(max_length=100,blank=True, null=True ,)
	sub_department = models.CharField(max_length=100,blank=True, null=True ,)
	status = models.CharField(max_length=100,choices=[('waiting', 'Waiting'), ('completed', 'Completed')],)
	source_status = models.CharField(max_length=100,blank=True, null=True ,)
	validated_at = models.DateTimeField(blank=True, null=True,)
	result_entry_at = models.DateTimeField(blank=True, null=True,)
	doctor_id = models.CharField(max_length=100,)
	outsource = models.BooleanField(default=False, )
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')

	class Meta:
		abstract = True

class SampleCollectedIPDLive(SampleCollectedIPD):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SampleCollectedIPDlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SampleCollectedIPDlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class SampleCollectedIPDTemp(SampleCollectedIPD):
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


class SampleCollectedIPDHistory(SampleCollectedIPD):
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



class SampleCollectedIPDAudit(SampleCollectedIPD):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SampleCollectedIPD_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SampleCollectedIPD_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class LabResultEntry(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	test_id = models.ForeignKey('laboratory.PendingInvestigationmainLive', on_delete=models.CASCADE, related_name='%(class)s_test_id')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	range = models.CharField(max_length=100,blank=True, null=True ,)
	value = models.CharField(max_length=100,blank=True, null=True ,)
	units = models.CharField(max_length=100,blank=True, null=True ,)
	outsource = models.BooleanField(default=False, )
	status = models.CharField(max_length=100,blank=True, null=True ,choices=[('in_range', 'In_range'), ('out_range', 'Out_range')],)
	requisition_id = models.CharField(max_length=500,blank=True, null=True ,)

	class Meta:
		abstract = True

class LabResultEntryLive(LabResultEntry):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='LabResultEntrylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LabResultEntrylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class LabResultEntryTemp(LabResultEntry):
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


class LabResultEntryHistory(LabResultEntry):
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



class LabResultEntryAudit(LabResultEntry):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='LabResultEntry_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='LabResultEntry_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class LabSampleCollected(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	pat_id = models.ForeignKey('laboratory.LabPendingInvestigationLive', on_delete=models.CASCADE, related_name='%(class)s_pat_id')
	test_id = models.CharField(max_length=100,)
	date_time = models.DateTimeField(auto_now_add=True,)
	profile_name = models.ForeignKey('master.ProfileMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_profile_name')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	requisition_id = models.CharField(max_length=500,blank=True, null=True ,)
	outsource = models.BooleanField(default=False, )
	source_status = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class LabSampleCollectedLive(LabSampleCollected):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='LabSampleCollectedlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LabSampleCollectedlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class LabSampleCollectedTemp(LabSampleCollected):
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


class LabSampleCollectedHistory(LabSampleCollected):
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



class LabSampleCollectedAudit(LabSampleCollected):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='LabSampleCollected_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='LabSampleCollected_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class SampleCollection(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    ptid = models.CharField(max_length=100,)
    test_id = models.CharField(max_length=100,)
    lab_service_name = models.CharField(max_length=100,)
    type_of_sample = models.CharField(max_length=100,)
    volume = models.CharField(max_length=100,)
    technician_name = models.CharField(max_length=100,)
    date_time = models.DateTimeField(auto_now_add=True,)
    requisition_id = models.CharField(max_length=500,blank=True, null=True ,)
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
    sample_barcode = models.CharField(
        max_length=100,
        help_text="tube/container barcode ID"
    )
    barcode_image = models.ImageField(
        upload_to="barcodes/",
        blank=True,
        null=True
    )

    class Meta:
        abstract = True

class SampleCollectionLive(SampleCollection):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SampleCollectionlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SampleCollectionlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class SampleCollectionTemp(SampleCollection):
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


class SampleCollectionHistory(SampleCollection):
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



class SampleCollectionAudit(SampleCollection):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SampleCollection_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SampleCollection_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class LabResultEntryRecords(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ptid = models.CharField(max_length=100,blank=True, null=True ,)
	test_id = models.CharField(max_length=100,blank=True, null=True ,)
	profile_id = models.CharField(max_length=100,blank=True, null=True ,)
	profile_name = models.CharField(max_length=100,blank=True, null=True ,)
	service_name = models.CharField(max_length=100,blank=True, null=True ,)
	range = models.CharField(max_length=100,blank=True, null=True ,)
	value = models.CharField(max_length=100,blank=True, null=True ,)
	units = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class LabResultEntryRecordsLive(LabResultEntryRecords):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='LabResultEntryRecordslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='LabResultEntryRecordslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    def __str__(self):
        return self.code


class LabResultEntryRecordsTemp(LabResultEntryRecords):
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


class LabResultEntryRecordsHistory(LabResultEntryRecords):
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



class LabResultEntryRecordsAudit(LabResultEntryRecords):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='LabResultEntryRecords_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='LabResultEntryRecords_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PAPSMEAR(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid_id = models.CharField(max_length=100,)
	test_id = models.CharField(max_length=100,)
	template = models.TextField()

	class Meta:
		abstract = True

class PAPSMEARLive(PAPSMEAR):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PAPSMEARlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PAPSMEARlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PAPSMEARTemp(PAPSMEAR):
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


class PAPSMEARHistory(PAPSMEAR):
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



class PAPSMEARAudit(PAPSMEAR):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PAPSMEAR_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PAPSMEAR_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ValidationRecord(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ptid = models.CharField(max_length=100,)
	uhid = models.CharField(max_length=100,)
	validated_by = models.CharField(max_length=100,)
	date_time = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True

class ValidationRecordLive(ValidationRecord):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ValidationRecordlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ValidationRecordlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ValidationRecordTemp(ValidationRecord):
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


class ValidationRecordHistory(ValidationRecord):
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



class ValidationRecordAudit(ValidationRecord):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ValidationRecord_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ValidationRecord_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


# chandru
class LabTestResultTemp(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    uhid = models.ForeignKey(
        'registration.PatientsRegistrationsAllInOneLive',
        on_delete=models.CASCADE,
        related_name='%(class)s_uhid'
    )
    visit_id = models.ForeignKey(
        'registration.PatientVisitMainsLive',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='%(class)s_visit_id'
    )
    doctor_name = models.ForeignKey(
        'master.DoctorTableLive',
        on_delete=models.CASCADE,
        related_name='%(class)s_select_doctor',
        blank=True,
        null=True
    )
    service_name = models.ForeignKey(
        'master.ServiceMasterLive',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='%(class)s_service_name'
    )
    status = models.CharField(max_length=50, null=True, blank=True)
    test_range = models.CharField(max_length=50,null=True, blank=True)  # or DecimalField
    value = models.FloatField(null=True, blank=True)       # or DecimalField

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.uhid})"

class LabTestResultMain(models.Model):
    name = models.CharField(max_length=100, null=True, blank=True)
    uhid = models.ForeignKey(
        'registration.PatientsRegistrationsAllInOneLive',
        on_delete=models.CASCADE,
        related_name='%(class)s_uhid'
    )
    visit_id = models.ForeignKey(
        'registration.PatientVisitMainsLive',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='%(class)s_visit_id'
    )
    doctor_name = models.ForeignKey(
        'master.DoctorTableLive',
        on_delete=models.CASCADE,
        related_name='%(class)s_select_doctor',
        blank=True,
        null=True
    )
    service_name = models.ForeignKey(
        'master.ServiceMasterLive',
        on_delete=models.CASCADE,
        blank=True,
        null=True,
        related_name='%(class)s_service_name'
    )
    status = models.CharField(max_length=50, null=True, blank=True)
    test_range = models.CharField(max_length=50,null=True, blank=True)  
    value = models.FloatField(null=True, blank=True)    

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.uhid})"
    
    
    
    
    
#MANIIIIIIIIII

from master.models import *
class TubeTypeMaster(models.Model):
    """
    Tube / Container master
    e.g. EDTA (Purple), SERUM (Yellow), FLUORIDE (Grey), URINE_CONTAINER, STOOL_CONTAINER
    """
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    tube_name = models.CharField(max_length=100)      # EDTA / SERUM / FLUORIDE...
    color = models.CharField(max_length=50, blank=True, null=True)  # Purple / Yellow / Grey...
    sample_type = models.ForeignKey(                  # BLOOD / URINE / STOOL...
        "master.SampleMasterLive",
        on_delete=models.CASCADE,
        related_name='%(class)s_sample_type',
        null=True,
        blank=True,
    )
    min_volume_ml = models.FloatField(
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='TubeTypeMaster_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TubeTypeMaster_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)

    def __str__(self):
        return f"{self.tube_name} ({self.sample_type.sample_name if self.sample_type else ''})"