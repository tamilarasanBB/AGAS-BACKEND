from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class AccessSiteInfection(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True ,)
    access_site_infection = models.CharField(max_length=60,blank=True, null=True ,)
    status = models.BooleanField(default=True,blank=True, null=True ,)
    description = models.TextField(blank=True, null=True ,)

    class Meta:
        abstract = True
class AccessSiteInfectionLive(AccessSiteInfection):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)

    def __str__(self):
        return self.code


class AccessSiteInfectionTemp(AccessSiteInfection):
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


class AccessSiteInfectionHistory(AccessSiteInfection):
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



class AccessSiteInfectionAudit(AccessSiteInfection):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AccessSiteInfection_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AccessSiteInfection_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class AddDrugsDialysis(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True ,)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	medicine_name = models.ForeignKey('master.GenericMedicine', on_delete=models.CASCADE, related_name='%(class)s_medicine_name',blank=True, null=True ,)
	rout = models.CharField(max_length=200,blank=True, null=True ,)
	dosage_pr_adm = models.CharField(max_length=200,)
	remark = models.CharField(max_length=200,blank=True, null=True ,)
	batch_no = models.CharField(max_length=200,blank=True, null=True ,)
	expiry_date = models.DateField(blank=True, null=True ,)
	quantity = models.IntegerField(blank=True, null=True,)
	administered_by = models.CharField(max_length=200,blank=True, null=True ,)
	doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor')
	date_time = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True
class AddDrugsDialysisLive(AddDrugsDialysis):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class AddDrugsDialysisTemp(AddDrugsDialysis):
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


class AddDrugsDialysisHistory(AddDrugsDialysis):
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

