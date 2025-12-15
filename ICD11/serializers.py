from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class ICD11Serializer(serializers.ModelSerializer):
    """
    Normal ICD11 read-only API க்கு use பண்ணக்கூடிய serializer
    (frontend autocomplete, search, etc.)
    """
    class Meta:
        model = ICD11
        fields = [
            "id",
            "foundation_uri",
            "linearization_uri",
            "code",
            "block_id",
            "title",
            "class_kind",
            "depth_in_kind",
            "is_residual",
            "primary_location",
            "chapter_no",
            "browser_link",
            "is_leaf",
            "no_of_non_residual_children",
            "primary_tabulation",
            "grouping1",
            "grouping2",
            "grouping3",
            "grouping4",
            "grouping5",
            "dataset_version",
            "is_code_usable",
            "uploaded_on",
        ]
                
        read_only_fields = ["id", "uploaded_on", "is_code_usable"]

      
      
        
class ICD11ImportSerializer(serializers.Serializer):
    """
    Excel upload API க்கு simple serializer
    """
    file = serializers.FileField(
        help_text="WHO ICD-11 Excel file"
    )
    dataset_version = serializers.CharField(
        required=False,
        allow_blank=True,
        help_text="Optional: WHO release version (ex: 2025-11-24 10:47 UTC)"
    )
    
   # serializers.py

class ICD11HospitalConfigSerializer(serializers.ModelSerializer):
    # write-only field to set ICD11 by id
    icd11_id = serializers.PrimaryKeyRelatedField(
        source="icd11",
        queryset=ICD11.objects.all(),
        write_only=True
    )

    # nested ICD11 info for display
    icd11 = ICD11Serializer(read_only=True)

    branch = serializers.PrimaryKeyRelatedField(read_only=True)
    branch_name = serializers.CharField(source="branch.name", read_only=True)

    class Meta:
        model = ICD11HospitalConfig
        fields = [
            "id",
            "icd11",
            "icd11_id",
            "branch",
            "branch_name",
            "emergency_allowed",
            "validity_status",
            "severity_level",
            "is_communicable",
            "quarantine_required",
            "gender_restriction",
            "age_group",
            "default_route",
            "clinical_notes_template",
            "display_order",
            "is_favourite",
            "disease_group",
            "alert_level",
            "alert_message",
            "analytics_tag",
            "custom_tag_1",
            "custom_tag_2",
        ]
        read_only_fields = ["id", "branch", "branch_name"]




class ICD11HospitalConfigListSerializer(serializers.ModelSerializer):
    icd11_id = serializers.IntegerField(source="icd11.id", read_only=True)
    icd11_code = serializers.CharField(source="icd11.code", read_only=True)
    icd11_title = serializers.CharField(source="icd11.title", read_only=True)

    class Meta:
        model = ICD11HospitalConfig
        fields = [
            "id",
            "icd11_id",
            "icd11_code",
            "icd11_title",
            "emergency_allowed",
            "validity_status",
            "severity_level",
            "is_communicable",
            "quarantine_required",
            "gender_restriction",
            "age_group",
            "default_route",
            "display_order",
            "is_favourite",
            "disease_group",
            "alert_level",
            "alert_message",
        ]
        
        
class ICD11LabMapSerializer(serializers.ModelSerializer):
    lab_test = serializers.SlugRelatedField(
        slug_field="code",
        queryset=ServiceTestLive.objects.all()
    )
    lab_test_code = serializers.CharField(source="lab_test.code", read_only=True)
    lab_test_name = serializers.SerializerMethodField()

    class Meta:
        model = ICD11LabMap
        fields = [
            "id",
            "icd11",
            "lab_test",        # code (for POST/PUT)
            "lab_test_code",   # for display
            "lab_test_name",   # for display
            "priority",
            "is_mandatory",
        ]
        extra_kwargs = {
            "icd11": {"read_only": True},
        }

    def get_lab_test_name(self, obj):
        master = obj.lab_test.test_name
        if master:
            return master.service_name or master.service_title or str(obj.lab_test.code)
        return str(obj.lab_test.code)
    
class ServiceTestLiveListSerializer(serializers.ModelSerializer):
    display_name = serializers.SerializerMethodField()

    class Meta:
        model = ServiceTestLive
        fields = ["code", "display_name"]

    def get_display_name(self, obj):
        master = obj.test_name
        if master:
            return master.service_name or master.service_title or str(obj.code)
        return str(obj.code)
    
    
class ServiceMasterLiveListSerializer(serializers.ModelSerializer):
    display_name = serializers.SerializerMethodField()

    class Meta:
        model = ServiceMasterLive
        fields = ["code", "display_name"]

    def get_display_name(self, obj):
        return obj.service_name or obj.service_title or obj.code

class ICD11ServiceMapSerializer(serializers.ModelSerializer):
    service_code = serializers.CharField(source="service.code", read_only=True)
    service_name = serializers.SerializerMethodField()

    class Meta:
        model = ICD11ServiceMap
        fields = [
            "id",
            "icd11",
            "service",
            "service_code",
            "service_name",
            "role",
            "is_recommended",
            "notes",
        ]
        extra_kwargs = {
            "icd11": {"read_only": True},
        }

    def get_service_name(self, obj):
        return str(obj.service)
    
    
class ICD11DiagnosisSerializer(serializers.ModelSerializer):
    has_lab_map = serializers.SerializerMethodField()

    class Meta:
        model = ICD11
        fields = ("id", "code", "title", "has_lab_map")

    def get_has_lab_map(self, obj):
        return ICD11LabMap.objects.filter(icd11=obj).exists()