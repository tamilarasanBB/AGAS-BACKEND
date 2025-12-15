from django.db import models
# from bb_id_gen_app.models import ModelRegistration
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class DietFoods(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	diettype = models.ForeignKey('master.DietTypeMasterLive', on_delete=models.CASCADE, related_name='%(class)s_diettype')
	food_time = models.CharField(max_length=600,blank=True, null=True ,choices=[('All', 'All'), ('Breakfast', 'Breakfast'), ('Lunch', 'Lunch'), ('Dinner', 'Dinner'), ('Snacks', 'Snacks')],)
	dietfood = models.CharField(max_length=600,)
	food_type = models.CharField(max_length=600,blank=True, null=True ,choices=[('Vegetarian', 'Vegetarian'), ('Non-Vegetarian', 'Non-vegetarian'), ('Eggetarian', 'Eggetarian')],)
	protein = models.CharField(max_length=600,)
	fats = models.CharField(max_length=600,)
	carbohydrate = models.CharField(max_length=600,)
	calories = models.CharField(max_length=600,)
	measure = models.CharField(max_length=600,)
	status = models.CharField(max_length=100,blank=True, null=True ,)
	description = models.CharField(max_length=600,blank=True, null=True ,)

	class Meta:
		abstract = True

class DietFoodsLive(DietFoods):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DietFoodslive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DietFoodslive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class DietFoodsTemp(DietFoods):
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


class DietFoodsHistory(DietFoods):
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



class DietFoodsAudit(DietFoods):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DietFoods_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DietFoods_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class DoctorPrescription(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	consultant = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_consultant')
	patient_weight = models.CharField(max_length=100,)
	patient_height = models.CharField(max_length=100,)
	bmi = models.CharField(max_length=100,)
	food_prefer_type = models.CharField(max_length=100,)
	allergy_there = models.CharField(max_length=100,)
	allergy_foods = models.CharField(max_length=600,)
	from_date = models.DateField()
	to_date = models.DateField()
	patient_type = models.CharField(max_length=600,blank=True, null=True ,)
	diet_type = models.ForeignKey('master.DietTypeMasterLive', on_delete=models.CASCADE, related_name='%(class)s_diet_type')
	lifestyle = models.CharField(max_length=100,blank=True, null=True ,)
	adjust_weight = models.CharField(max_length=100,blank=True, null=True ,)
	protein_requirement = models.CharField(max_length=100,blank=True, null=True ,)
	body_type = models.CharField(max_length=1000,blank=True, null=True ,)
	health = models.CharField(max_length=100,blank=True, null=True ,)
	goals = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class DoctorPrescriptionLive(DoctorPrescription):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='DoctorPrescriptionlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='DoctorPrescriptionlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class DoctorPrescriptionTemp(DoctorPrescription):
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


class DoctorPrescriptionHistory(DoctorPrescription):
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



class DoctorPrescriptionAudit(DoctorPrescription):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='DoctorPrescription_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='DoctorPrescription_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status

class FoodChart(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	admission_id = models.ForeignKey('in_patient.AdmissionInfosLive', on_delete=models.CASCADE, related_name='%(class)s_admission_id')
	date = models.DateField(blank=True, null=True,)
	dietician_name = models.CharField(max_length=1000,blank=True, null=True ,)
	timing = models.CharField(max_length=1000,blank=True, null=True ,)
	food = models.ForeignKey('diet.DietFoodsLive', on_delete=models.CASCADE, related_name='%(class)s_food')
	measure = models.CharField(max_length=1000,blank=True, null=True ,)
	protein = models.CharField(max_length=1000,blank=True, null=True ,)
	fats = models.CharField(max_length=1000,blank=True, null=True ,)
	carbohydrate = models.CharField(max_length=1000,blank=True, null=True ,)
	calories = models.CharField(max_length=1000,blank=True, null=True ,)
	total = models.CharField(max_length=1000,blank=True, null=True ,)
	description = models.CharField(max_length=1000,blank=True, null=True ,)
	status = models.CharField(max_length=100,blank=True, null=True ,)

	class Meta:
		abstract = True

class FoodChartLive(FoodChart):
    code = models.CharField(max_length=50, primary_key=True)
    is_deactivate = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, related_name='FoodChartlive_created_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    updated_by = models.ForeignKey(User, related_name='FoodChartlive_updated_by', on_delete=models.SET_NULL,
                                null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)


    def __str__(self):
        return self.code


class FoodChartTemp(FoodChart):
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


class FoodChartHistory(FoodChart):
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



class FoodChartAudit(FoodChart):
    # add if any extra fields needed
    audit_custom_record_id = models.CharField(max_length=50, primary_key=True, editable=False)
    STATUS = (
        ('created', 'Created'),
        ('updated', 'Updated'),
        ('deleted', 'Deleted'),
        ('in_temp', 'In Temp')
    )
    audit_status = models.CharField(max_length=7, choices=STATUS, default='in_temp')
    created_by = models.ForeignKey(User, related_name='FoodChart_created_by', on_delete=models.SET_NULL,
                                   null=True)
    updated_by = models.ForeignKey(User, related_name='FoodChart_updated_by', on_delete=models.SET_NULL,
                                   null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.audit_status
