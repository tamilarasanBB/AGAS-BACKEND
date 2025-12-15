from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class NursingNotesSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	date_time = models.TimeField()
	nursing_notes = models.TextField()
	name_sign = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class NursingNotesSubLive(NursingNotesSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='NursingNotesSublive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='NursingNotesSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class NursingNotesSubTemp(NursingNotesSub):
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


class NursingNotesSubHistory(NursingNotesSub):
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



class NursingNotesSubAudit(NursingNotesSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='NursingNotesSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='NursingNotesSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Advice(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	advice = models.TextField()
	follow_up_date = models.DateField()
	advice_status = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class AdviceLive(Advice):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='Advicelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Advicelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class AdviceTemp(Advice):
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


class AdviceHistory(Advice):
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



class AdviceAudit(Advice):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Advice_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Advice_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class CaseSummery(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	hospital_number = models.CharField(max_length=100,)
	dead_on_arrival = models.CharField(max_length=100,)
	date_of_death = models.DateField()
	consultant = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_consultant')
	department = models.ForeignKey('master.ClinicalDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_department')
	medical_history = models.CharField(max_length=100,)
	physical_findings = models.CharField(max_length=100,)
	investigation = models.CharField(max_length=100,)
	management = models.CharField(max_length=100,)
	treatment_after_discharge = models.CharField(max_length=100,)
	recommendation = models.CharField(max_length=100,)
	follow_up = models.CharField(max_length=100,)
	day = models.CharField(max_length=100,)
	date = models.DateField()
	time = models.TimeField()
	name_sign = models.CharField(max_length=100,)
	doctor_notes = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class CaseSummeryLive(CaseSummery):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CaseSummerylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CaseSummerylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class CaseSummeryTemp(CaseSummery):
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


class CaseSummeryHistory(CaseSummery):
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



class CaseSummeryAudit(CaseSummery):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CaseSummery_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CaseSummery_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ChemotherapyTreatmentSheet(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	stage = models.CharField(max_length=100,)
	weight = models.CharField(max_length=100,)
	height = models.CharField(max_length=100,)
	bsa = models.CharField(max_length=100,)
	histology = models.CharField(max_length=100,)
	drugs = models.CharField(max_length=100,)
	dose_m2 = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class ChemotherapyTreatmentSheetLive(ChemotherapyTreatmentSheet):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheetlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheetlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ChemotherapyTreatmentSheetTemp(ChemotherapyTreatmentSheet):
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


class ChemotherapyTreatmentSheetHistory(ChemotherapyTreatmentSheet):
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



class ChemotherapyTreatmentSheetAudit(ChemotherapyTreatmentSheet):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheet_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheet_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ChemotherapyTreatmentSheetSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	date = models.DateField()
	blood_pressure = models.CharField(max_length=100,)
	patient_temperature = models.CharField(max_length=100,)
	white_blood_cells = models.CharField(max_length=100,)
	hemoglobin = models.CharField(max_length=100,)
	platelet_count = models.CharField(max_length=100,)
	urea_electrolytes_creatinine = models.CharField(max_length=100,)
	remark1 = models.CharField(max_length=100,)
	remark2 = models.CharField(max_length=100,)
	remark3 = models.CharField(max_length=100,)
	remark4 = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class ChemotherapyTreatmentSheetSubLive(ChemotherapyTreatmentSheetSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheetSublive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheetSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ChemotherapyTreatmentSheetSubTemp(ChemotherapyTreatmentSheetSub):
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


class ChemotherapyTreatmentSheetSubHistory(ChemotherapyTreatmentSheetSub):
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



class ChemotherapyTreatmentSheetSubAudit(ChemotherapyTreatmentSheetSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheetSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ChemotherapyTreatmentSheetSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ConsentChemotherapy(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
    date = models.DateField()
    time = models.TimeField()
    patient_email = models.EmailField()	
    informed_by_doctor = models.CharField(max_length=100,)
    have = models.CharField(max_length=100,)
    language = models.CharField(max_length=100,)
    patient_signature = models.CharField(max_length=100,)
    patient_relative_signature = models.CharField(max_length=100,)
    witness = models.CharField(max_length=100,)
    diagnosis = models.TextField()
    chemotherapy_protocol = models.TextField()

    class Meta:
        abstract = True

class ConsentChemotherapyLive(ConsentChemotherapy):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ConsentChemotherapylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ConsentChemotherapylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ConsentChemotherapyTemp(ConsentChemotherapy):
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


class ConsentChemotherapyHistory(ConsentChemotherapy):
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



class ConsentChemotherapyAudit(ConsentChemotherapy):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ConsentChemotherapy_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ConsentChemotherapy_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ConsentKidneyDialysis(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	admission_number = models.CharField(max_length=100,)
	name1 = models.CharField(max_length=100,)
	blood_sample = models.CharField(max_length=100,blank=True, null=True ,)
	po_box_number = models.CharField(max_length=100,blank=True, null=True ,)
	name2 = models.CharField(max_length=100,)
	signature = models.CharField(max_length=100,blank=True, null=True ,)
	id_number = models.CharField(max_length=100,blank=True, null=True ,)
	witnessed_admitted_nurse = models.CharField(max_length=200,blank=True, null=True ,)
	date = models.DateField(blank=True, null=True,)
	time = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class ConsentKidneyDialysisLive(ConsentKidneyDialysis):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ConsentKidneyDialysislive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ConsentKidneyDialysislive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ConsentKidneyDialysisTemp(ConsentKidneyDialysis):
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


class ConsentKidneyDialysisHistory(ConsentKidneyDialysis):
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



class ConsentKidneyDialysisAudit(ConsentKidneyDialysis):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ConsentKidneyDialysis_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ConsentKidneyDialysis_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DentalTreatmentDetailsMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dental_treatment_id = models.CharField(max_length=10,unique=False ,)
	patient_uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_patient_uhid')
	patient_visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_patient_visit_id')
	treatment_notes = models.TextField(blank=True, null=True,)
	treatment_date = models.DateField()
	treatment_status = models.CharField(max_length=10,)
	dentist = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_dentist')

	class Meta:
		abstract = True

class DentalTreatmentDetailsMainLive(DentalTreatmentDetailsMain):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    dental_treatment_id = models.CharField(max_length=10,unique=True ,)
    created_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsMainlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsMainlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    def __str__(self):
        return self.code


class DentalTreatmentDetailsMainTemp(DentalTreatmentDetailsMain):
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


class DentalTreatmentDetailsMainHistory(DentalTreatmentDetailsMain):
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



class DentalTreatmentDetailsMainAudit(DentalTreatmentDetailsMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Diagnosis(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	attendance = models.CharField(max_length=100,choices=[('EMERGENCY_ACUTE', 'Emergency_acute')],)
	diagnosis_type = models.CharField(max_length=100,choices=[('PRINCIPAL', 'Principal')],)
	category = models.CharField(max_length=100,choices=[('PRIMARY', 'Primary')],)
	diagnosis = models.CharField(max_length=100,blank=True, null=True ,)
	d_grg_code = models.CharField(max_length=100,)
	state_of_diagnosis = models.CharField(max_length=100,choices=[('PRINCIPAL', 'Principal')],)
	adverse_effect = models.CharField(max_length=100,choices=[('PRIMARY', 'Primary')],)
	visit_date = models.DateField(blank=True, null=True,)

	class Meta:
		abstract = True

class DiagnosisLive(Diagnosis):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='Diagnosislive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Diagnosislive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class DiagnosisTemp(Diagnosis):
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


class DiagnosisHistory(Diagnosis):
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



class DiagnosisAudit(Diagnosis):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Diagnosis_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Diagnosis_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DoctorNotes(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	date = models.DateTimeField()
	diagnosis = models.CharField(max_length=1000,blank=True, null=True ,)
	duration_on_dialysis = models.CharField(max_length=1000,blank=True, null=True ,)
	current_medications = models.CharField(max_length=1000,blank=True, null=True ,)
	general_status = models.CharField(max_length=500,blank=True, null=True ,)
	access_site = models.CharField(max_length=500,blank=True, null=True ,)
	blood_pressure = models.CharField(max_length=500,blank=True, null=True ,)
	qb_rate = models.CharField(max_length=500,blank=True, null=True ,)
	ultrafiltration = models.CharField(max_length=500,blank=True, null=True ,)
	investication = models.CharField(max_length=500,blank=True, null=True ,)
	plan = models.CharField(max_length=5000,blank=True, null=True ,)

	class Meta:
		abstract = True

class DoctorNotesLive(DoctorNotes):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DoctorNoteslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DoctorNoteslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class DoctorNotesTemp(DoctorNotes):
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


class DoctorNotesHistory(DoctorNotes):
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



class DoctorNotesAudit(DoctorNotes):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DoctorNotes_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DoctorNotes_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class EmrInfo(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	visit_date = models.DateTimeField(blank=True, null=True,)
	record_type = models.CharField(max_length=100,blank=True, null=True ,choices=[('OPD', 'Opd'), ('IPD', 'Ipd')],)

	class Meta:
		abstract = True

class EmrInfoLive(EmrInfo):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='EmrInfolive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='EmrInfolive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class EmrInfoTemp(EmrInfo):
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


class EmrInfoHistory(EmrInfo):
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



class EmrInfoAudit(EmrInfo):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='EmrInfo_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='EmrInfo_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class Examination(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	general_examination = models.CharField(max_length=500,blank=True, null=True ,)
	cardiovascular = models.CharField(max_length=500,blank=True, null=True ,)
	respiration = models.CharField(max_length=500,blank=True, null=True ,)
	gastrointestinal_system = models.CharField(max_length=500,blank=True, null=True ,)
	genitourinary_system = models.CharField(max_length=500,blank=True, null=True ,)
	musculoskeletal = models.CharField(max_length=500,blank=True, null=True ,)
	integumentary = models.CharField(max_length=500,blank=True, null=True ,)
	central_nervous_system = models.CharField(max_length=500,blank=True, null=True ,)
	ent = models.CharField(max_length=500,blank=True, null=True ,)

	class Meta:
		abstract = True

class ExaminationLive(Examination):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='Examinationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Examinationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class ExaminationTemp(Examination):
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


class ExaminationHistory(Examination):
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



class ExaminationAudit(Examination):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='Examination_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='Examination_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class History(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	past_medical_surgical = models.CharField(max_length=500,blank=True, null=True ,)
	family_history = models.CharField(max_length=500,blank=True, null=True ,)
	paediatric_history = models.CharField(max_length=500,blank=True, null=True ,)
	gynaec_obstetric_history = models.CharField(max_length=500,blank=True, null=True ,)
	socioeconomic_history = models.CharField(max_length=500,blank=True, null=True ,)

	class Meta:
		abstract = True

class HistoryLive(History):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='Historylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='Historylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class HistoryTemp(History):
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


class HistoryHistory(History):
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



class HistoryAudit(History):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='History_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='History_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InformedConsent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	date = models.DateField()
	time = models.TimeField()
	mental_state = models.CharField(max_length=1000,blank=True, null=True ,)
	doctor_performing = models.CharField(max_length=1000,blank=True, null=True ,)
	description = models.TextField()
	explain_parent_patient = models.CharField(max_length=1000,blank=True, null=True ,)
	intend_benefits = models.CharField(max_length=1000,blank=True, null=True ,)
	serious_risk = models.CharField(max_length=1000,blank=True, null=True ,)
	extra_procedure = models.CharField(max_length=1000,blank=True, null=True ,)
	alternative_treatment = models.CharField(max_length=1000,blank=True, null=True ,)
	date2 = models.DateField()
	time2 = models.TimeField()
	mental_state2 = models.CharField(max_length=1000,blank=True, null=True ,)
	administering_sedation = models.CharField(max_length=1000,blank=True, null=True ,)
	mode_of_anesthesia = models.CharField(max_length=100,blank=True, null=True ,)
	doctor_name = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor_name')
	dr_explain_procedure = models.CharField(max_length=1000,blank=True, null=True ,)
	benefits_mode_anesthesia = models.CharField(max_length=1000,blank=True, null=True ,)
	alternative = models.CharField(max_length=100,blank=True, null=True ,)
	patient_qst = models.CharField(max_length=100,blank=True, null=True ,)
	patient_explain = models.CharField(max_length=1000,blank=True, null=True ,)
	doctor_signature = models.CharField(max_length=100,blank=True, null=True ,)
	date3 = models.DateField()
	time3 = models.TimeField()
	patient_accept_procedure = models.CharField(max_length=100,blank=True, null=True ,)
	patient_signature = models.CharField(max_length=100,blank=True, null=True ,)
	date4 = models.DateField()
	time4 = models.TimeField()
	patient_understand_procedure = models.CharField(max_length=100,blank=True, null=True ,)
	signature_self = models.CharField(max_length=100,blank=True, null=True ,)
	date5 = models.DateField()
	time5 = models.TimeField()
	signature_guardian = models.CharField(max_length=100,blank=True, null=True ,)
	date6 = models.DateField()
	time6 = models.TimeField()

	class Meta:
		abstract = True

class InformedConsentLive(InformedConsent):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='InformedConsentlive_created_by', on_delete=models.SET_NULL,
                               null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='InformedConsentlive_updated_by', on_delete=models.SET_NULL,
                               null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class InformedConsentTemp(InformedConsent):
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


class InformedConsentHistory(InformedConsent):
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



class InformedConsentAudit(InformedConsent):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InformedConsent_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InformedConsent_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InvestigationProcedure(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	result_status = models.CharField(max_length=50,blank=True, null=True ,default="Pending", )
	ot_required = models.CharField(max_length=50,blank=True, null=True ,)
	investigation_created_at = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True

class InvestigationProcedureLive(InvestigationProcedure):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='InvestigationProcedurelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationProcedurelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    

    def __str__(self):
        return self.code


class InvestigationProcedureTemp(InvestigationProcedure):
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


class InvestigationProcedureHistory(InvestigationProcedure):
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



class InvestigationProcedureAudit(InvestigationProcedure):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InvestigationProcedure_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationProcedure_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InvestigationProcedureTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	investigation_and_procedure = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_investigation_and_procedure')

	class Meta:
		abstract = True

class InvestigationProcedureTempLive(InvestigationProcedureTemp):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='InvestigationProcedureTemplive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationProcedureTemplive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class InvestigationProcedureTempTemp(InvestigationProcedureTemp):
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


class InvestigationProcedureTempHistory(InvestigationProcedureTemp):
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



class InvestigationProcedureTempAudit(InvestigationProcedureTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InvestigationProcedureTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationProcedureTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class MedicalCertificates(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	mc_templates = models.CharField(max_length=100,)
	authorize_dr = models.CharField(max_length=100,)
	finalized = models.BooleanField()

	class Meta:
		abstract = True

class MedicalCertificatesLive(MedicalCertificates):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='MedicalCertificateslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='MedicalCertificateslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class MedicalCertificatesTemp(MedicalCertificates):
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


class MedicalCertificatesHistory(MedicalCertificates):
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



class MedicalCertificatesAudit(MedicalCertificates):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='MedicalCertificates_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='MedicalCertificates_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class NursingNotes(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	diagnosis = models.CharField(max_length=100,)
	hospital_number = models.CharField(max_length=100,)
	chemotherapy_protocol = models.CharField(max_length=100,)

	class Meta:
		abstract = True

class NursingNotesLive(NursingNotes):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='NursingNoteslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='NursingNoteslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class NursingNotesTemp(NursingNotes):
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


class NursingNotesHistory(NursingNotes):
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



class NursingNotesAudit(NursingNotes):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='NursingNotes_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='NursingNotes_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PatientAllergy(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,)
	allergy_type = models.CharField(max_length=100,choices=[('Drug', 'Drug'), ('Food', 'Food'), ('Insect', 'Insect'), ('Latex', 'Latex'), ('Mold', 'Mold')],)
	allergen = models.CharField(max_length=100,choices=[('Drug', 'Drug'), ('Food', 'Food'), ('Insect', 'Insect'), ('Latex', 'Latex')],)
	reaction = models.TextField(blank=True, null=True,)
	pat_allergy_date = models.DateField()

	class Meta:
		abstract = True

class PatientAllergyLive(PatientAllergy):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PatientAllergylive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientAllergylive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class PatientAllergyTemp(PatientAllergy):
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


class PatientAllergyHistory(PatientAllergy):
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



class PatientAllergyAudit(PatientAllergy):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PatientAllergy_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PatientAllergy_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PatientImmunization(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_no = models.CharField(max_length=100,blank=True, null=True ,)
	immunization = models.CharField(max_length=100,)
	immunization_date = models.DateField()
	immunization_created_at = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True

class PatientImmunizationLive(PatientImmunization):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PatientImmunizationlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientImmunizationlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PatientImmunizationTemp(PatientImmunization):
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


class PatientImmunizationHistory(PatientImmunization):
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



class PatientImmunizationAudit(PatientImmunization):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PatientImmunization_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PatientImmunization_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreMedicineMain(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True ,)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True ,)
    doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor',blank=True, null=True ,)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True ,)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,)
    medichine_status = models.CharField(max_length=100,choices=[('Pending', 'Pending'), ('Issued', 'Issued')],default="Pending",blank=True, null=True , )
    created_date = models.DateTimeField(auto_now_add=True,blank=True, null=True ,)

    class Meta:
        abstract = True

class PreMedicineMainLive(PreMedicineMain):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PreMedicineMainlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PreMedicineMainlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class PreMedicineMainTemp(PreMedicineMain):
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


class PreMedicineMainHistory(PreMedicineMain):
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



class PreMedicineMainAudit(PreMedicineMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreMedicineMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreMedicineMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreProceduralChecklist(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	referring_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_referring_doctor')
	other_name = models.CharField(max_length=100,)
	duration = models.CharField(max_length=100,)
	cause_kidney_disease = models.CharField(max_length=1000,)
	comorbidity = models.CharField(max_length=1000,)
	type1 = models.CharField(max_length=1000,)
	site = models.CharField(max_length=1000,)
	duration_use = models.CharField(max_length=1000,)
	others = models.CharField(max_length=1000,)
	reason_last_access_failure = models.CharField(max_length=1000,)
	current_intend_access = models.CharField(max_length=1000,)
	reason_for_current_intended = models.CharField(max_length=1000,)
	procedure_notes = models.CharField(max_length=1000,)
	final_access_site = models.CharField(max_length=1000,)
	surgeon_name = models.CharField(max_length=100,)
	signature = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class PreProceduralChecklistLive(PreProceduralChecklist):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PreProceduralChecklistlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PreProceduralChecklistlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class PreProceduralChecklistTemp(PreProceduralChecklist):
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


class PreProceduralChecklistHistory(PreProceduralChecklist):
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



class PreProceduralChecklistAudit(PreProceduralChecklist):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreProceduralChecklist_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreProceduralChecklist_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PresentingComplaint(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	visit_date = models.DateField(blank=True, null=True,)
	presenting_comp = models.CharField(max_length=50,)
	initial_comp = models.TextField()

	class Meta:
		abstract = True

class PresentingComplaintLive(PresentingComplaint):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='PresentingComplaintlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PresentingComplaintlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class PresentingComplaintTemp(PresentingComplaint):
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


class PresentingComplaintHistory(PresentingComplaint):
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



class PresentingComplaintAudit(PresentingComplaint):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PresentingComplaint_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PresentingComplaint_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status


class ReferralForm(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	referring_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_referring_doctor')
	referral_hospital = models.CharField(max_length=100,blank=True, null=True ,)
	other_names = models.CharField(max_length=100,)
	duration_dialysis = models.CharField(max_length=100,)
	cause_kidney = models.CharField(max_length=1000,)
	comorbidity = models.CharField(max_length=100,)
	reason = models.CharField(max_length=100,)
	current_medication = models.CharField(max_length=1000,blank=True, null=True ,)
	dosage = models.CharField(max_length=1000,blank=True, null=True ,)
	duration = models.TimeField()
	others = models.CharField(max_length=1000,blank=True, null=True ,)
	procedural_notes = models.CharField(max_length=1000,blank=True, null=True ,)

	class Meta:
		abstract = True

class ReferralFormLive(ReferralForm):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ReferralFormlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ReferralFormlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class ReferralFormTemp(ReferralForm):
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


class ReferralFormHistory(ReferralForm):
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



class ReferralFormAudit(ReferralForm):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ReferralForm_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ReferralForm_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class ReferralNotes(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	date = models.DateField()
	doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_doctor')
	register_id = models.CharField(max_length=100,)
	diagnosis = models.TextField()

	class Meta:
		abstract = True

class ReferralNotesLive(ReferralNotes):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ReferralNoteslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ReferralNoteslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class ReferralNotesTemp(ReferralNotes):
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


class ReferralNotesHistory(ReferralNotes):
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



class ReferralNotesAudit(ReferralNotes):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='ReferralNotes_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='ReferralNotes_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class TriageInfo(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
	social_status = models.CharField(max_length=100,blank=True, null=True ,choices=[('single', 'Single'), ('married', 'Married'), ('divorced', 'Divorced'), ('widowed', 'Widowed'), ('separated', 'Separated')],)
	tobacco = models.BooleanField(blank=True, null=True,default=False, )
	tobacco_frequency = models.CharField(max_length=100,blank=True, null=True ,)
	alcohol = models.BooleanField(blank=True, null=True,default=False, )
	alcohol_frequency = models.CharField(max_length=100,blank=True, null=True ,)
	ou = models.BooleanField(blank=True, null=True,default=False, )
	ou_corrected = models.BooleanField(blank=True, null=True,default=False, )
	os = models.BooleanField(blank=True, null=True,default=False, )
	os_corrected = models.BooleanField(blank=True, null=True,default=False, )
	od = models.BooleanField(blank=True, null=True,default=False, )
	od_corrected = models.BooleanField(blank=True, null=True,default=False, )
	heart_disease = models.BooleanField(blank=True, null=True,default=False, )
	diabetes = models.BooleanField(blank=True, null=True,default=False, )
	cancer = models.BooleanField(blank=True, null=True,default=False, )
	other_family_disease = models.CharField(max_length=100,blank=True, null=True ,)
	alert = models.BooleanField(blank=True, null=True,default=False, )
	awake = models.BooleanField(blank=True, null=True,default=False, )
	oriented = models.BooleanField(blank=True, null=True,default=False, )
	unresponsive = models.BooleanField(blank=True, null=True,default=False, )
	response_to_pain = models.BooleanField(blank=True, null=True,default=False, )
	color_pink = models.BooleanField(blank=True, null=True,default=False, )
	color_palle = models.BooleanField(blank=True, null=True,default=False, )
	color_cyanosis = models.BooleanField(blank=True, null=True,default=False, )
	skin_warm = models.BooleanField(blank=True, null=True,default=False, )
	skin_cold = models.BooleanField(blank=True, null=True,default=False, )
	skin_hot = models.BooleanField(blank=True, null=True,default=False, )
	skin_dry = models.BooleanField(blank=True, null=True,default=False, )
	past_htn = models.BooleanField(blank=True, null=True,default=False, )
	past_heart_disease = models.BooleanField(blank=True, null=True,default=False, )
	past_diabetes = models.BooleanField(blank=True, null=True,default=False, )
	past_cancer = models.BooleanField(blank=True, null=True,default=False, )
	past_hiv = models.BooleanField(blank=True, null=True,default=False, )
	past_tb = models.BooleanField(blank=True, null=True,default=False, )
	past_other_disease = models.CharField(max_length=100,blank=True, null=True ,)
	past_surgery_gall_bladder = models.BooleanField(blank=True, null=True,default=False, )
	past_surgery_appendix = models.BooleanField(blank=True, null=True,default=False, )
	past_surgery_hernia = models.BooleanField(blank=True, null=True,default=False, )
	past_surgery_other = models.CharField(max_length=100,blank=True, null=True ,)
	bleeding = models.BooleanField(blank=True, null=True,default=False, )
	skin_intact = models.BooleanField(blank=True, null=True,default=False, )
	skin_other = models.CharField(max_length=100,blank=True, null=True ,)
	shortness_of_breath = models.BooleanField(blank=True, null=True,default=False, )
	coughing = models.BooleanField(blank=True, null=True,default=False, )
	visit_date = models.DateTimeField(auto_now_add=True,blank=True, null=True,)
	vital_bp = models.CharField(max_length=100,blank=True, null=True ,)
	vital_pulse = models.CharField(max_length=100,blank=True, null=True ,)
	vital_temp = models.CharField(max_length=100,blank=True, null=True ,)
	patient_name = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class TriageInfoLive(TriageInfo):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='TriageInfolive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='TriageInfolive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
    
    def __str__(self):
        return self.code


class TriageInfoTemp(TriageInfo):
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


class TriageInfoHistory(TriageInfo):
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



class TriageInfoAudit(TriageInfo):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='TriageInfo_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='TriageInfo_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DentalTreatmentDetailsSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dental_treatment = models.ForeignKey('clinical_management.DentalTreatmentDetailsMainLive', on_delete=models.CASCADE, related_name='%(class)s_dental_treatment')
	treatment_service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_treatment_service')
	treatment_medicines = models.CharField(max_length=100,)
	treatment_status = models.CharField(max_length=10,)

	class Meta:
		abstract = True

class DentalTreatmentDetailsSubLive(DentalTreatmentDetailsSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsSublive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class DentalTreatmentDetailsSubTemp(DentalTreatmentDetailsSub):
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


class DentalTreatmentDetailsSubHistory(DentalTreatmentDetailsSub):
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



class DentalTreatmentDetailsSubAudit(DentalTreatmentDetailsSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DentalTreatmentDetailsSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class EmrInfoRecord(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True, related_name='%(class)s_visit_id')
    emrinfo = models.ForeignKey('clinical_management.EmrInfoLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_emrinfo')
    medical_record_type = models.CharField(max_length=100,blank=True, null=True ,choices=[('nurse_notes', 'Nurse_notes'), ('doctor_prescription', 'Doctor_prescription'), ('lab_report', 'Lab_report'), ('patient_history', 'Patient_history'), ('clinical_notes', 'Clinical_notes'), ('consultant_notes', 'Consultant_notes'), ('consultant_order', 'Consultant_order'), ('medical_details', 'Medical_details')],)
    medical_record_file = models.FileField(upload_to="medical_record/", validators=[FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx"])], blank=True, null=True,)
    emr_created_at = models.DateTimeField(auto_now_add=True,blank=True, null=True,)

    class Meta:
        abstract = True

class EmrInfoRecordLive(EmrInfoRecord):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='EmrInfoRecordlive_created_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='EmrInfoRecordlive_updated_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class EmrInfoRecordTemp(EmrInfoRecord):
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


class EmrInfoRecordHistory(EmrInfoRecord):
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



class EmrInfoRecordAudit(EmrInfoRecord):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='EmrInfoRecord_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='EmrInfoRecord_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class InvestigationProcedureSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	main_id = models.ForeignKey('clinical_management.InvestigationProcedureLive', on_delete=models.CASCADE, related_name='%(class)s_main_id')
	investigation_and_procedure = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_investigation_and_procedure')
	investigation_status = models.BooleanField(blank=True, null=True,default=False, )
	result_status = models.CharField(max_length=50,blank=True, null=True ,default="Pending", )
	ot_required = models.BooleanField(blank=True, null=True,default=False, )
	investigation_created = models.DateTimeField(auto_now_add=True,)

	class Meta:
		abstract = True

class InvestigationProcedureSubLive(InvestigationProcedureSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='InvestigationProcedureSublive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationProcedureSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class InvestigationProcedureSubTemp(InvestigationProcedureSub):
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


class InvestigationProcedureSubHistory(InvestigationProcedureSub):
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



class InvestigationProcedureSubAudit(InvestigationProcedureSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='InvestigationProcedureSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='InvestigationProcedureSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class VitalSign(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True, related_name='%(class)s_visit_id')
    bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
    sys_bp = models.CharField(max_length=100,)
    dia_bp = models.CharField(max_length=100,)
    temp = models.CharField(max_length=100,)
    weight = models.CharField(max_length=100,)
    height = models.CharField(max_length=100,)
    bmi = models.CharField(max_length=100,)
    resp_rate = models.CharField(max_length=100,blank=True, null=True ,)
    heart_rate = models.CharField(max_length=100,blank=True, null=True ,)
    urine_output = models.CharField(max_length=100,blank=True, null=True ,)
    blood_sugar_f = models.CharField(max_length=100,blank=True, null=True ,)
    blood_sugar_r = models.CharField(max_length=100,blank=True, null=True ,)
    spo2 = models.CharField(max_length=100,blank=True, null=True ,)
    avpu = models.CharField(max_length=100,blank=True, null=True ,choices=[('A', 'A'), ('P', 'P'), ('U', 'U')],)
    trauma = models.CharField(max_length=100,blank=True, null=True ,choices=[('TRAUMA1', 'Trauma1'), ('TRAUMA2', 'Trauma2'), ('TRAUMA3', 'Trauma3'), ('TRAUMA4', 'Trauma4')],)
    mobility = models.CharField(max_length=100,blank=True, null=True ,choices=[('MOBILITY1', 'Mobility1'), ('MOBILITY2', 'Mobility2'), ('MOBILITY3', 'Mobility3')],)
    oxygen_supplementation = models.CharField(max_length=100,blank=True, null=True ,choices=[('OXYZEN1', 'Oxyzen1'), ('OXYZEN2', 'Oxyzen2'), ('OXYZEN3', 'Oxyzen3'), ('MOBILITY4', 'Mobility4')],)
    comments = models.TextField(blank=True, null=True,)
    gcs = models.CharField(max_length=100,)

    class Meta:
        abstract = True
        
class VitalSignLive(VitalSign):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='VitalSignlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='VitalSignlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class VitalSignTemp(VitalSign):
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


class VitalSignHistory(VitalSign):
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



class VitalSignAudit(VitalSign):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='VitalSign_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='VitalSign_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PreMedicineSub(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True ,related_name='%(class)s_branch')
    main_id = models.ForeignKey('clinical_management.PreMedicineMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_main')
    medicine = models.ForeignKey('pharmacy.GenericMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_medicine_id')
    dosage = models.CharField(max_length=100,blank=True, null=True ,)
    frequency = models.CharField(max_length=50,blank=True, null=True ,)
    no_of_days = models.PositiveIntegerField(blank=True, null=True)
    food_relations = models.CharField(max_length=50,blank=True, null=True ,)
    route = models.CharField(max_length=50,blank=True, null=True ,)
    instruction = models.CharField(max_length=500,blank=True, null=True ,)
    prescribe_start_date = models.DateField(blank=True, null=True ,)
    prescribe_end_date = models.DateField(blank=True, null=True ,)
    prescribed_date = models.DateField(blank=True, null=True,)
    pre_medidcine_sub_status = models.CharField(max_length=100,blank=True, null=True ,default="pending", )
    medichine_status = models.CharField(max_length=100,default="Pending",blank=True, null=True , )

    class Meta:
        abstract = True
        
class PreMedicineSubLive(PreMedicineSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PreMedicineSublive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PreMedicineSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PreMedicineSubTemp(PreMedicineSub):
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


class PreMedicineSubHistory(PreMedicineSub):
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



class PreMedicineSubAudit(PreMedicineSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PreMedicineSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PreMedicineSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
