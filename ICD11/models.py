from django.db import models
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator
from Procurement.models import *
from master.models import *



# Create your models here.
class ICD11(models.Model):
    """Raw Full ICD-11 Storage Model Matching WHO Excel Format"""

    # WHO Provided Columns
    foundation_uri = models.URLField(max_length=500, blank=True, null=True)
    linearization_uri = models.URLField(max_length=500, blank=True, null=True)

    code = models.CharField(max_length=50, blank=True, null=True)  # ICD Code OR blank (for chapter headers)
    block_id = models.CharField(max_length=100, blank=True, null=True)

    title = models.CharField(max_length=500, blank=True, null=True)
    class_kind = models.CharField(max_length=100, blank=True, null=True)  # chapter / block / stem / category

    depth_in_kind = models.IntegerField(blank=True, null=True)  # Level inside hierarchy

    is_residual = models.BooleanField(blank=True, null=True)  # unspecified/other category
    primary_location = models.BooleanField(blank=True, null=True)

    chapter_no = models.CharField(max_length=50, blank=True, null=True)

    browser_link = models.URLField(max_length=500, blank=True, null=True)

    is_leaf = models.BooleanField(blank=True, null=True)  # Important: True → usable diagnosis
    no_of_non_residual_children = models.IntegerField(blank=True, null=True)

    primary_tabulation = models.CharField(max_length=255, blank=True, null=True)

    # Grouping fields (WHO uses these for AI/analytics)
    grouping1 = models.CharField(max_length=255, blank=True, null=True)
    grouping2 = models.CharField(max_length=255, blank=True, null=True)
    grouping3 = models.CharField(max_length=255, blank=True, null=True)
    grouping4 = models.CharField(max_length=255, blank=True, null=True)
    grouping5 = models.CharField(max_length=255, blank=True, null=True)

    dataset_version = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        help_text="WHO release timestamp or version"
    )

    # Internal processing helper flags (not from WHO)
    is_code_usable = models.BooleanField(
        default=False,
        help_text="Mark TRUE if code is valid usable diagnosis (is_leaf=True and code not null)"
    )

    uploaded_on = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    def __str__(self):
        return f"{self.code or 'NO-CODE'} - {self.title}"
    
    class Meta:
        verbose_name = "ICD-11 Raw Data"
        verbose_name_plural = "ICD-11 Raw Data"
        indexes = [
            models.Index(fields=["code"]),
            models.Index(fields=["title"]),
            models.Index(fields=["is_leaf"]),
        ]
        
        
