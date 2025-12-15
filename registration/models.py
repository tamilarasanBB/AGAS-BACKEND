from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class PatientsRegistrationsAllInOne(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    uhid = models.CharField(max_length=50,primary_key=False,unique=True)
    title = models.ForeignKey('master.TitleMasterLive', on_delete=models.CASCADE, related_name='%(class)s_title',null=True,blank=True)
    first_name = models.CharField(max_length=100,)
    middle_name = models.CharField(max_length=100,blank=True, null=True ,)
    last_name = models.CharField(max_length=100,)
    age = models.IntegerField(null=True,blank=True)
    dob = models.DateField(null=True,blank=True)
    gender = models.ForeignKey('master.GenderMasterLive', on_delete=models.CASCADE, related_name='%(class)s_gender',null=True,blank=True)
    patient_profile = models.ImageField(upload_to="images/", blank=True, null=True,)
    registration_date_and_time = models.DateTimeField(auto_now_add=True,)
    blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE, related_name='%(class)s_blood_group',null=True,blank=True)
    marital_status = models.ForeignKey('master.MaritalStatusMasterLive', on_delete=models.CASCADE, related_name='%(class)s_marital_status',null=True,blank=True)
    father_or_husband_name = models.CharField(max_length=100,blank=True, null=True )
    mother_name = models.CharField(max_length=100,blank=True, null=True ,)
    address = models.TextField(null=True,blank=True)
    referred_by = models.ForeignKey('master.ReferredByMasterLive', on_delete=models.CASCADE, related_name='%(class)s_referred_by',blank=True, null=True )
    city = models.ForeignKey('master.CityMasterLive', on_delete=models.CASCADE, related_name='%(class)s_city',null=True,blank=True)
    district = models.ForeignKey('master.DistrictMasterLive', on_delete=models.CASCADE, related_name='%(class)s_district',null=True,blank=True)
    state = models.ForeignKey('master.StateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_state',null=True,blank=True)
    country = models.ForeignKey('master.CountryMasterLive', on_delete=models.CASCADE, related_name='%(class)s_country',null=True,blank=True)
    pin_code = models.CharField(max_length=8,blank=True, null=True )
    aadhar_card = models.CharField(max_length=100,blank=True, null=True ,)
    pan_card = models.CharField(max_length=100,blank=True, null=True ,)
    next_of_kin = models.CharField(max_length=100,blank=True, null=True ,)
    nationality = models.CharField(max_length=100,blank=True, null=True )
    email = models.EmailField(blank=True, null=True)
    staff_member = models.CharField(max_length=100,blank=True, null=True ,choices=[('No', 'No'),('Yes', 'Yes')])
    relationship = models.ForeignKey('master.RelationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_relationship',null=True,blank=True)
    allow_photo_at_nursing_station = models.BooleanField(blank=True, null=True ,default=False)
    in_cash = models.BooleanField(blank=True, null=True ,default=False)
    is_ipd = models.BooleanField(blank=True, null=True ,default=False)
    is_senior_citizen = models.BooleanField(blank=True, null=True ,default=False)
    billing_group = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_billing_group',blank=True, null=True )
    nhif_ins_cor_name = models.ForeignKey('master.CorporateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_nhif_ins_cor_name',null=True, blank=True)
    nhif_ins_cor_id = models.CharField(max_length=100,blank=True, null=True ,)
    card_number = models.CharField(max_length=100,blank=True, null=True ,)
    relation = models.ForeignKey('master.RelationMasterLive',blank=True, null=True, on_delete=models.CASCADE, related_name='%(class)s_relation')
    valid_upto = models.DateField(blank=True, null=True,)
    sum_insured_amount = models.FloatField(blank=True, null=True,default="0", )
    ins_doc_upload = models.ImageField(upload_to="ins_document/",blank=True, null=True )
    ins_id_upload = models.ImageField(upload_to="ins_id_document/",blank=True, null=True )
    is_inactive = models.BooleanField(blank=True, null=True,default=True, )
    appointment_id = models.CharField(max_length=100,blank=True, null=True ,)
    patient_id = models.ForeignKey("user_management.User", related_name='%(class)s_patient_id', on_delete=models.SET_NULL,blank=True,null=True)
    update_status = models.DateTimeField(blank=True, null=True,)
    patient_phone = models.BigIntegerField(blank=True, null=True)
    next_of_kin_phone = models.BigIntegerField(blank=True, null=True)  
    email_otp_verification_status  = models.BooleanField(blank=True, null=True,default=False)  
    otp_created_at = models.DateTimeField(blank=True, null=True)
    email_otp  = models.CharField(max_length=100,blank=True, null=True) 
    occupation = models.CharField(max_length=100,null=True, blank=True)
    qr_image = models.ImageField(upload_to='patient_qr/', blank=True, null=True)

    class Meta:
        abstract = True

