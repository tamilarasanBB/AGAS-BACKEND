from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import (
    AbstractBaseUser,
    PermissionsMixin,
    BaseUserManager,
)

class Company(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    contact_number = models.BigIntegerField()
    email = models.EmailField(unique=True)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)    
    city = models.CharField(max_length=100)
    company_logo = models.FileField(upload_to='user profile/', null=True, blank=True)
    local_currency = models.CharField(max_length=100)
    website = models.URLField(blank=True, null=True)
    incorporation_number = models.CharField(max_length=100)
    number_of_branches = models.IntegerField()
    number_of_staffs = models.IntegerField()
    end_of_financial_year = models.DateField(blank=True,null=True)
    end_of_month_date = models.DateField(blank=True,null=True)
    amount_rounded_to = models.IntegerField(blank=True,null=True)
    company_api_id = models.CharField(max_length=100,blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey("User", on_delete=models.CASCADE, related_name="company_created_by",
                                   blank=True, null=True)
    update_by = models.ForeignKey("User", on_delete=models.CASCADE, related_name="company_update_by",
                                  blank=True, null=True)
    def __str__(self):
        return self.name


class Branch(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='branches')
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    phone_number = models.BigIntegerField()
    manager_name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    state = models.CharField(max_length=100)    
    city = models.CharField(max_length=100)
    local_currency = models.CharField(max_length=100,blank=True, null=True)
    description = models.TextField()
    qr_token = models.CharField(max_length=100, unique=True, blank=True, null=True)
    qr_image = models.ImageField(upload_to='branch_qr/', blank=True, null=True)
    multiple_visit = models.BooleanField(blank=True,null=True,default=False)
    email_otp_verification = models.BooleanField(blank=True,null=True,default=False)
    lab_report_send_email = models.BooleanField(blank=True,null=True,default=False)
    branch_api_id = models.CharField(max_length=100,blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey("User", on_delete=models.CASCADE, related_name="branch_created_by",
                                   blank=True, null=True)
    update_by = models.ForeignKey("User", on_delete=models.CASCADE, related_name="branch_update_by",
                                blank=True, null=True)
    def __str__(self):
        return f"{self.name} - {self.company.name}"

class Function(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    function_name=models.CharField(max_length=100)
    function_id=models.CharField(max_length=100, unique=True,blank=True,null=True)
    description = models.TextField(max_length=800,blank=True, null=True)
    created_by = models.ForeignKey('User', on_delete=models.CASCADE,related_name="Function_created_by",blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    update_by = models.ForeignKey('User', on_delete=models.CASCADE, blank=True, null=True,related_name="Function_update_by")
    update_at = models.DateTimeField(auto_now=True)
        
    def __str__(self):
        return self.function_name 

class Role(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200)
    description = models.TextField(max_length=800,blank=True, null=True)
    permissions = models.ManyToManyField(Function,blank=True)
    created_by = models.ForeignKey('User', on_delete=models.CASCADE,related_name="Role_created_by_d")
    update_by = models.ForeignKey('User', on_delete=models.CASCADE, blank=True, null=True,related_name="Role_update_by_d")
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)       
    def __str__(self):
        return self.name
    
class CustomUserManager(BaseUserManager):
    def create_superuser(self, email, password, **other_fields):
        other_fields.setdefault("is_staff", True)
        other_fields.setdefault("is_superuser", True)
        other_fields.setdefault("is_active", True)
        other_fields.setdefault("checker", True)
        return self.create_user(email, password, **other_fields)
    
    
    def create_user(self, email, password, **other_fields):
        if not email:
            raise ValueError(_("You must provide a valid email address"))

        email = self.normalize_email(email)
        user = self.model(email=email, **other_fields)
        user.set_password(password)
        user.save()
        return user
    
class User(AbstractBaseUser, PermissionsMixin):
    #company = models.ForeignKey(Company, on_delete=models.CASCADE,blank=True, null=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
    store = models.ForeignKey('Procurement.StoreRegistration', on_delete=models.CASCADE, blank=True, null=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    address = models.CharField(max_length=100, blank=True, null=True)
    dob=models.DateField(null=True,blank=True)
    user_id = models.CharField(max_length=100, unique=True, blank=True, null=True)
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'))
    gender = models.CharField(max_length=30, choices=GENDER_CHOICES, null=True, blank=True)
    profile_image = models.ImageField(upload_to='user profile/', null=True, blank=True)
    email = models.EmailField(_("email address"), unique=True)
    phone_number = models.BigIntegerField(null=True, blank=True)
    password=models.CharField(max_length=100, blank=False, null=False)
    roles = models.ForeignKey(Role, on_delete=models.CASCADE, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_staff = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    maker = models.BooleanField(default=False)
    checker = models.BooleanField(default=False)
    objects = CustomUserManager()
    REQUIRED_FIELDS = ["first_name"]
    USERNAME_FIELD = "email"
    def __str__(self) -> str:
        return self.email



class EmailSetting(models.Model):
    gmail = models.CharField(max_length=200,)
    password = models.CharField(max_length=200,)
    default_from_email = models.CharField(max_length=200,)
    email_port = models.CharField(max_length=200,)
    email_host = models.CharField(max_length=200,)
    MODELS_CHOICES = (
        ('PatientsRegistrationsAllInOne', 'PatientsRegistrationsAllInOne'),
        ('OpdBillingMain', 'OpdBillingMain'),
        ('LabResultEntry', 'LabResultEntry')
    )
    model_name = models.CharField(max_length=100, choices=MODELS_CHOICES, null=True, blank=True)
    email_subject = models.CharField(max_length=255,null=True, blank=True)
    email_message = models.TextField(null=True, blank=True)
    updated_at_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    created_by = models.ForeignKey("User", on_delete=models.CASCADE, related_name="email_setting_created_by",
                                   blank=True, null=True)
    update_by = models.ForeignKey("User", on_delete=models.CASCADE, related_name="email_setting_update_by",
                                blank=True, null=True)
    
class LabTypeCreate (models.Model):
    # code = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=100,null=True,blank=True)
    description = models.CharField(max_length=100,null=True,blank=True)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='LabTypeCreatecreated_by',null=True,blank=True)
    updated_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='LabTypeCreateupdated_by',null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at=models.DateTimeField(auto_now=True,null=True,blank=True)
    def __str__(self):
        return self.name

class TestCreate(models.Model):
    # code = models.CharField(max_length=50, primary_key=True)
    name=models.CharField(max_length=100,null=True,blank=True)
    reference_range = models.CharField(max_length=50,null=True,blank=True)
    description = models.CharField(max_length=100,null=True,blank=True)
    price=models.IntegerField(null=True,blank=True)
    lab_type=models.ForeignKey("LabTypeCreate", on_delete=models.CASCADE, related_name="lab_type",blank=True, null=True)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='TestCreatecreated_by',null=True,blank=True)
    updated_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='TestCreateupdated_by',null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True,null=True,blank=True)
    updated_at=models.DateTimeField(auto_now=True,null=True,blank=True)