class ICD11HospitalConfig(models.Model):
    icd11 = models.OneToOneField(
        ICD11,
        on_delete=models.CASCADE,
        related_name="hospital_config",
        help_text="Which ICD11 code/chapter this config applies to"
    )

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        help_text="Null => global; not null => branch-specific"
    )

    # Emergency usage
    emergency_allowed = models.BooleanField(
        default=True,
        help_text="Can this diagnosis be used in ER?"
    )

    # Local validity
    VALIDITY_CHOICES = (
        ("ACTIVE", "Active"),
        ("INACTIVE", "Inactive"),
        ("DEPRECATED", "Deprecated"),
    )
    validity_status = models.CharField(
        max_length=20,
        choices=VALIDITY_CHOICES,
        default="ACTIVE",
        help_text="Locally allowed/blocked status"
    )

    # Severity
    SEVERITY_CHOICES = (
        ("MILD", "Mild"),
        ("MODERATE", "Moderate"),
        ("SEVERE", "Severe"),
        ("CRITICAL", "Critical"),
        ("NA", "Not applicable"),
    )
    severity_level = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        default="NA"
    )

    # Infection control
    is_communicable = models.BooleanField(default=False)
    quarantine_required = models.BooleanField(default=False)

    # Gender restrictions
    GENDER_CHOICES = (
        ("ANY", "Any"),
        ("MALE", "Male only"),
        ("FEMALE", "Female only"),
    )
    gender_restriction = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        default="ANY"
    )

    # Age restrictions
    AGE_GROUP_CHOICES = (
        ("ALL", "All ages"),
        ("PED", "Paediatric only"),
        ("ADULT", "Adult only"),
        ("GERI", "Geriatric only"),
    )
    age_group = models.CharField(
        max_length=10,
        choices=AGE_GROUP_CHOICES,
        default="ALL"
    )

    # Default department routing
    DEPARTMENT_ROUTE_CHOICES = (
        ("OPD", "OPD"),
        ("IPD", "IPD Ward"),
        ("ER", "Emergency"),
        ("ICU", "ICU/HDU"),
        ("DAY", "Day Care"),
    )
    default_route = models.CharField(
        max_length=10,
        choices=DEPARTMENT_ROUTE_CHOICES,
        default="OPD"
    )

    # Clinical notes template
    clinical_notes_template = models.TextField(blank=True, null=True)

    # Display / favourites
    display_order = models.IntegerField(blank=True, null=True)
    is_favourite = models.BooleanField(default=False)

    # Disease grouping
    DISEASE_GROUP_CHOICES = (
        ("ACUTE", "Acute"),
        ("CHRONIC", "Chronic"),
        ("NC", "Non-communicable"),
        ("COMM", "Communicable"),
    )
    disease_group = models.CharField(
        max_length=10,
        choices=DISEASE_GROUP_CHOICES,
        blank=True,
        null=True
    )

    # Alerts
    ALERT_LEVEL_CHOICES = (
        ("NONE", "No alert"),
        ("INFO", "Info"),
        ("WARN", "Warning"),
        ("CRITICAL", "Critical"),
    )
    alert_level = models.CharField(
        max_length=10,
        choices=ALERT_LEVEL_CHOICES,
        default="NONE"
    )
    alert_message = models.CharField(max_length=255, blank=True, null=True)

    # Analytics / custom tags
    analytics_tag = models.CharField(max_length=255, blank=True, null=True)
    custom_tag_1 = models.CharField(max_length=255, blank=True, null=True)
    custom_tag_2 = models.CharField(max_length=255, blank=True, null=True)

    # Audit
    created_by = models.ForeignKey(
        User,
        related_name='icd11_config_created_by',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    updated_by = models.ForeignKey(
        User,
        related_name='icd11_config_updated_by',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, blank=True, null=True)

    def __str__(self):
        return f"{self.icd11.code or self.icd11.title} - config ({self.branch or 'global'})"
    
    
    
    
class ICD11LabMap(models.Model):
    icd11 = models.ForeignKey(ICD11, on_delete=models.CASCADE)
    lab_test = models.ForeignKey('master.ServiceTestLive', on_delete=models.CASCADE)

    priority = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        help_text="High / Medium / Low"
    )
    is_mandatory = models.BooleanField(
        default=False,
        help_text="Is this lab test mandatory for this diagnosis?"
    )

    def __str__(self):
        return f"{self.icd11.code} -> {self.lab_test.code}"
    
    
class ICD11ServiceMap(models.Model):
    icd11 = models.ForeignKey(ICD11, on_delete=models.CASCADE)
    service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE)

    ROLE_CHOICES = (
        ("CONSULT", "Consultation"),
        ("PROC", "Procedure"),
        ("RAD", "Radiology"),
        ("OTHER", "Other"),
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="PROC"
    )

    is_recommended = models.BooleanField(
        default=True,
        help_text="Show this as recommended service for this diagnosis?"
    )
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.icd11.code} -> {self.service} ({self.role})"
    
    
class ICD11PrescriptionTemplate(models.Model):
    icd11 = models.ForeignKey(ICD11, on_delete=models.CASCADE)
    drug = models.ForeignKey(ItemMaster, on_delete=models.CASCADE)

    default_dose = models.CharField(max_length=100, blank=True, null=True)
    frequency = models.CharField(max_length=100, blank=True, null=True)
    duration_days = models.IntegerField(blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Template for {self.icd11.code} - {self.drug.name}"
    
    
class Specialty(models.Model):
    name = models.CharField(max_length=100, unique=True)  # e.g. Cardiology, Paediatrics

    def __str__(self):
        return self.name


class ICD11SpecialtyMap(models.Model):
    icd11 = models.ForeignKey(ICD11, on_delete=models.CASCADE)
    specialty = models.ForeignKey(Specialty, on_delete=models.CASCADE)
    is_primary = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.icd11.code} -> {self.specialty.name}"
    
    
class ICD11InsuranceRule(models.Model):
    icd11 = models.ForeignKey(ICD11, on_delete=models.CASCADE)
    plan = models.ForeignKey(InsuranceSchemeMaster, on_delete=models.CASCADE)
    is_covered = models.BooleanField(default=True)
    requires_preauth = models.BooleanField(default=False)
    copay_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        help_text="Optional co-pay %"
    )
    exclusion_notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.plan.name} / {self.icd11.code}"