class AddDrugsDialysisAudit(AddDrugsDialysis):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='AddDrugsDialysis_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='AddDrugsDialysis_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class IntraDialysisPerHourInput(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
	time = models.TimeField(blank=True, null=True)
	bp_mmhg1 = models.CharField(max_length=50,blank=True, null=True)
	bp_mmhg2 = models.CharField(max_length=50,blank=True, null=True)
	bp_time = models.CharField(max_length=50,blank=True, null=True)
	pulse = models.CharField(max_length=50,blank=True, null=True)
	total_uf_removal = models.CharField(max_length=50,blank=True, null=True)
	uf_rate = models.CharField(max_length=50,blank=True, null=True)
	blood_pump_flow_rate = models.CharField(max_length=50,blank=True, null=True)
	heparine_pump_infusion_rate = models.CharField(max_length=50,blank=True, null=True)
	dialysate_temp = models.CharField(max_length=50,blank=True, null=True)
	conductivity = models.CharField(max_length=50,blank=True, null=True)
	venus_pressure = models.CharField(max_length=50,blank=True, null=True)
	dialysate_pressure = models.CharField(max_length=50,blank=True, null=True)
	tmp = models.CharField(max_length=50,blank=True, null=True)
	dialysis_time = models.TimeField(blank=True, null=True)
	dialysis_flow_rate = models.CharField(max_length=50,blank=True, null=True)
	remark = models.CharField(max_length=50,blank=True, null=True ,)
	sign = models.CharField(max_length=50,blank=True, null=True ,)

	class Meta:
		abstract = True

class IntraDialysisPerHourInputLive(IntraDialysisPerHourInput):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class IntraDialysisPerHourInputTemp(IntraDialysisPerHourInput):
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

class IntraDialysisPerHourInputHistory(IntraDialysisPerHourInput):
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

class IntraDialysisPerHourInputAudit(IntraDialysisPerHourInput):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IntraDialysisPerHourInput_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IntraDialysisPerHourInput_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PermanentAccess(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
	prim_aces = models.ForeignKey('master.PermanentAccessMasterLive', on_delete=models.CASCADE, related_name='%(class)s_prim_aces',blank=True, null=True)
	date_initiation = models.CharField(max_length=500,blank=True, null=True)
	doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_name',blank=True, null=True)
	access_site = models.ForeignKey('master.AccessSiteLive', on_delete=models.CASCADE, related_name='%(class)s_access_site',blank=True, null=True)
	date_failure = models.DateField(blank=True, null=True)
	remark = models.CharField(max_length=500,blank=True, null=True)
	hospital_name = models.CharField(max_length=500,blank=True, null=True)
    
	class Meta:
		abstract = True
class PermanentAccessLive(PermanentAccess):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class PermanentAccessTemp(PermanentAccess):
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


class PermanentAccessHistory(PermanentAccess):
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



class PermanentAccessAudit(PermanentAccess):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PermanentAccess_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PermanentAccess_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status



class PostDialysisDetails(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
    status = models.ForeignKey('master.DialysisStatusMasterLive', on_delete=models.CASCADE, related_name='%(class)s_status',blank=True, null=True)
    closing_attendent = models.ForeignKey('master.ClosingAttendentLive', on_delete=models.CASCADE, related_name='%(class)s_closing_attendent',blank=True, null=True)
    completion_status = models.ForeignKey('master.CompletionStatusMasterLive', on_delete=models.CASCADE, related_name='%(class)s_completion_status',blank=True, null=True)
    end_time = models.DateField(blank=True, null=True)
    duration = models.CharField(max_length=50,blank=True, null=True)
    next_day_dialysis = models.DateField(blank=True, null=True)
    shift = models.ForeignKey('master.DialysisShiftMasterLive', on_delete=models.CASCADE, related_name='%(class)s_shift',blank=True, null=True)
    bp_sitting_max = models.CharField(max_length=50,blank=True, null=True)
    bp_sitting_min = models.CharField(max_length=50,blank=True, null=True)
    bp_standing_max = models.CharField(max_length=50,blank=True, null=True)
    bp_standing_min = models.CharField(max_length=50,blank=True, null=True)
    respiration = models.CharField(max_length=50,blank=True, null=True)
    pulse_sitting = models.CharField(max_length=50,blank=True, null=True)
    pulse_standing = models.CharField(max_length=50,blank=True, null=True)
    temperature = models.CharField(max_length=50,blank=True, null=True)
    measured_wt = models.CharField(max_length=50,blank=True, null=True)
    wheelchair_wt = models.CharField(max_length=50,blank=True, null=True)
    prosthetic_wt = models.CharField(max_length=50,blank=True, null=True)
    condition_assessment = models.CharField(max_length=50,blank=True, null=True)
    prolonged_bleeding_at_punctured_sites = models.CharField(max_length=3,blank=True, null=True)
    weight_lost = models.CharField(max_length=50,blank=True, null=True)
    fluid_removed = models.CharField(max_length=50,blank=True, null=True)
    uf_rate = models.CharField(max_length=50,blank=True, null=True)
    heparin_left = models.CharField(max_length=50,blank=True, null=True)
    total_heparin_infused = models.CharField(max_length=50,blank=True, null=True)
    dialyzer_rating = models.ForeignKey('master.DialyzerRatingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_dialyzer_rating',blank=True, null=True)
    bruit_thrill = models.ForeignKey('master.BruitThrillLive', on_delete=models.CASCADE, related_name='%(class)s_bruit_thrill',blank=True, null=True)
    minimum_bp_max = models.CharField(max_length=50,blank=True, null=True)
    minimum_bp_min = models.CharField(max_length=50,blank=True, null=True)
    minimum_bp_time = models.CharField(max_length=50,blank=True, null=True)
    dialysis_odometer_end_eating = models.CharField(max_length=50,blank=True, null=True)
    completion_notes = models.TextField(blank=True, null=True)
    next_pre_dialysis_notes = models.TextField(blank=True, null=True)

    cause_esrd = models.CharField(max_length=100,blank=True, null=True)
    kt_v = models.CharField(max_length=100,blank=True, null=True ,)
    # blood_flow = models.CharField(max_length=100,blank=True, null=True ,)
    acc_qb = models.CharField(max_length=100,blank=True, null=True ,) 
    access = models.ForeignKey('master.DialysisAccessMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_access_dia')

    # tca = models.CharField(max_length=100,) --next_day_dialysis
    # outcome = models.CharField(max_length=100,) --condition_assessment
    

    class Meta:
        abstract = True

class PostDialysisDetailsLive(PostDialysisDetails):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)

    def __str__(self):
        return self.code

class PostDialysisDetailsTemp(PostDialysisDetails):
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

class PostDialysisDetailsHistory(PostDialysisDetails):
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

class PostDialysisDetailsAudit(PostDialysisDetails):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PostDialysisDetails_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PostDialysisDetails_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PostDialysisDischargeSheet(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
	cause_esrd = models.CharField(max_length=100,blank=True, null=True)
	duration_of_dialysis = models.CharField(max_length=100,blank=True, null=True)
	coexisting_comorbidities = models.CharField(max_length=100,blank=True, null=True)
	access = models.ForeignKey('master.DialysisAccessMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_access')
	status = models.ForeignKey('master.DialysisStatusMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_status')
	duration = models.ForeignKey('master.DialysisDurationLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_duration')
	bp = models.CharField(max_length=100,blank=True, null=True)
	kt_v = models.CharField(max_length=100,blank=True, null=True)
	acc_qb = models.CharField(max_length=100,blank=True, null=True)
	outcome = models.CharField(max_length=100,blank=True, null=True)
	recommendations = models.CharField(max_length=100,blank=True, null=True)
	tca = models.CharField(max_length=100,blank=True, null=True)
	nephrologist = models.TextField(blank=True, null=True)

	class Meta:
		abstract = True

class PostDialysisDischargeSheetLive(PostDialysisDischargeSheet):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class PostDialysisDischargeSheetTemp(PostDialysisDischargeSheet):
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

class PostDialysisDischargeSheetHistory(PostDialysisDischargeSheet):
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

class PostDialysisDischargeSheetAudit(PostDialysisDischargeSheet):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PostDialysisDischargeSheet_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PostDialysisDischargeSheet_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreDialysisAssessment(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	chest_auscultation_clear = models.BooleanField(default=False, )
	peripheral_edema = models.BooleanField(default=False, )
	pressure_limit_set = models.BooleanField(default=False, )
	physical_chest_pain_discompfort = models.BooleanField(default=False, )
	recent_surgery_injuries_trauma_bleeding = models.BooleanField(default=False, )
	intra_dialysis = models.BooleanField(default=False, )
	breakfast = models.BooleanField(default=False, )

	class Meta:
		abstract = True

class PreDialysisAssessmentLive(PreDialysisAssessment):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class PreDialysisAssessmentTemp(PreDialysisAssessment):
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

class PreDialysisAssessmentHistory(PreDialysisAssessment):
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

class PreDialysisAssessmentAudit(PreDialysisAssessment):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreDialysisAssessment_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreDialysisAssessment_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreDialysisDetails(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
    pre_post_dialysis = models.CharField(max_length=100,blank=True, null=True)
    status = models.ForeignKey('master.DialysisStatusMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_status')
    physian = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_physian')
    primary_dialysis_theraphy = models.ForeignKey('master.PrimaryDialysisTheropistLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_primary_dialysis_theraphy')
    secondry_dialysis_theraphy = models.ForeignKey('master.SecondryDialysisTheropistLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_secondry_dialysis_theraphy')
    password = models.CharField(max_length=100,blank=True, null=True)
    cannulation_nurse = models.ForeignKey('master.CannulationNurseLive', on_delete=models.CASCADE, related_name='%(class)s_cannulation_nurse',blank=True, null=True)
    location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_location',blank=True, null=True)
    machine_name = models.ForeignKey('master.MachineNameLive', on_delete=models.CASCADE, related_name='%(class)s_machine_name',blank=True, null=True)
    asset_type = models.ForeignKey('master.AssetTypeLive', on_delete=models.CASCADE, related_name='%(class)s_asset_type',blank=True, null=True)
    bruit_thrill = models.ForeignKey('master.BruitThrillLive', on_delete=models.CASCADE, related_name='%(class)s_bruit_thrill',blank=True, null=True)
    access_site = models.ForeignKey('master.AccessSiteLive', on_delete=models.CASCADE, related_name='%(class)s_access_site',blank=True, null=True)
    access_site_infection = models.ForeignKey('nephrology.AccessSiteInfectionLive', on_delete=models.CASCADE, related_name='%(class)s_access_site_infection',blank=True, null=True)
    iso_uf = models.ForeignKey('master.IsoUfLive', on_delete=models.CASCADE, related_name='%(class)s_iso_uf',blank=True, null=True)
    dialysis_type = models.ForeignKey('master.DialysateTypeLive', on_delete=models.CASCADE, related_name='%(class)s_dialysis_type',blank=True, null=True)
    other_staff = models.CharField(max_length=100,blank=True, null=True ,)
    completion_status = models.ForeignKey('master.CompletionStatusMasterLive', on_delete=models.CASCADE, related_name='%(class)s_completion_status',blank=True, null=True)
    needle_type = models.ForeignKey('master.NeedleTypeLive', on_delete=models.CASCADE, related_name='%(class)s_needle_type',blank=True, null=True)
    dialyser = models.ForeignKey('master.DialyzerLive', on_delete=models.CASCADE, related_name='%(class)s_dialyser',blank=True, null=True)
    bundle_volume = models.CharField(max_length=100,blank=True, null=True ,)
    reprocess_number = models.CharField(max_length=100,blank=True, null=True ,)
    reprocessed_date = models.DateField(blank=True, null=True)
    rating = models.ForeignKey('master.RatingLive', on_delete=models.CASCADE, related_name='%(class)s_rating',blank=True, null=True)
    single_used_dialyzer = models.CharField(max_length=100,blank=True, null=True ,)
    bp_sitting_max = models.CharField(max_length=50,blank=True, null=True ,)
    bp_sitting_min = models.CharField(max_length=50,blank=True, null=True ,)
    bp_standing_max = models.CharField(max_length=50,blank=True, null=True ,)
    bp_standing_min = models.CharField(max_length=50,blank=True, null=True ,)
    respiration = models.CharField(max_length=50,blank=True, null=True ,)
    pulse_sitting = models.CharField(max_length=50,blank=True, null=True ,)
    pulse_standing = models.CharField(max_length=50,blank=True, null=True ,)
    tempreture = models.CharField(max_length=50,blank=True, null=True ,)
    measured_wt = models.CharField(max_length=50,blank=True, null=True ,)
    wheelchair_wt = models.CharField(max_length=50,blank=True, null=True ,)
    prosthetic_wt = models.CharField(max_length=50,blank=True, null=True ,)
    condition_assessment = models.CharField(max_length=100,blank=True, null=True ,)
    assessment = models.CharField(max_length=100,blank=True, null=True ,)
    current_wt = models.CharField(max_length=100,blank=True, null=True ,)
    previous_wt = models.CharField(max_length=100,blank=True, null=True ,)
    weight_change = models.CharField(max_length=100,blank=True, null=True ,)
    dry_wt_date = models.DateField(blank=True, null=True)
    target_wt = models.CharField(max_length=100,blank=True, null=True ,)
    excess = models.CharField(max_length=100,blank=True, null=True ,)
    duration = models.CharField(max_length=100,blank=True, null=True ,)
    target_uf_vol_kg = models.CharField(max_length=100,blank=True, null=True ,)
    target_ufr_vol_kg_hr = models.CharField(max_length=100,blank=True, null=True ,)
    anticoagulation = models.ForeignKey('master.AnticoagulationLive', on_delete=models.CASCADE, related_name='%(class)s_anticoagulation',blank=True, null=True)
    heparin_type = models.ForeignKey('master.HeparinTypeLive', on_delete=models.CASCADE, related_name='%(class)s_heparin_type',blank=True, null=True)
    initial_dose = models.CharField(max_length=100,blank=True, null=True ,)
    interim_dose = models.CharField(max_length=100,blank=True, null=True ,)
    total_heparin_bolus = models.CharField(max_length=100,blank=True, null=True ,)
    hourly = models.CharField(max_length=100,blank=True, null=True ,)
    unit_in_syringe = models.CharField(max_length=100,blank=True, null=True ,)
    dialysis_odometer_str_reading = models.CharField(max_length=100,blank=True, null=True ,)
    pre_dialysis_assessment = models.CharField(max_length=100,blank=True, null=True ,)
    fluids_volume_ml = models.CharField(max_length=100,blank=True, null=True ,)
    iso_ufs = models.BooleanField(default=False, blank=True, null=True)
    access_site_infections = models.BooleanField(default=False, blank=True, null=True)
    # access_site_ifo = models.BooleanField(default=False, blank=True, null=True)
    # iso_uf_uf = models.BooleanField(default=False, blank=True, null=True)

    class Meta:
        abstract = True
        

class PreDialysisDetailsLive(PreDialysisDetails):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)

    def __str__(self):
        return self.code

class PreDialysisDetailsTemp(PreDialysisDetails):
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

class PreDialysisDetailsHistory(PreDialysisDetails):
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

class PreDialysisDetailsAudit(PreDialysisDetails):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreDialysisDetails_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreDialysisDetails_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreEquipPreparationPreDialysis(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
	pre_equip_name = models.ManyToManyField('master.PreEquipPreparationMasterLive', related_name='%(class)s_pre_equip_name',blank=True)

	class Meta:
		abstract = True

class PreEquipPreparationPreDialysisLive(PreEquipPreparationPreDialysis):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class PreEquipPreparationPreDialysisTemp(PreEquipPreparationPreDialysis):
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

class PreEquipPreparationPreDialysisHistory(PreEquipPreparationPreDialysis):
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

class PreEquipPreparationPreDialysisAudit(PreEquipPreparationPreDialysis):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreEquipPreparationPreDialysis_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreEquipPreparationPreDialysis_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PrescriptionDialysis(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
	dr_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_dr_name',blank=True, null=True)
	prescription_date = models.DateField()
	s_date = models.DateField()
	e_date = models.DateField()
	dry_weight = models.CharField(max_length=100,blank=True, null=True ,)
	dry_weight_date = models.DateField()
	diagnosis = models.CharField(max_length=100,blank=True, null=True ,)
	day1 = models.ForeignKey('master.DialysisDayMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_day1')
	shift1 = models.ForeignKey('master.DialysisShiftMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_shift1')
	duration = models.ForeignKey('master.DialysisDurationLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_duration')
	day2 = models.ForeignKey('master.DialysisDayMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_day2')
	weekly_frequency = models.ForeignKey('master.WeeklyFrequencyLive', on_delete=models.CASCADE, related_name='%(class)s_weekly_frequency')
	shift2 = models.ForeignKey('master.DialysisShiftMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_shift2')
	day3 = models.ForeignKey('master.DialysisDayMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_day3')
	shift3 = models.ForeignKey('master.DialysisShiftMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_shift3')
	dialysis_membrane = models.ForeignKey('master.DialysisMembraneMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_dialysis_membrane')
	day4 = models.ForeignKey('master.DialysisDayMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_day4')
	shift4 = models.ForeignKey('master.DialysisShiftMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_shift4')
	day5 = models.ForeignKey('master.DialysisDayMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_day5')
	shift5 = models.ForeignKey('master.DialysisShiftMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_shift5')
	dialysis_type = models.ForeignKey('master.DialysateTypeLive', on_delete=models.CASCADE, related_name='%(class)s_dialysis_type')
	dialyzer = models.ForeignKey('master.DialyzerLive', on_delete=models.CASCADE, related_name='%(class)s_dialyzer')
	dialysate_temperature = models.CharField(max_length=100,blank=True, null=True ,)
	k_meql = models.CharField(max_length=100,blank=True, null=True ,)
	ca_meal = models.CharField(max_length=100,blank=True, null=True ,)
	mg_meal = models.CharField(max_length=100,blank=True, null=True ,)
	glucose = models.CharField(max_length=100,blank=True, null=True ,)
	target_bvp = models.CharField(max_length=100,blank=True, null=True ,)
	dialysate_flow = models.CharField(max_length=100,blank=True, null=True ,)
	profile1 = models.CharField(max_length=100,blank=True, null=True ,)
	blood_flow = models.CharField(max_length=100,blank=True, null=True ,)
	profile2 = models.CharField(max_length=100,blank=True, null=True ,)
	bicarb = models.CharField(max_length=100,blank=True, null=True ,)
	profile3 = models.CharField(max_length=100,blank=True, null=True ,)
	na_meql = models.CharField(max_length=100,blank=True, null=True ,)
	profile4 = models.CharField(max_length=100,blank=True, null=True ,)
	uf_rate = models.CharField(max_length=100,blank=True, null=True ,)
	ufr_profile = models.CharField(max_length=100,blank=True, null=True ,)
	heparin_type = models.ForeignKey('master.HeparinTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_heparin_type')
	initial_dose = models.CharField(max_length=100,blank=True, null=True ,)
	interim_dose = models.CharField(max_length=100,blank=True, null=True ,)
	total_heparin_bolus = models.CharField(max_length=100,blank=True, null=True ,)
	hourly = models.CharField(max_length=100,blank=True, null=True ,)
	cut_off_time = models.CharField(max_length=100,blank=True, null=True ,)
	heparin_profile = models.CharField(max_length=100,blank=True, null=True ,)
	comments = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True

class PrescriptionDialysisLive(PrescriptionDialysis):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class PrescriptionDialysisTemp(PrescriptionDialysis):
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

class PrescriptionDialysisHistory(PrescriptionDialysis):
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

class PrescriptionDialysisAudit(PrescriptionDialysis):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PrescriptionDialysis_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PrescriptionDialysis_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
    
    

class IntraDialysisNew(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
    status = models.ForeignKey('master.DialysisStatusMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_status')
    completion_status = models.ForeignKey('master.CompletionStatusMasterLive', on_delete=models.CASCADE, related_name='%(class)s_completion_status',blank=True, null=True)
                            
    class Meta:
        abstract = True

class IntraDialysisNewLive(IntraDialysisNew):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)

    def __str__(self):
        return self.code


    
    

class IntraDialysis(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.CharField(max_length=30,blank=True, null=True)
	visit_id = models.CharField(max_length=30,blank=True, null=True)
	status = models.CharField(max_length=30,blank=True, null=True)
	completion_status = models.ForeignKey('master.CompletionStatusMasterLive', on_delete=models.CASCADE, related_name='%(class)s_completion_status',blank=True, null=True)
                                  
	class Meta:
		abstract = True

class IntraDialysisLive(IntraDialysis):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code



class IntraDialysisTemp(IntraDialysis):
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


class IntraDialysisHistory(IntraDialysis):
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



class IntraDialysisAudit(IntraDialysis):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='IntraDialysis_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='IntraDialysis_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

#manii

class TemporaryAccess(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
	temp_aces = models.ForeignKey('master.TemporaryAccessMasterLive', on_delete=models.CASCADE, related_name='%(class)s_prim_aces',blank=True, null=True)
	date_initiation = models.CharField(max_length=500,blank=True, null=True)
	doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_name',blank=True, null=True)
	access_site = models.ForeignKey('master.AccessSiteLive', on_delete=models.CASCADE, related_name='%(class)s_access_site',blank=True, null=True)
	date_failure = models.DateField(blank=True, null=True)
	remark = models.CharField(max_length=500,blank=True, null=True)
	hospital_name = models.CharField(max_length=500,blank=True, null=True)
    
	class Meta:
		abstract = True
            

class TemporaryAccessLive(TemporaryAccess):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code

class TemporaryAccessTemp(TemporaryAccess):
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

class TemporaryAccessHistory(TemporaryAccess):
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


class TemporaryAccessAudit(TemporaryAccess):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='temporaryAccess_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='temporaryAccess_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


# class DialysisScheduleLive(models.Model):
#     STATUS=(
#     ('active','active'),
#     ('inactive','inactive'),
#     )
# 	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
#     schedule_id=models.CharField(max_length=100,unique=True)
#     department=models.CharField(max_length=100)
#     sub_dept=models.CharField(max_length=100)
#     shifting_date=models.DateField()
#     shift=models.ForeignKey("Shift",on_delete=models.CASCADE)
#     status=models.CharField(max_length=100,choices=STATUS,default='active')
#     created_at=models.DateTimeField(auto_now_add=True)
#     def _str_(self):
#         return self.schedule_id


class SessionNote(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
    time = models.TimeField(blank=True, null=True)
    plan = models.TextField(blank=True, null=True)
    intervention = models.TextField(blank=True, null=True)
    evalution = models.TextField(blank=True, null=True)

    class Meta:
        abstract = True

class SessionNoteLive(SessionNote):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='SessionNoteLive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='SessionNoteLive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code



class SessionNoteTemp(SessionNote):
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


class SessionNoteHistory(SessionNote):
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



class SessionNoteAudit(SessionNote):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='SessionNote_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='SessionNote_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

#mani


class Nationality(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	name = models.CharField(max_length=60,)
	description = models.TextField()

	class Meta:
		abstract = True
class NationalityLive(Nationality):
	code = models.CharField(max_length=50, primary_key=True)
	is_deactivate = models.BooleanField(default=False)

	def __str__(self):
		return self.code


class NationalityTemp(Nationality):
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


class NationalityHistory(Nationality):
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



class NationalityAudit(Nationality):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Nationality_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Nationality_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
    

class PostEquip_preparation(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)

    post_preparation=models.ManyToManyField('master.PostEquipPreparationMasterLive',blank=True,null=True, related_name='post_equip_prepareds_for')
    location=models.ForeignKey('master.LocationMasterLive',on_delete=models.CASCADE,null=True,blank=True)
    
    class Meta:
        abstract = True

class PostEquip_preparationLive(PostEquip_preparation):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PostEquipPreparationlive_post_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PostEquipPreparationlive_post_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code




# PrescriptionDialysis- model dialysis membarine


class Incident(models.Model):
    code = models.CharField(max_length=50)
    session = models.ForeignKey('nephrology.SessionNoteLive',on_delete=models.CASCADE,related_name='incidents',blank=True,null=True)
    visit = models.ForeignKey('registration.PatientVisitMainsLive',on_delete=models.SET_NULL,blank=True,null=True)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive',on_delete=models.SET_NULL,blank=True,null=True)
    time = models.TimeField(blank=True, null=True)
    type = models.CharField(max_length=100, blank=True, null=True)   # simple text instead of choices
    cannulation_nurse = models.ForeignKey('master.CannulationNurseLive', on_delete=models.CASCADE, related_name='%(class)s_cannulation_nurses',blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    unusual_event = models.TextField(blank=True, null=True)
    discarded = models.BooleanField(default=False,blank=True, null=True)
    
    class Meta:
        abstract = True
    
    
class IncidentLive(Incident):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='IncidentLive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='IncidentLive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code