class PatientsRegistrationsAllInOneLive(PatientsRegistrationsAllInOne):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PatientsRegistrationsAllInOnelive_created_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientsRegistrationsAllInOnelive_updated_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def save(self, *args, **kwargs):
        # Auto assign relation = relationship if it's not manually set
        if self.relationship and not self.relation:
            self.relation = self.relationship
        super().save(*args, **kwargs)

    def __str__(self):
        return self.uhid


class PatientsRegistrationsAllInOneTemp(PatientsRegistrationsAllInOne):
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


class PatientsRegistrationsAllInOneHistory(PatientsRegistrationsAllInOne):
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



class PatientsRegistrationsAllInOneAudit(PatientsRegistrationsAllInOne):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PatientsRegistrationsAllInOne_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PatientsRegistrationsAllInOne_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class EstimateBillMains(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	services = models.CharField(max_length=300,)
	services_rate = models.FloatField()

	class Meta:
		abstract = True
  

class EstimateBillMainsLive(EstimateBillMains):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='EstimateBillMainslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='EstimateBillMainslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class EstimateBillMainsTemp(EstimateBillMains):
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


class EstimateBillMainsHistory(EstimateBillMains):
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



class EstimateBillMainsAudit(EstimateBillMains):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='EstimateBillMains_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='EstimateBillMains_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class EstimateBillSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	billing_group = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_billing_group')
	services = models.CharField(max_length=300,blank=True, null=True ,)
	services_rate = models.FloatField(blank=True, null=True,)

	class Meta:
		abstract = True

class EstimateBillSubLive(EstimateBillSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='EstimateBillSublive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='EstimateBillSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class EstimateBillSubTemp(EstimateBillSub):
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


class EstimateBillSubHistory(EstimateBillSub):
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



class EstimateBillSubAudit(EstimateBillSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='EstimateBillSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='EstimateBillSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class EstimateBillTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	services = models.CharField(max_length=300,)
	services_rate = models.FloatField()

	class Meta:
		abstract = True

class EstimateBillTempLive(EstimateBillTemp):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='EstimateBillTemplive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='EstimateBillTemplive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class EstimateBillTempTemp(EstimateBillTemp):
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


class EstimateBillTempHistory(EstimateBillTemp):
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



class EstimateBillTempAudit(EstimateBillTemp):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='EstimateBillTemp_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='EstimateBillTemp_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PatientBarCode(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.OneToOneField('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	barcode = models.ImageField(upload_to="barcodes/", blank=True, null=True,)

	class Meta:
		abstract = True

class PatientBarCodeLive(PatientBarCode):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PatientBarCodelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientBarCodelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PatientBarCodeTemp(PatientBarCode):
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


class PatientBarCodeHistory(PatientBarCode):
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

class PatientBarCodeAudit(PatientBarCode):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PatientBarCode_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PatientBarCode_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PatientVisitMains(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True,)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True,)
    visit_date_time = models.DateTimeField(auto_now_add=True,)
    visit_id = models.CharField(max_length=50,unique=False ,)
    visit_type = models.ForeignKey('master.VisitTypeMasterLive', on_delete=models.CASCADE, related_name='%(class)s_visit_type',blank=True, null=True,)
    description = models.CharField(max_length=500,blank=True, null=True ,)
    billing_group = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_billing_group')
    insurance_name = models.ForeignKey('master.CorporateMasterLive', on_delete=models.CASCADE,blank=True, null=True, related_name='%(class)s_insurance_name')
    doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor_uhid')
    clinical_department = models.ForeignKey('master.ClinicalDepartmentLive', on_delete=models.SET_NULL,null=True,blank=True, related_name='%(class)s_clinical_department')
    visit_status = models.CharField(max_length=500,choices=[('open', 'open'),('proccessing', 'proccessing'),('assigned','assigned'),('closed', 'closed')] ,blank=True, null=True ,default="open", )
    dialysis_status=models.CharField(max_length=500,choices=[('Not Initiated', 'Not Initiated'),('Prepared', 'Prepared'),('In Progress', 'In Progress'),('Discharged', 'Discharged'),('Completed', 'Completed'),('Closed', 'Closed')] ,blank=True, null=True ,default="Not Initiated", )
    payment_status = models.CharField(max_length=500,choices=[('pending', 'pending'),('paid', 'paid')] ,blank=True, null=True ,default="pending", )
    batch_no = models.CharField(max_length=500, null=True, blank=True)
    uv_id=models.CharField(max_length=100,null=True,blank=True)
    class Meta:
        abstract = True

class PatientVisitMainsLive(PatientVisitMains): 
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    visit_id = models.CharField(max_length=50,unique=True ,)
    created_by = models.ForeignKey(User, related_name='PatientVisitMainslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientVisitMainslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.visit_id


class PatientVisitMainsTemp(PatientVisitMains):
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


class PatientVisitMainsHistory(PatientVisitMains):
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



class PatientVisitMainsAudit(PatientVisitMains):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PatientVisitMains_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='PatientVisitMains_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdBillingMain(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    uhid = models.ForeignKey(
        'registration.PatientsRegistrationsAllInOneLive',
        on_delete=models.CASCADE,
        related_name="%(class)s_uhid",
        blank=True, null=True
    )
    visit_no = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_num',blank=True, null=True)
    bill_no = models.CharField(max_length=50,unique=False ,blank=True, null=True )
    bill_date_time = models.DateTimeField(auto_now_add=True,)
    temp_bill_no = models.CharField(max_length=50,blank=True, null=True ,)
    service_charge = models.FloatField(default="0", )
    quantity = models.IntegerField(default="0", )
    discount = models.FloatField(default="0", )
    payable_amount = models.FloatField(default="0", )
    net_amount = models.FloatField(default="0", )
    paid_amount = models.FloatField(default="0", )
    outstanding_amount = models.FloatField(default="0", )
    payment_mode = models.CharField(max_length=50,blank=True, null=True ,)
    bill_status = models.CharField(max_length=50,default="active", )
    payment_status = models.CharField(max_length=50,blank=True, null=True ,)
    checklist_status = models.CharField(max_length=50,blank=True, null=True ,default="pending", )
    claim_status = models.CharField(max_length=50,blank=True, null=True ,default="pending", )
    claim_amt = models.CharField(max_length=50,blank=True, null=True ,default="pending", )
    lou_no = models.CharField(max_length=50,blank=True, null=True ,)
    claim_no = models.CharField(max_length=50,blank=True, null=True ,)
    batch_no = models.CharField(max_length=50,blank=True, null=True ,)
    paid_claim_amt = models.FloatField(blank=True, null=True,default="0", )
    insurance_amt = models.FloatField(blank=True, null=True,)

    class Meta:
        abstract = True

class OpdBillingMainLive(OpdBillingMain):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    bill_no = models.CharField(max_length=50,unique=True ,)
    created_by = models.ForeignKey(User, related_name='OpdBillingMainlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OpdBillingMainlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code




class OpdBillingMainTemp(OpdBillingMain):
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


class OpdBillingMainHistory(OpdBillingMain):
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



class OpdBillingMainAudit(OpdBillingMain):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdBillingMain_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdBillingMain_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdBillingTemper(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_no = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_no')
	temp_bill_no = models.CharField(max_length=15,null=True,blank=True)
	service_name = models.ForeignKey('master.ServiceChargeMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	service_charge = models.FloatField()
	quantity = models.IntegerField()
	discount = models.FloatField()
	net_ammount = models.FloatField()
	total_amount = models.FloatField()
	receive_amount = models.FloatField()
	bill_status = models.CharField(max_length=500,blank=True, null=True ,default="Open", )
	order_id = models.CharField(max_length=500,blank=True, null=True ,)
	requisition_id = models.CharField(max_length=500,blank=True, null=True ,)

	class Meta:
		abstract = True

class OpdBillingTemperLive(OpdBillingTemper):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OpdBillingTemperlive_created_by', on_delete=models.SET_NULL,
                               null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OpdBillingTemperlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OpdBillingTemperTemp(OpdBillingTemper):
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


class OpdBillingTemperHistory(OpdBillingTemper):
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



class OpdBillingTemperAudit(OpdBillingTemper):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdBillingTemper_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdBillingTemper_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class PatientFeedback(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    feedback_id = models.CharField(max_length=50,)
    datetime = models.DateTimeField(auto_now_add=True,blank=True,null=True)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
    facility = models.CharField(max_length=50,)
    state_on_condition = models.CharField(max_length=50,)
    doctor_knowledge = models.CharField(max_length=50,)
    doctor_kindness = models.CharField(max_length=50,)
    nurse_patience = models.CharField(max_length=50,)
    nurse_knowledge = models.CharField(max_length=50,)
    waiting_time = models.CharField(max_length=50,)
    hygiene = models.CharField(max_length=50,)
    improve_service = models.TextField()
    doctor = models.ForeignKey('master.DoctorTableLive',on_delete=models.CASCADE,blank=True,null=True,related_name='%(class)s_doctor')
    comments = models.TextField(blank=True, null=True)
    ratings = models.FloatField(blank=True, null=True)

    class Meta:
        abstract = True
        
class PatientFeedbackLive(PatientFeedback):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PatientFeedbacklive_created_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientFeedbacklive_updated_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class PatientFeedbackTemp(PatientFeedback):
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


class PatientFeedbackHistory(PatientFeedback):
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



class PatientFeedbackAudit(PatientFeedback):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='PatientFeedback_created_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientFeedback_updated_by', on_delete=models.SET_NULL,
                                   null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.audit_status

class CancelBillRemark(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, related_name='%(class)s_bill_no')
	reason = models.TextField()
	comment = models.TextField(blank=True, null=True,)
	status = models.CharField(max_length=100,default="active", )

	class Meta:
		abstract = True

class CancelBillRemarkLive(CancelBillRemark):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='CancelBillRemarklive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='CancelBillRemarklive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class CancelBillRemarkTemp(CancelBillRemark):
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


class CancelBillRemarkHistory(CancelBillRemark):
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



class CancelBillRemarkAudit(CancelBillRemark):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='CancelBillRemark_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='CancelBillRemark_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OPDBillDiscountRemark(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	reason = models.TextField()
	comment = models.TextField(blank=True, null=True,)
	status = models.CharField(max_length=100,default="active", )

	class Meta:
		abstract = True

class OPDBillDiscountRemarkLive(OPDBillDiscountRemark):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OPDBillDiscountRemarklive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OPDBillDiscountRemarklive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OPDBillDiscountRemarkTemp(OPDBillDiscountRemark):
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


class OPDBillDiscountRemarkHistory(OPDBillDiscountRemark):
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



class OPDBillDiscountRemarkAudit(OPDBillDiscountRemark):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OPDBillDiscountRemark_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OPDBillDiscountRemark_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdBillingSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bill_no')
	bill_date_time = models.DateTimeField(auto_now_add=True,blank=True, null=True,)
	service_name = models.ForeignKey('master.ServiceChargeMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name',blank=True, null=True)
	service_charge = models.FloatField()
	quantity = models.IntegerField()
	discount = models.FloatField()
	payable_amount = models.FloatField(blank=True, null=True,)
	net_amount = models.FloatField(default="0.0", )
	paid_amount = models.FloatField(blank=True, null=True,)
	outstanding_amount = models.FloatField(blank=True, null=True,)
	order_id = models.CharField(max_length=500,blank=True, null=True ,)
	requisition_id = models.CharField(max_length=500,blank=True, null=True ,)

	class Meta:
		abstract = True

class OpdBillingSubLive(OpdBillingSub):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='OpdBillingSublive_created_by', on_delete=models.SET_NULL,
                               null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OpdBillingSublive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OpdBillingSubTemp(OpdBillingSub):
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


class OpdBillingSubHistory(OpdBillingSub):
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



class OpdBillingSubAudit(OpdBillingSub):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdBillingSub_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdBillingSub_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class OpdPayment(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_no = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_no')
	bill_no = models.ForeignKey('registration.OpdBillingMainLive', on_delete=models.CASCADE, related_name='%(class)s_bill_no')
	date_time = models.DateTimeField(auto_now_add=True,)
	mode_type = models.ForeignKey('master.PaymentModeLive', on_delete=models.CASCADE, related_name='%(class)s_mode_type')
	net_amount = models.FloatField(default="0.0", )
	paid_amount = models.FloatField(default="0.0", )
	outstanding_amount = models.FloatField(default="0.0", )
	bank_no = models.CharField(max_length=100,blank=True, null=True ,)
	card_no = models.CharField(max_length=100,blank=True, null=True ,)
	paid_by = models.CharField(max_length=100,blank=True, null=True ,)
	ref_number = models.CharField(max_length=100,blank=True, null=True ,)
	card_holder_name = models.CharField(max_length=100,blank=True, null=True ,)
	receipt_no = models.CharField(max_length=100,blank=True, null=True ,unique=False ,)
	payment_type = models.CharField(max_length=100,blank=True, null=True ,)
	receiving_bank_name = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class OpdPaymentLive(OpdPayment):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    receipt_no = models.CharField(max_length=100,blank=True, null=True ,unique=True ,)
    created_by = models.ForeignKey(User, related_name='OpdPaymentlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='OpdPaymentlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

    def __str__(self):
        return self.code


class OpdPaymentTemp(OpdPayment):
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


class OpdPaymentHistory(OpdPayment):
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



class OpdPaymentAudit(OpdPayment):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='OpdPayment_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='OpdPayment_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
    


from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class PasswordResetOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.otp}"





class PatientProfile(models.Model):
    code = models.CharField(max_length=50)
    title = models.ForeignKey('master.TitleMasterLive', on_delete=models.CASCADE, related_name='patient_profile_title')
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True, related_name='%(class)s_uhid')
    user = models.ForeignKey("user_management.User", related_name='patient_profiles',on_delete=models.SET_NULL, blank=True, null=True)
    first_name = models.CharField(max_length=100)
    patient_phone = models.BigIntegerField()
    last_name = models.CharField(max_length=100, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    age = models.IntegerField(blank=True, null=True)
    gender = models.ForeignKey('master.GenderMasterLive', on_delete=models.CASCADE,related_name='patient_profile_gender', blank=True, null=True)
    blood_group = models.ForeignKey('master.BloodMasterLive', on_delete=models.CASCADE,related_name='patient_profile_blood_group', blank=True, null=True)
    marital_status = models.ForeignKey('master.MaritalStatusMasterLive', on_delete=models.CASCADE,related_name='patient_profile_marital_status', blank=True, null=True)
    father_or_husband_name = models.CharField(max_length=100, blank=True, null=True)
    is_senior_citizen = models.BooleanField(default=False)
    patient_profile = models.ImageField(upload_to="patient_profiles/", blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.ForeignKey('master.CityMasterLive', on_delete=models.CASCADE,related_name='patient_profile_city', blank=True, null=True)
    state = models.ForeignKey('master.StateMasterLive', on_delete=models.CASCADE, related_name='patient_profile_state', blank=True, null=True)
    country = models.ForeignKey('master.CountryMasterLive', on_delete=models.CASCADE,related_name='patient_profile_country', blank=True, null=True)
    next_of_kin = models.CharField(max_length=100, blank=True, null=True)
    relationship = models.ForeignKey('master.RelationMasterLive', on_delete=models.CASCADE,related_name='patient_profile_relationship', blank=True, null=True)
    next_of_kin_phone = models.BigIntegerField(blank=True, null=True)
    
    # Additional common fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        abstract = True
        
class PatientProfileLive(PatientProfile):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='PatientProfilelive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='PatientProfilelive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    

    def __str__(self):
        return self.uhid
    
from django.utils import timezone
class Triage(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    is_deactivate = models.BooleanField(default=False)
    uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid',blank=True, null=True)
    triage_id = models.CharField(max_length=100,blank=True, null=True ,)
    triage_date = models.DateField(blank=True, null=True)
    token_no = models.PositiveIntegerField(blank=True, null=True)
    visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, related_name='%(class)s_visit_id',blank=True, null=True)
    bill_id = models.CharField(max_length=50,blank=True, null=True ,unique=False ,)
    screening_time=models.TimeField(auto_now_add=True,blank=True,null=True)
    systolic_bp=models.PositiveBigIntegerField(blank=True,null=True)
    diastolic_bp=models.PositiveBigIntegerField(blank=True,null=True)
    heart_rate=models.PositiveBigIntegerField(blank=True,null=True)
    respiratory_rate=models.PositiveBigIntegerField(blank=True,null=True)
    temperature=models.FloatField(blank=True,null=True)
    spo2=models.FloatField(blank=True,null=True)
    weight=models.FloatField(blank=True,null=True)
    height=models.FloatField(blank=True,null=True)
    bmi=models.FloatField(blank=True,null=True)
    blood_sugar = models.PositiveBigIntegerField(null=True,blank=True)
    urine_output = models.PositiveBigIntegerField(null=True,blank=True)
    gcs_score = models.PositiveBigIntegerField(null=True,blank=True)
    avpu_scale = models.CharField(max_length=500,choices=[('alert', 'alert'),('pain', 'pain'),('voice', 'voice'),('unresponsive', 'unresponsive')] ,blank=True, null=True)
    payment_status = models.CharField(max_length=500,choices=[('pending', 'pending'),('paid', 'paid'),('assigned','assigned'),('Data Filled','Data Filled')] ,blank=True, null=True ,default="pending", )
    comments = models.CharField(max_length=100,blank=True, null=True ,)
    symptoms = models.CharField(max_length=100,blank=True, null=True ,)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="triages_created")
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="triages_approved")
    approval_status = models.CharField(max_length=20, choices=[('pending','Pending'),('approved','Approved'),('rejected','Rejected')], default='pending')
    # g_meet = models.CharField(max_length=100,blank=True, null=True ,)
    meet_link = models.URLField(blank=True, null=True)
    is_fee_applicable = models.BooleanField(default=False,blank=True, null=True)
    triage_type = models.CharField(max_length=20,choices=[('op', 'OP Visit'), ('ip', 'IP Admission'), ('er', 'Emergency')],blank=True, null=True)
    triage_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0,blank=True, null=True)


    def __str__(self):
        return self.triage_id


#MANII



class MedicalInformation(models.Model):
    patient_id = models.ForeignKey("PatientsRegistrationsAllInOneLive",on_delete=models.CASCADE,related_name="medical_info11",null=True,blank=True)
    # Allergies
    has_allergies = models.BooleanField(default=False)
    allergies_list = models.TextField(
        blank=True,
        null=True,
        help_text="List of allergies if any"
    )

    # Medical Conditions
    has_medical_conditions = models.BooleanField(default=False)
    medical_conditions_description = models.TextField(
        blank=True,
        null=True,
        help_text="Description of existing medical conditions"
    )

    # Medications
    takes_medications = models.BooleanField(default=False)
    medications_list = models.TextField(
        blank=True,
        null=True,
        help_text="List of medications being taken"
    )

    # Additional Info
    additional_info = models.TextField(
        blank=True,
        null=True,
        help_text="Any other relevant medical information"
    )

    # Audit Fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(
        User,
        related_name='medical_info_created_by',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    updated_by = models.ForeignKey(
        User,
        related_name='medical_info_updated_by',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Medical Info for {self.patient_id}"





class ICD10Master(models.Model):
    code = models.CharField(max_length=100, unique=True)  # e.g. A01.0
    title = models.CharField(max_length=255,null = True, blank=True)  # e.g. Typhoid fever
    description = models.TextField(blank=True, null=True)
    chapter = models.CharField(max_length=100, blank=True, null=True)  # e.g. Chapter I: Certain infectious diseases
    category = models.CharField(max_length=100, blank=True, null=True)  # e.g. Infectious Disease
    is_active = models.BooleanField(default=True)
    branch=models.ForeignKey(Branch,on_delete=models.CASCADE, null = True, blank=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='ICD10Master_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='ICD10Master_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)
    

    def __str__(self):
        return f"{self.code} - {self.title}"



class VisitDiagnosis(models.Model):
    visit = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE,blank=True,null=True)
    icd_code = models.ForeignKey('ICD11.ICD11', on_delete=models.SET_NULL, null=True, blank=True)
    diagnosis_name = models.CharField(max_length=255,blank=True, null=True)  # fallback if ICD not selected

    # Existing fields
    diagnosis_type = models.CharField(
        max_length=20,
        choices=[('PROVISIONAL', 'Provisional'), ('FINAL', 'Final')],
        default='PROVISIONAL'
    )
    notes = models.TextField(blank=True, null=True)
    diagnosed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    diagnosed_on = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    priority = models.CharField(max_length=20, choices=[('PRIMARY', 'Primary'), ('SECONDARY', 'Secondary'), ('TERTIARY', 'Tertiary')], default='PRIMARY')
    confirmed_on = models.DateTimeField(null=True, blank=True)  # timestamp when FINAL diagnosis confirmed
    lab_based = models.BooleanField(default=False)  # True if based on lab results
    insurance_flag = models.BooleanField(default=True)  # True if relevant for insurance claim
    sequence_no = models.PositiveIntegerField(default=1)  # order for multiple diagnoses
    provisional_notes = models.TextField(blank=True, null=True)  # separate notes for provisional diagnosis
    branch=models.ForeignKey(Branch,on_delete=models.CASCADE, null = True, blank=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='visitdiagnosis_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='visitdiagnosis_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    def __str__(self):
        return f"{self.visit.visit_id} - {self.icd_code} ({self.diagnosis_type})"


#manii

