from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

# PatientsRegistrationsAllInOneLiveSerializer = apps.get_model('registration', 'PatientsRegistrationsAllInOneLive')
# PatientVisitMainsLiveSerializer = apps.get_model('registration', 'PatientVisitMainsLive')
from datetime import datetime
import qrcode
from io import BytesIO
from django.core.files import File
from rest_framework.validators import UniqueTogetherValidator
from .utils import get_user_display_name  # Import your helper


class MachineNameLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = MachineNameLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class MachineNameExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MachineNameLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class MachineNameTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = MachineNameTemp
        fields = "__all__"


class MachineNameLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = MachineNameLive
        exclude = ["branch"]


class MachineNameTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = MachineNameTemp
        fields = "__all__"


class MachineNameTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = MachineNameTemp
        fields = "__all__"


class MachineNameLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = MachineNameLive
        fields = "__all__"


class ClinicalDepartmentLiveSerializer(serializers.ModelSerializer):
    qr_code_url = serializers.SerializerMethodField()

    class Meta:
        model = ClinicalDepartmentLive
        fields = "__all__"

    def create(self, validated_data):

        request = self.context.get("request")
        print("=request=", request)
        instance = super().create(validated_data)
        qr_content = str(instance.code)
        qr = qrcode.make(qr_content)
        buffer = BytesIO()
        qr.save(buffer, format="PNG")

        file_name = f"{instance.code}.png"
        instance.qr_code_images.save(file_name, File(buffer), save=True)
        return instance

    def get_qr_code_url(self, obj):
        request = self.context.get("request")
        if obj.qr_code_images and request:
            return request.build_absolute_uri(obj.qr_code_images.url)
        return None

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ClinicalDepartmentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClinicalDepartmentLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ClinicalDepartmentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClinicalDepartmentTemp
        fields = "__all__"


class ClinicalDepartmentLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ClinicalDepartmentLive
        exclude = ["branch"]


class ClinicalDepartmentTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ClinicalDepartmentTemp
        fields = "__all__"


class ClinicalDepartmentTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ClinicalDepartmentTemp
        fields = "__all__"


class ClinicalDepartmentLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClinicalDepartmentLive
        fields = "__all__"


class HospitalMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = HospitalMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class HospitalMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = HospitalMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class HospitalMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = HospitalMasterTemp
        fields = "__all__"


class HospitalMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = HospitalMasterLive
        exclude = ["branch"]


class HospitalMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = HospitalMasterTemp
        fields = "__all__"


class HospitalMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = HospitalMasterTemp
        fields = "__all__"


class HospitalMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = HospitalMasterLive
        fields = "__all__"


class CoPayMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CoPayMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class CoPayMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoPayMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class CoPayMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CoPayMasterTemp
        fields = "__all__"


class CoPayMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = CoPayMasterLive
        exclude = ["branch"]


class CoPayMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = CoPayMasterTemp
        fields = "__all__"


class CoPayMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = CoPayMasterTemp
        fields = "__all__"


class CoPayMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = CoPayMasterLive
        fields = "__all__"


class BillingGroupLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BillingGroupExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillingGroupLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BillingGroupTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupTemp
        fields = "__all__"


class BillingGroupLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupLive
        exclude = ["branch"]


class BillingGroupTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupTemp
        fields = "__all__"


class BillingGroupTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupTemp
        fields = "__all__"


class BillingGroupLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupLive
        fields = "__all__"


class OTMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OTMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class OTMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OTMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class OTMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OTMasterTemp
        fields = "__all__"


class OTMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = OTMasterLive
        exclude = ["branch"]


class OTMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = OTMasterTemp
        fields = "__all__"


class OTMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = OTMasterTemp
        fields = "__all__"


class OTMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = OTMasterLive
        fields = "__all__"


class ServiceDepartmentLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceDepartmentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ServiceDepartmentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceDepartmentLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ServiceDepartmentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceDepartmentTemp
        fields = "__all__"


class ServiceDepartmentLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceDepartmentLive
        exclude = ["branch"]


class ServiceDepartmentTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceDepartmentTemp
        fields = "__all__"


class ServiceDepartmentTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceDepartmentTemp
        fields = "__all__"


class ServiceDepartmentLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceDepartmentLive
        fields = "__all__"


class ServiceSubDepartmentLiveSerializer(serializers.ModelSerializer):
    service_department = serializers.PrimaryKeyRelatedField(
        queryset=ServiceDepartmentLive.objects.all()
    )

    class Meta:
        model = ServiceSubDepartmentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ServiceSubDepartmentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceSubDepartmentLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ServiceSubDepartmentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubDepartmentTemp
        fields = "__all__"


class ServiceSubDepartmentLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubDepartmentLive
        exclude = ["branch"]


class ServiceSubDepartmentTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubDepartmentTemp
        fields = "__all__"


class ServiceSubDepartmentTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubDepartmentTemp
        fields = "__all__"


class ServiceSubDepartmentLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubDepartmentLive
        fields = "__all__"


class RoomNumberMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomNumberMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class RoomNumberMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomNumberMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class RoomNumberMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomNumberMasterTemp
        fields = "__all__"


class RoomNumberMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = RoomNumberMasterLive
        exclude = ["branch"]


class RoomNumberMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = RoomNumberMasterTemp
        fields = "__all__"


class RoomNumberMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomNumberMasterTemp
        fields = "__all__"


class RoomNumberMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomNumberMasterLive
        fields = "__all__"


class WingMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = WingMasterLive
        fields = "__all__"
        read_only_fields = ["created_by", "updated_by", "created_at", "updated_at"]

        validators = [
            UniqueTogetherValidator(
                queryset=WingMasterLive.objects.filter(is_deactivate=False),
                fields=["branch", "wing_name"],
                message="A WingMaster with this wing name already exists for this branch.",
            )
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["branch"] = instance.branch.name if instance.branch else None
        if instance.created_by:
            rep["created_by"] = (
                f"{instance.created_by.first_name} {instance.created_by.last_name}".strip()
            )
        else:
            rep["created_by"] = None
        if instance.updated_by:
            rep["updated_by"] = (
                f"{instance.updated_by.first_name} {instance.updated_by.last_name}".strip()
            )
        else:
            rep["updated_by"] = None
        return rep


class WingMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = WingMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class WingMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = WingMasterTemp
        fields = "__all__"


class WingMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WingMasterLive
        exclude = ["branch"]


class WingMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WingMasterTemp
        fields = "__all__"


class WingMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = WingMasterTemp
        fields = "__all__"


class WingMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = WingMasterLive
        fields = "__all__"


class TariffMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TariffMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class TariffMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TariffMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class TariffMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TariffMasterTemp
        fields = "__all__"


class TariffMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = TariffMasterLive
        exclude = ["branch"]


class TariffMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = TariffMasterTemp
        fields = "__all__"


class TariffMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = TariffMasterTemp
        fields = "__all__"


class TariffMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = TariffMasterLive
        fields = "__all__"


class GenderMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = GenderMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class GenderMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = GenderMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class GenderMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = GenderMasterTemp
        fields = "__all__"


class GenderMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = GenderMasterLive
        exclude = ["branch"]


class GenderMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = GenderMasterTemp
        fields = "__all__"


class GenderMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = GenderMasterTemp
        fields = "__all__"


class GenderMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = GenderMasterLive
        fields = "__all__"


class BloodMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BloodMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BloodMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodMasterTemp
        fields = "__all__"


class BloodMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BloodMasterLive
        exclude = ["branch"]


class BloodMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BloodMasterTemp
        fields = "__all__"


class BloodMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodMasterTemp
        fields = "__all__"


class BloodMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodMasterLive
        fields = "__all__"


class GroupMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = GroupMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class GroupMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class GroupMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = GroupMasterTemp
        fields = "__all__"


class GroupMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = GroupMasterLive
        exclude = ["branch"]


class GroupMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = GroupMasterTemp
        fields = "__all__"


class GroupMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = GroupMasterTemp
        fields = "__all__"


class GroupMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = GroupMasterLive
        fields = "__all__"


class LocationMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = LocationMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class LocationMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LocationMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class LocationMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = LocationMasterTemp
        fields = "__all__"


class LocationMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = LocationMasterLive
        exclude = ["branch"]


class LocationMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = LocationMasterTemp
        fields = "__all__"


class LocationMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = LocationMasterTemp
        fields = "__all__"


class LocationMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = LocationMasterLive
        fields = "__all__"


class DesignationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DesignationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DesignationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DesignationLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DesignationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DesignationTemp
        fields = "__all__"


class DesignationLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DesignationLive
        exclude = ["branch"]


class DesignationTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DesignationTemp
        fields = "__all__"


class DesignationTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DesignationTemp
        fields = "__all__"


class DesignationLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DesignationLive
        fields = "__all__"


class DietTypeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DietTypeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DietTypeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DietTypeMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DietTypeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DietTypeMasterTemp
        fields = "__all__"


class DietTypeMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DietTypeMasterLive
        exclude = ["branch"]


class DietTypeMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DietTypeMasterTemp
        fields = "__all__"


class DietTypeMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DietTypeMasterTemp
        fields = "__all__"


class DietTypeMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DietTypeMasterLive
        fields = "__all__"


class TitleMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TitleMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class InsuranceSchemeMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsuranceSchemeMaster
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        return rep


class TitleMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TitleMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class TitleMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TitleMasterTemp
        fields = "__all__"


class TitleMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = TitleMasterLive
        exclude = ["branch"]


class TitleMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = TitleMasterTemp
        fields = "__all__"


class TitleMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = TitleMasterTemp
        fields = "__all__"


class TitleMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = TitleMasterLive
        fields = "__all__"


class CountryMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CountryMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class CountryMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CountryMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class CountryMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CountryMasterTemp
        fields = "__all__"


class CountryMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = CountryMasterLive
        exclude = ["branch"]


class CountryMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = CountryMasterTemp
        fields = "__all__"


class CountryMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = CountryMasterTemp
        fields = "__all__"


class CountryMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = CountryMasterLive
        fields = "__all__"


class DepartmentMasterLiveSerializer(serializers.ModelSerializer):
    # qr_code_url = serializers.SerializerMethodField()

    class Meta:
        model = DepartmentMasterLive
        fields = "__all__"  # This now includes qr_code_url too

    # def create(self, validated_data):

    #     request = self.context.get("request")
    #     print('=request=',request)
    #     instance = super().create(validated_data)
    #     qr_content = str(instance.code)
    #     qr = qrcode.make(qr_content)
    #     buffer = BytesIO()
    #     qr.save(buffer, format='PNG')

    #     file_name = f"{instance.code}.png"
    #     instance.qr_code_image.save(file_name, File(buffer), save=True)
    #     return instance

    # def get_qr_code_url(self, obj):
    #     request = self.context.get('request')
    #     if obj.qr_code_image and request:
    #         return request.build_absolute_uri(obj.qr_code_image.url)
    #     return None


class DepartmentMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepartmentMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DepartmentMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DepartmentMasterTemp
        fields = "__all__"


class DepartmentMasterLiveSerializerView(serializers.ModelSerializer):
    class Meta:
        model = DepartmentMasterLive
        exclude = ["branch"]


class DepartmentMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DepartmentMasterTemp
        fields = "__all__"


class DepartmentMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DepartmentMasterTemp
        fields = "__all__"


class DepartmentMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DepartmentMasterLive
        fields = "__all__"


class PaymentModeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PaymentModeLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PaymentModeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentModeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PaymentModeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PaymentModeTemp
        fields = "__all__"


class PaymentModeLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PaymentModeLive
        exclude = ["branch"]


class PaymentModeTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PaymentModeTemp
        fields = "__all__"


class PaymentModeTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PaymentModeTemp
        fields = "__all__"


class PaymentModeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PaymentModeLive
        fields = "__all__"


class InventoryItemMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InventoryItemMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class InventoryItemMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InventoryItemMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InventoryItemMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InventoryItemMasterTemp
        fields = "__all__"


class InventoryItemMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = InventoryItemMasterLive
        exclude = ["branch"]


class InventoryItemMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = InventoryItemMasterTemp
        fields = "__all__"


class InventoryItemMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = InventoryItemMasterTemp
        fields = "__all__"


class InventoryItemMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = InventoryItemMasterLive
        fields = "__all__"


class BedChargeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedChargeLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BedChargeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BedChargeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BedChargeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedChargeTemp
        fields = "__all__"


class BedChargeLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BedChargeLive
        exclude = ["branch"]


class BedChargeTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BedChargeTemp
        fields = "__all__"


class BedChargeTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BedChargeTemp
        fields = "__all__"


class BedChargeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedChargeLive
        fields = "__all__"


class ScheduleMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ScheduleMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ScheduleMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScheduleMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ScheduleMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ScheduleMasterTemp
        fields = "__all__"


class ScheduleMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ScheduleMasterLive
        exclude = ["branch"]


class ScheduleMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ScheduleMasterTemp
        fields = "__all__"


class ScheduleMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ScheduleMasterTemp
        fields = "__all__"


class ScheduleMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ScheduleMasterLive
        fields = "__all__"


class MaritalStatusMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = MaritalStatusMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class MaritalStatusMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MaritalStatusMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class MaritalStatusMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = MaritalStatusMasterTemp
        fields = "__all__"


class MaritalStatusMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = MaritalStatusMasterLive
        exclude = ["branch"]


class MaritalStatusMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = MaritalStatusMasterTemp
        fields = "__all__"


class MaritalStatusMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = MaritalStatusMasterTemp
        fields = "__all__"


class MaritalStatusMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = MaritalStatusMasterLive
        fields = "__all__"


class ReferredByMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferredByMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ReferredByMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReferredByMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ReferredByMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferredByMasterTemp
        fields = "__all__"


class ReferredByMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ReferredByMasterLive
        fields = "__all__"


class ReferredByMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ReferredByMasterTemp
        fields = "__all__"


class ReferredByMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferredByMasterTemp
        fields = "__all__"


class ReferredByMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReferredByMasterLive
        fields = "__all__"


class RelationMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = RelationMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class RelationMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RelationMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class RelationMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RelationMasterTemp
        fields = "__all__"


class RelationMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = RelationMasterLive
        exclude = ["branch"]


class RelationMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = RelationMasterTemp
        fields = "__all__"


class RelationMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = RelationMasterTemp
        fields = "__all__"


class RelationMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = RelationMasterLive
        fields = "__all__"


class VisitTypeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = VisitTypeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class VisitTypeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitTypeMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class VisitTypeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = VisitTypeMasterTemp
        fields = "__all__"


class VisitTypeMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = VisitTypeMasterLive
        exclude = ["branch"]


class VisitTypeMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = VisitTypeMasterTemp
        fields = "__all__"


class VisitTypeMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = VisitTypeMasterTemp
        fields = "__all__"


class VisitTypeMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = VisitTypeMasterLive
        fields = "__all__"


class ServiceCategoryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceCategoryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ServiceCategoryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceCategoryLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ServiceCategoryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceCategoryTemp
        fields = "__all__"


class ServiceCategoryLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceCategoryLive
        exclude = ["branch"]


class ServiceCategoryTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceCategoryTemp
        fields = "__all__"


class ServiceCategoryTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceCategoryTemp
        fields = "__all__"


class ServiceCategoryLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceCategoryLive
        fields = "__all__"


class ServiceSubCategoryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubCategoryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ServiceSubCategoryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceSubCategoryLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ServiceSubCategoryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubCategoryTemp
        fields = "__all__"


class ServiceSubCategoryLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubCategoryLive
        exclude = ["branch"]


class ServiceSubCategoryTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubCategoryTemp
        fields = "__all__"


class ServiceSubCategoryTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubCategoryTemp
        fields = "__all__"


class ServiceSubCategoryLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceSubCategoryLive
        fields = "__all__"


class PermanentAccessMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PermanentAccessMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PermanentAccessMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PermanentAccessMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessMasterTemp
        fields = "__all__"


class PermanentAccessMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessMasterLive
        exclude = ["branch"]


class PermanentAccessMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessMasterTemp
        fields = "__all__"


class PermanentAccessMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessMasterTemp
        fields = "__all__"


class PermanentAccessMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PermanentAccessMasterLive
        fields = "__all__"


class AccessSiteLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class AccessSiteExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessSiteLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class AccessSiteTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteTemp
        fields = "__all__"


class AccessSiteLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteLive
        exclude = ["branch"]


class AccessSiteTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteTemp
        fields = "__all__"


class AccessSiteTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteTemp
        fields = "__all__"


class AccessSiteLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = AccessSiteLive
        fields = "__all__"


class DialysisStatusMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisStatusMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialysisStatusMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisStatusMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialysisStatusMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisStatusMasterTemp
        fields = "__all__"


class DialysisStatusMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisStatusMasterLive
        exclude = ["branch"]


class DialysisStatusMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisStatusMasterTemp
        fields = "__all__"


class DialysisStatusMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisStatusMasterTemp
        fields = "__all__"


class DialysisStatusMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisStatusMasterLive
        fields = "__all__"


class ClosingAttendentLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClosingAttendentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ClosingAttendentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClosingAttendentLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ClosingAttendentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClosingAttendentTemp
        fields = "__all__"


class ClosingAttendentLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ClosingAttendentLive
        exclude = ["branch"]


class ClosingAttendentTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ClosingAttendentTemp
        fields = "__all__"


class ClosingAttendentTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ClosingAttendentTemp
        fields = "__all__"


class ClosingAttendentLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ClosingAttendentLive
        fields = "__all__"


class CompletionStatusMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CompletionStatusMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class CompletionStatusMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompletionStatusMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class CompletionStatusMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CompletionStatusMasterTemp
        fields = "__all__"


class CompletionStatusMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = CompletionStatusMasterLive
        exclude = ["branch"]


class CompletionStatusMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = CompletionStatusMasterTemp
        fields = "__all__"


class CompletionStatusMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = CompletionStatusMasterTemp
        fields = "__all__"


class CompletionStatusMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = CompletionStatusMasterLive
        fields = "__all__"


class DialysisShiftMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisShiftMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialysisShiftMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisShiftMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialysisShiftMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisShiftMasterTemp
        fields = "__all__"


class DialysisShiftMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisShiftMasterLive
        exclude = ["branch"]


class DialysisShiftMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisShiftMasterTemp
        fields = "__all__"


class DialysisShiftMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisShiftMasterTemp
        fields = "__all__"


class DialysisShiftMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisShiftMasterLive
        fields = "__all__"


class DialyzerRatingMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerRatingMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialyzerRatingMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialyzerRatingMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialyzerRatingMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerRatingMasterTemp
        fields = "__all__"


class DialyzerRatingMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialyzerRatingMasterLive
        exclude = ["branch"]


class DialyzerRatingMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialyzerRatingMasterTemp
        fields = "__all__"


class DialyzerRatingMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerRatingMasterTemp
        fields = "__all__"


class DialyzerRatingMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerRatingMasterLive
        fields = "__all__"


class BruitThrillLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BruitThrillLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BruitThrillExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BruitThrillLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BruitThrillTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BruitThrillTemp
        fields = "__all__"


class BruitThrillLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BruitThrillLive
        exclude = ["branch"]


class BruitThrillTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BruitThrillTemp
        fields = "__all__"


class BruitThrillTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BruitThrillTemp
        fields = "__all__"


class BruitThrillLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BruitThrillLive
        fields = "__all__"


class DialysisAccessMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisAccessMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialysisAccessMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisAccessMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialysisAccessMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisAccessMasterTemp
        fields = "__all__"


class DialysisAccessMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisAccessMasterLive
        exclude = ["branch"]


class DialysisAccessMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisAccessMasterTemp
        fields = "__all__"


class DialysisAccessMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisAccessMasterTemp
        fields = "__all__"


class DialysisAccessMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisAccessMasterLive
        fields = "__all__"


class DialysisDurationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDurationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialysisDurationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisDurationLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialysisDurationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDurationTemp
        fields = "__all__"


class DialysisDurationLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisDurationLive
        exclude = ["branch"]


class DialysisDurationTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisDurationTemp
        fields = "__all__"


class DialysisDurationTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDurationTemp
        fields = "__all__"


class DialysisDurationLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDurationLive
        fields = "__all__"


class PrimaryDialysisTheropistLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PrimaryDialysisTheropistLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PrimaryDialysisTheropistExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrimaryDialysisTheropistLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PrimaryDialysisTheropistTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PrimaryDialysisTheropistTemp
        fields = "__all__"


class PrimaryDialysisTheropistLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PrimaryDialysisTheropistLive
        exclude = ["branch"]


class PrimaryDialysisTheropistTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PrimaryDialysisTheropistTemp
        fields = "__all__"


class PrimaryDialysisTheropistTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PrimaryDialysisTheropistTemp
        fields = "__all__"


class PrimaryDialysisTheropistLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PrimaryDialysisTheropistLive
        fields = "__all__"


class SecondryDialysisTheropistLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = SecondryDialysisTheropistLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class SecondryDialysisTheropistExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SecondryDialysisTheropistLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class SecondryDialysisTheropistTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = SecondryDialysisTheropistTemp
        fields = "__all__"


class SecondryDialysisTheropistLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = SecondryDialysisTheropistLive
        exclude = ["branch"]


class SecondryDialysisTheropistTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = SecondryDialysisTheropistTemp
        fields = "__all__"


class SecondryDialysisTheropistTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = SecondryDialysisTheropistTemp
        fields = "__all__"


class SecondryDialysisTheropistLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = SecondryDialysisTheropistLive
        fields = "__all__"


class AssetTypeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AssetTypeLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class AssetTypeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssetTypeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class AssetTypeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AssetTypeTemp
        fields = "__all__"


class AssetTypeLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = AssetTypeLive
        exclude = ["branch"]


class AssetTypeTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = AssetTypeTemp
        fields = "__all__"


class AssetTypeTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = AssetTypeTemp
        fields = "__all__"


class AssetTypeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = AssetTypeLive
        fields = "__all__"


class IsoUfLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IsoUfLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class IsoUfExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IsoUfLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class IsoUfTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IsoUfTemp
        fields = "__all__"


class IsoUfLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = IsoUfLive
        exclude = ["branch"]


class IsoUfTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = IsoUfTemp
        fields = "__all__"


class IsoUfTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = IsoUfTemp
        fields = "__all__"


class IsoUfLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = IsoUfLive
        fields = "__all__"


class DialysateTypeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysateTypeLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)

    #     return rep


class DialysateTypeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysateTypeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialysateTypeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysateTypeTemp
        fields = "__all__"


class DialysateTypeLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysateTypeLive
        exclude = ["branch"]


class DialysateTypeTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysateTypeTemp
        fields = "__all__"


class DialysateTypeTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysateTypeTemp
        fields = "__all__"


class DialysateTypeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysateTypeLive
        fields = "__all__"


class NeedleTypeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = NeedleTypeLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class NeedleTypeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = NeedleTypeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class NeedleTypeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = NeedleTypeTemp
        fields = "__all__"


class NeedleTypeLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = NeedleTypeLive
        exclude = ["branch"]


class NeedleTypeTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = NeedleTypeTemp
        fields = "__all__"


class NeedleTypeTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = NeedleTypeTemp
        fields = "__all__"


class NeedleTypeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = NeedleTypeLive
        fields = "__all__"


class DialyzerLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialyzerExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialyzerLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialyzerTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerTemp
        fields = "__all__"


class DialyzerLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialyzerLive
        exclude = ["branch"]


class DialyzerTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialyzerTemp
        fields = "__all__"


class DialyzerTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerTemp
        fields = "__all__"


class DialyzerLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialyzerLive
        fields = "__all__"


class RatingLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = RatingLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class RatingExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RatingLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class RatingTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RatingTemp
        fields = "__all__"


class RatingLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = RatingLive
        exclude = ["branch"]


class RatingTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = RatingTemp
        fields = "__all__"


class RatingTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = RatingTemp
        fields = "__all__"


class RatingLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = RatingLive
        fields = "__all__"


class AnticoagulationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AnticoagulationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class AnticoagulationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnticoagulationLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class AnticoagulationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AnticoagulationTemp
        fields = "__all__"


class AnticoagulationLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = AnticoagulationLive
        exclude = ["branch"]


class AnticoagulationTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = AnticoagulationTemp
        fields = "__all__"


class AnticoagulationTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = AnticoagulationTemp
        fields = "__all__"


class AnticoagulationLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = AnticoagulationLive
        fields = "__all__"


class HeparinTypeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = HeparinTypeLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class HeparinTypeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeparinTypeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class HeparinTypeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = HeparinTypeTemp
        fields = "__all__"


class HeparinTypeLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = HeparinTypeLive
        exclude = ["branch"]


class HeparinTypeTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = HeparinTypeTemp
        fields = "__all__"


class HeparinTypeTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = HeparinTypeTemp
        fields = "__all__"


class HeparinTypeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = HeparinTypeLive
        fields = "__all__"


class PreEquipPreparationMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PreEquipPreparationMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PreEquipPreparationMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PreEquipPreparationMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationMasterTemp
        fields = "__all__"


class PreEquipPreparationMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationMasterLive
        exclude = ["branch"]


class PreEquipPreparationMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationMasterTemp
        fields = "__all__"


class PreEquipPreparationMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationMasterTemp
        fields = "__all__"


class PreEquipPreparationMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PreEquipPreparationMasterLive
        fields = "__all__"


class FrequencyMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = FrequencyMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class FrequencyMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FrequencyMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class FrequencyMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = FrequencyMasterTemp
        fields = "__all__"


class FrequencyMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = FrequencyMasterLive
        exclude = ["branch"]


class FrequencyMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = FrequencyMasterTemp
        fields = "__all__"


class FrequencyMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = FrequencyMasterTemp
        fields = "__all__"


class FrequencyMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = FrequencyMasterLive
        fields = "__all__"


class DialysisDayMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDayMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialysisDayMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisDayMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialysisDayMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDayMasterTemp
        fields = "__all__"


class DialysisDayMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisDayMasterLive
        exclude = ["branch"]


class DialysisDayMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisDayMasterTemp
        fields = "__all__"


class DialysisDayMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDayMasterTemp
        fields = "__all__"


class DialysisDayMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisDayMasterLive
        fields = "__all__"


class WeeklyFrequencyLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = WeeklyFrequencyLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class WeeklyFrequencyExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeeklyFrequencyLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class WeeklyFrequencyTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = WeeklyFrequencyTemp
        fields = "__all__"


class WeeklyFrequencyLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WeeklyFrequencyLive
        exclude = ["branch"]


class WeeklyFrequencyTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WeeklyFrequencyTemp
        fields = "__all__"


class WeeklyFrequencyTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = WeeklyFrequencyTemp
        fields = "__all__"


class WeeklyFrequencyLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = WeeklyFrequencyLive
        fields = "__all__"


class DialysisMembraneMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisMembraneMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DialysisMembraneMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisMembraneMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DialysisMembraneMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisMembraneMasterTemp
        fields = "__all__"


class DialysisMembraneMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisMembraneMasterLive
        exclude = ["branch"]


class DialysisMembraneMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DialysisMembraneMasterTemp
        fields = "__all__"


class DialysisMembraneMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisMembraneMasterTemp
        fields = "__all__"


class DialysisMembraneMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DialysisMembraneMasterLive
        fields = "__all__"


class WardNameLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardNameLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class WardNameExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = WardNameLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class WardNameTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardNameTemp
        fields = "__all__"


class WardNameLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WardNameLive
        exclude = ["branch"]


class WardNameTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WardNameTemp
        fields = "__all__"


class WardNameTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = WardNameTemp
        fields = "__all__"


class WardNameLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardNameLive
        fields = "__all__"


class NursingStationCounterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingStationCounterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class NursingStationCounterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = NursingStationCounterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class NursingStationCounterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingStationCounterTemp
        fields = "__all__"


class NursingStationCounterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = NursingStationCounterLive
        exclude = ["branch"]


class NursingStationCounterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = NursingStationCounterTemp
        fields = "__all__"


class NursingStationCounterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingStationCounterTemp
        fields = "__all__"


class NursingStationCounterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = NursingStationCounterLive
        fields = "__all__"


from master.serializers import *


class FloorMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = FloorMasterLive
        fields = "__all__"
        # read_only_fields = ['created_by', 'updated_by', 'created_at', 'updated_at']

    #     validators = [
    #         UniqueTogetherValidator(
    #             queryset=FloorMasterLive.objects.filter(is_deactivate=False),
    #             fields=['branch','wing_name','floor_name'],
    #             message='A Floor Master with this Floor name and wing name already exists for this branch.'
    #         )
    #     ]
    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["wing_name"] = str(instance.wing_name.wing_name) if  instance.wing_name else None
    #     rep['branch'] = instance.branch.name if instance.branch else None
    #     if instance.created_by:
    #         rep['created_by'] = f"{instance.created_by.first_name} {instance.created_by.last_name}".strip()
    #     else:
    #         rep['created_by'] = None
    #     if instance.updated_by:
    #         rep['updated_by'] = f"{instance.updated_by.first_name} {instance.updated_by.last_name}".strip()
    #     else:
    #         rep['updated_by'] = None
    #     return rep


class FloorMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FloorMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class FloorMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = FloorMasterTemp
        fields = "__all__"


class FloorMasterLiveSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()

    class Meta:
        model = FloorMasterLive
        exclude = ["branch"]


class FloorMasterTempSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()

    class Meta:
        model = FloorMasterTemp
        fields = "__all__"


class FloorMasterTempPASerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()

    class Meta:
        model = FloorMasterTemp
        fields = "__all__"


class FloorMasterLiveViewSerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()

    class Meta:
        model = FloorMasterLive
        fields = "__all__"


class FloorMasterLiveAPISerializer(serializers.ModelSerializer):

    class Meta:
        model = FloorMasterLive
        fields = "__all__"


from master.serializers import *


class BillingGroupTariffLinkLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillingGroupTariffLinkLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["tariff"] = str(instance.tariff.tariff_name) if instance.tariff else None
        rep["billing_group_name"] = (
            str(instance.billing_group_name.billing_group)
            if instance.billing_group_name
            else None
        )
        return rep


class BillingGroupTariffLinkExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillingGroupTariffLinkLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BillingGroupTariffLinkTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupTariffLinkTemp
        fields = "__all__"


class BillingGroupTariffLinkLiveSerializerView(serializers.ModelSerializer):

    tariff = TariffMasterLiveSerializer()
    billing_group_name = BillingGroupLiveSerializer()

    class Meta:
        model = BillingGroupTariffLinkLive
        exclude = ["branch"]


class BillingGroupTariffLinkTempSerializerView(serializers.ModelSerializer):

    tariff = serializers.StringRelatedField()
    billing_group_name = serializers.StringRelatedField()

    class Meta:
        model = BillingGroupTariffLinkTemp
        fields = "__all__"


class BillingGroupTariffLinkTempPASerializer(serializers.ModelSerializer):
    tariff = TariffMasterLiveSerializer()
    billing_group_name = BillingGroupLiveSerializer()

    class Meta:
        model = BillingGroupTariffLinkTemp
        fields = "__all__"


class BillingGroupTariffLinkLiveViewSerializer(serializers.ModelSerializer):
    tariff = TariffMasterLiveSerializer()
    billing_group_name = BillingGroupLiveSerializer()

    class Meta:
        model = BillingGroupTariffLinkLive
        fields = "__all__"


from master.serializers import *


class BranchMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BranchMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["group_id"] = (
            str(instance.group_id.group_name) if instance.group_id else None
        )
        rep["branch_id"] = str(instance.branch_id) if instance.branch_id else None

        return rep


class BranchMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BranchMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BranchMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BranchMasterTemp
        fields = "__all__"


class BranchMasterLiveSerializerView(serializers.ModelSerializer):

    group_id = serializers.StringRelatedField()

    class Meta:
        model = BranchMasterLive
        exclude = ["branch"]


class BranchMasterTempSerializerView(serializers.ModelSerializer):

    group_id = serializers.StringRelatedField()

    class Meta:
        model = BranchMasterTemp
        fields = "__all__"


class BranchMasterTempPASerializer(serializers.ModelSerializer):
    group_id = GroupMasterLiveSerializer()

    class Meta:
        model = BranchMasterTemp
        fields = "__all__"


class BranchMasterLiveViewSerializer(serializers.ModelSerializer):
    group_id = GroupMasterLiveSerializer()

    class Meta:
        model = BranchMasterLive
        fields = "__all__"


from master.serializers import *


class CannulationNurseLiveSerializer(serializers.ModelSerializer):
    # location = LocationMasterLiveSerializer()

    class Meta:
        model = CannulationNurseLive
        fields = "__all__"


class CannulationNurseExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CannulationNurseLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class CannulationNurseTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CannulationNurseTemp
        fields = "__all__"


class CannulationNurseLiveSerializerView(serializers.ModelSerializer):

    # location = serializers.StringRelatedField()

    class Meta:
        model = CannulationNurseLive
        exclude = ["branch"]


class CannulationNurseTempSerializerView(serializers.ModelSerializer):

    location = serializers.StringRelatedField()

    class Meta:
        model = CannulationNurseTemp
        fields = "__all__"


class CannulationNurseTempPASerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = CannulationNurseTemp
        fields = "__all__"


class CannulationNurseLiveViewSerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = CannulationNurseLive
        fields = "__all__"


from master.serializers import *


class CompanySettingLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CompanySettingLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["head_office_location"] = (
            str(instance.head_office_location)
            if instance.head_office_location
            else None
        )

        return rep


class CompanySettingExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanySettingLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class CompanySettingTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CompanySettingTemp
        fields = "__all__"


class CompanySettingLiveSerializerView(serializers.ModelSerializer):

    head_office_location = serializers.StringRelatedField()

    class Meta:
        model = CompanySettingLive
        exclude = ["branch"]


class CompanySettingTempSerializerView(serializers.ModelSerializer):

    head_office_location = serializers.StringRelatedField()

    class Meta:
        model = CompanySettingTemp
        fields = "__all__"


class CompanySettingTempPASerializer(serializers.ModelSerializer):
    head_office_location = LocationMasterLiveSerializer()

    class Meta:
        model = CompanySettingTemp
        fields = "__all__"


class CompanySettingLiveViewSerializer(serializers.ModelSerializer):
    head_office_location = LocationMasterLiveSerializer()

    class Meta:
        model = CompanySettingLive
        fields = "__all__"


from master.serializers import *


class LocationLogoMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = LocationLogoMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class LocationLogoMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LocationLogoMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class LocationLogoMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = LocationLogoMasterTemp
        fields = "__all__"


class LocationLogoMasterLiveSerializerView(serializers.ModelSerializer):

    location = serializers.StringRelatedField()

    class Meta:
        model = LocationLogoMasterLive
        exclude = ["branch"]


class LocationLogoMasterTempSerializerView(serializers.ModelSerializer):

    location = serializers.StringRelatedField()

    class Meta:
        model = LocationLogoMasterTemp
        fields = "__all__"


class LocationLogoMasterTempPASerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = LocationLogoMasterTemp
        fields = "__all__"


class LocationLogoMasterLiveViewSerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = LocationLogoMasterLive
        fields = "__all__"


from master.serializers import *


class TPAMasterLiveSerializer(serializers.ModelSerializer):
    # location = LocationMasterLiveSerializer()
    class Meta:
        model = TPAMasterLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["location"] = str(instance.location) if  instance.location else None

    #     return rep


class TPAMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TPAMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class TPAMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TPAMasterTemp
        fields = "__all__"


class TPAMasterLiveSerializerView(serializers.ModelSerializer):

    location = serializers.StringRelatedField()

    class Meta:
        model = TPAMasterLive
        fields = "__all__"


class TPAMasterTempSerializerView(serializers.ModelSerializer):

    location = serializers.StringRelatedField()

    class Meta:
        model = TPAMasterTemp
        fields = "__all__"


class TPAMasterTempPASerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = TPAMasterTemp
        fields = "__all__"


class TPAMasterLiveViewSerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = TPAMasterLive
        fields = "__all__"


from master.serializers import *


class StateMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = StateMasterLive
        fields = "__all__"


class StateMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = StateMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class StateMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = StateMasterTemp
        fields = "__all__"


class StateMasterLiveSerializerView(serializers.ModelSerializer):

    country = serializers.StringRelatedField()

    class Meta:
        model = StateMasterLive
        exclude = ["branch"]


class StateMasterTempSerializerView(serializers.ModelSerializer):

    country = serializers.StringRelatedField()

    class Meta:
        model = StateMasterTemp
        fields = "__all__"


class StateMasterTempPASerializer(serializers.ModelSerializer):
    country = CountryMasterLiveSerializer()

    class Meta:
        model = StateMasterTemp
        fields = "__all__"


class StateMasterLiveViewSerializer(serializers.ModelSerializer):
    country = CountryMasterLiveSerializer()

    class Meta:
        model = StateMasterLive
        fields = "__all__"


from master.serializers import *


class ServiceMasterLiveSerializer(serializers.ModelSerializer):
    class Meta:
        service_category = ServiceCategoryLiveSerializer()
        service_sub_category = ServiceSubCategoryLiveSerializer()
        service_department = ServiceDepartmentLiveSerializer()
        service_sub_department = ServiceSubDepartmentLiveSerializer()
        model = ServiceMasterLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["service_category"] = str(instance.service_category) if  instance.service_category else None
    #     rep["service_sub_category"] = str(instance.service_sub_category) if  instance.service_sub_category else None
    #     rep["service_department"] = str(instance.service_department) if  instance.service_department else None
    #     rep["service_sub_department"] = str(instance.service_sub_department) if  instance.service_sub_department else None

    #     return rep


class ServiceMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ServiceMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceMasterTemp
        fields = "__all__"


class ServiceMasterLiveSerializerView(serializers.ModelSerializer):

    service_category = serializers.StringRelatedField()
    service_sub_category = serializers.StringRelatedField()
    service_department = serializers.StringRelatedField()
    service_sub_department = serializers.StringRelatedField()

    class Meta:
        model = ServiceMasterLive
        exclude = ["branch"]


class ServiceMasterTempSerializerView(serializers.ModelSerializer):

    service_category = serializers.StringRelatedField()
    service_sub_category = serializers.StringRelatedField()
    service_department = serializers.StringRelatedField()
    service_sub_department = serializers.StringRelatedField()

    class Meta:
        model = ServiceMasterTemp
        fields = "__all__"


class ServiceMasterTempPASerializer(serializers.ModelSerializer):
    service_category = ServiceCategoryLiveSerializer()
    service_sub_category = ServiceSubCategoryLiveSerializer()
    service_department = ServiceDepartmentLiveSerializer()
    service_sub_department = ServiceSubDepartmentLiveSerializer()

    class Meta:
        model = ServiceMasterTemp
        fields = "__all__"


class ServiceMasterLiveViewSerializer(serializers.ModelSerializer):
    service_category = ServiceCategoryLiveSerializer()
    service_sub_category = ServiceSubCategoryLiveSerializer()
    service_department = ServiceDepartmentLiveSerializer()
    service_sub_department = ServiceSubDepartmentLiveSerializer()

    class Meta:
        model = ServiceMasterLive
        fields = "__all__"


from master.serializers import *


class RoomMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomMasterLive
        fields = "__all__"
        validators = [
            UniqueTogetherValidator(
                queryset=RoomMasterLive.objects.filter(is_deactivate=False),
                fields=["branch", "wing_name", "floor_name", "room_number"],
                message="This Room Master with the same wing_name,floor_name and room_number exists for this branch.",
            )
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["wing_name"] = (
            str(instance.wing_name.wing_name) if instance.wing_name else None
        )
        rep["floor_name"] = (
            str(instance.floor_name.floor_name) if instance.floor_name else None
        )

        return rep


class RoomMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class RoomMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomMasterTemp
        fields = "__all__"


class RoomMasterLiveSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()

    class Meta:
        model = RoomMasterLive
        exclude = ["branch"]


class RoomMasterTempSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()

    class Meta:
        model = RoomMasterTemp
        fields = "__all__"


class RoomMasterTempPASerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()

    class Meta:
        model = RoomMasterTemp
        fields = "__all__"


class RoomMasterLiveViewSerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()

    class Meta:
        model = RoomMasterLive
        fields = "__all__"


from master.serializers import *


class DoctorTableLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorTableLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        # rep["doctor_belongs_to"] = str(instance.doctor_belongs_to.name) if  instance.doctor_belongs_to else None
        rep["cleanical_department"] = (
            str(instance.cleanical_department.clinical_department)
            if instance.cleanical_department
            else None
        )
        # rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        # rep["uhid_code"] = str(instance.uhid.code) if  instance.uhid else None

        # rep["location"] = str(instance.location.location_name) if  instance.location_name else None

        return rep


from rest_framework import serializers
from .models import DoctorTableLive


class DoctorTableLiveSerializer1(serializers.ModelSerializer):
    doctor_profile_image_url = serializers.SerializerMethodField()
    doctor_sign_image_url = serializers.SerializerMethodField()

    class Meta:
        model = DoctorTableLive
        # Only include the fields you're sending in the POST request
        fields = [
            "doctor_name",
            "doctor_registration_no",
            "doctor_email_address",
            "doctor_phone_no",
            "doctor_appointment",
            "doctor_date_of_birth",
            "cleanical_department",
            "doctor_department",
            "doctor_fee",
            "registration_expire_date",
            "location",
            "doctor_address",
            "doctor_online_fee",
            "experience",
            "language",
            "doctor_qualification",
            "doctor_about",
            "doctor_profile_image",
            "doctor_sign_image",
            "doctor_profile_image_url",  # Added field
            "doctor_sign_image_url",
            "code",
            "created_by",
            "doctor_location",
        ]

    def get_doctor_profile_image_url(self, obj):
        request = self.context.get("request")
        if request and obj.doctor_profile_image:
            return request.build_absolute_uri(obj.doctor_profile_image.url)
        return None

    def get_doctor_sign_image_url(self, obj):
        request = self.context.get("request")
        if obj.doctor_sign_image:
            return request.build_absolute_uri(obj.doctor_sign_image.url)
        return None


class DoctorTableExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorTableLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DoctorTableTempSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorTableTemp
        fields = "__all__"


class DoctorTableLiveSerializerView(serializers.ModelSerializer):
    doctor_name = serializers.StringRelatedField()
    doctor_belongs_to = serializers.StringRelatedField()
    cleanical_department = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = DoctorTableLive
        exclude = ["branch"]


# In your serializers.py
class DoctorTableLivesSerializerView(serializers.ModelSerializer):
    # Include related field names instead of just IDs
    department_name = serializers.CharField(
        source="cleanical_department.clinical_department", read_only=True
    )
    location_name = serializers.CharField(
        source="location.location_name", read_only=True
    )

    class Meta:
        model = DoctorTableLive
        fields = [
            "code",
            "doctor_name",
            "doctor_fee",
            "doctor_online_fee",
            "doctor_email_address",
            "department_name",
            "location_name",
            "experience",
            "doctor_qualification",
            "doctor_about",
            "language",
            # Add any other fields you want to display
        ]


class DoctorTableTempSerializerView(serializers.ModelSerializer):
    doctor_belongs_to = serializers.StringRelatedField()
    cleanical_department = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = DoctorTableTemp
        fields = "__all__"


class DoctorTableTempPASerializer(serializers.ModelSerializer):
    doctor_belongs_to = BranchMasterLiveSerializer()
    cleanical_department = ClinicalDepartmentLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = DoctorTableTemp
        fields = "__all__"


class DoctorTableLiveViewSerializer(serializers.ModelSerializer):
    doctor_belongs_to = BranchMasterLiveSerializer()
    cleanical_department = ClinicalDepartmentLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = DoctorTableLive
        fields = "__all__"


class DoctorTableCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorTableLive
        fields = "__all__"


from master.serializers import *


class ReportSettingLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReportSettingLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["company_name"] = (
            str(instance.company_name) if instance.company_name else None
        )
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class ReportSettingExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportSettingLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ReportSettingTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReportSettingTemp
        fields = "__all__"


class ReportSettingLiveSerializerView(serializers.ModelSerializer):

    company_name = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = ReportSettingLive
        exclude = ["branch"]


class ReportSettingTempSerializerView(serializers.ModelSerializer):

    company_name = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = ReportSettingTemp
        fields = "__all__"


class ReportSettingTempPASerializer(serializers.ModelSerializer):
    company_name = CompanySettingLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = ReportSettingTemp
        fields = "__all__"


class ReportSettingLiveViewSerializer(serializers.ModelSerializer):
    company_name = CompanySettingLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = ReportSettingLive
        fields = "__all__"


from master.serializers import *


class DistrictMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DistrictMasterLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["state"] = str(instance.state) if  instance.state else None

    #     return rep


class DistrictMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DistrictMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DistrictMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DistrictMasterTemp
        fields = "__all__"


class DistrictMasterLiveSerializerView(serializers.ModelSerializer):

    state = serializers.StringRelatedField()

    class Meta:
        model = DistrictMasterLive
        exclude = ["branch"]


class DistrictMasterTempSerializerView(serializers.ModelSerializer):

    state = serializers.StringRelatedField()

    class Meta:
        model = DistrictMasterTemp
        fields = "__all__"


class DistrictMasterTempPASerializer(serializers.ModelSerializer):
    state = StateMasterLiveSerializer()

    class Meta:
        model = DistrictMasterTemp
        fields = "__all__"


class DistrictMasterLiveViewSerializer(serializers.ModelSerializer):
    state = StateMasterLiveSerializer()

    class Meta:
        model = DistrictMasterLive
        fields = "__all__"


from master.serializers import *


class OpdPackageMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageMasterLive
        fields = "__all__"
        validators = [
            UniqueTogetherValidator(
                queryset=OpdPackageMasterLive.objects.filter(is_deactivate=False),
                fields=["branch", "package_name"],
                message="This OpdPackageMaster with the same package_name exists for this branch.",
            )
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["package_name"] = (
            str(instance.package_name) if instance.package_name else None
        )
        rep["service_department"] = (
            str(instance.service_department) if instance.service_department else None
        )
        rep["service_sub_department"] = (
            str(instance.service_sub_department)
            if instance.service_sub_department
            else None
        )

        return rep


class OpdPackageMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdPackageMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class OpdPackageMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageMasterTemp
        fields = "__all__"


class OpdPackageMasterLiveSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()
    service_department = serializers.StringRelatedField()
    service_sub_department = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageMasterLive
        exclude = ["branch"]


class OpdPackageMastersLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageMasterLive
        exclude = ["branch"]


class OpdPackageMasterTempSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()
    service_department = serializers.StringRelatedField()
    service_sub_department = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageMasterTemp
        fields = "__all__"


class OpdPackageMasterTempPASerializer(serializers.ModelSerializer):
    package_name = ServiceMasterLiveSerializer()
    service_department = ServiceDepartmentLiveSerializer()
    service_sub_department = ServiceSubDepartmentLiveSerializer()

    class Meta:
        model = OpdPackageMasterTemp
        fields = "__all__"


class OpdPackageMasterLiveViewSerializer(serializers.ModelSerializer):
    service_department = ServiceDepartmentLiveSerializer()
    service_sub_department = ServiceSubDepartmentLiveSerializer()

    class Meta:
        model = OpdPackageMasterLive
        fields = "__all__"


from master.serializers import *


class OpdPackageServiceLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageServiceLive
        fields = "__all__"
        # validators = [
        #     UniqueTogetherValidator(
        #         queryset=OpdPackageServiceLive.objects.filter(is_deactivate=False),
        #         fields=['branch', 'package_name','service_name'],
        #         message='This OpdPackageMaster with the same package_name and service_name exists for this branch.'
        #     )
        # ]

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["package_name"] = str(instance.package_name) if  instance.service_name else None
    #     rep["service_name"] = str(instance.service_name) if  instance.service_name else None

    #     return rep


class OpdPackageServiceExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdPackageServiceLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class OpdPackageServiceTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageServiceTemp
        fields = "__all__"


class OpdPackageServiceLiveSerializerView(serializers.ModelSerializer):

    # service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageServiceLive
        exclude = ["branch"]


class OpdPackageServiceTempSerializerView(serializers.ModelSerializer):

    service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageServiceTemp
        fields = "__all__"


class OpdPackageServiceTempPASerializer(serializers.ModelSerializer):
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = OpdPackageServiceTemp
        fields = "__all__"


class OpdPackageServiceLiveViewSerializer(serializers.ModelSerializer):
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = OpdPackageServiceLive
        fields = "__all__"


from master.serializers import *


class ProfileMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProfileMasterLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["profile_name"] = str(instance.profile_name) if  instance.profile_name else None

    #     return rep


class ProfileMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfileMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ProfileMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProfileMasterTemp
        fields = "__all__"


class ProfileMasterLiveSerializerView(serializers.ModelSerializer):

    # profile_name = serializers.StringRelatedField()

    class Meta:
        model = ProfileMasterLive
        exclude = ["branch"]


class ProfileMasterTempSerializerView(serializers.ModelSerializer):

    profile_name = serializers.StringRelatedField()

    class Meta:
        model = ProfileMasterTemp
        fields = "__all__"


class ProfileMasterTempPASerializer(serializers.ModelSerializer):
    profile_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProfileMasterTemp
        fields = "__all__"


class ProfileMasterLiveViewSerializer(serializers.ModelSerializer):
    profile_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProfileMasterLive
        fields = "__all__"


from master.serializers import *


class RadiologyTemplateMasterLiveSerializer(serializers.ModelSerializer):
    service = serializers.StringRelatedField()

    class Meta:
        model = RadiologyTemplateMasterLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["service"] = str(instance.service) if  instance.service else None

    #     return rep


class RadiologyTemplateMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RadiologyTemplateMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class RadiologyTemplateMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RadiologyTemplateMasterTemp
        fields = "__all__"


class RadiologyTemplateMasterLiveSerializerView(serializers.ModelSerializer):

    # service = serializers.StringRelatedField()

    class Meta:
        model = RadiologyTemplateMasterLive
        exclude = ["branch"]


class RadiologyTemplateMasterTempSerializerView(serializers.ModelSerializer):

    service = serializers.StringRelatedField()

    class Meta:
        model = RadiologyTemplateMasterTemp
        fields = "__all__"


class RadiologyTemplateMasterTempPASerializer(serializers.ModelSerializer):
    service = ServiceMasterLiveSerializer()

    class Meta:
        model = RadiologyTemplateMasterTemp
        fields = "__all__"


class RadiologyTemplateMasterLiveViewSerializer(serializers.ModelSerializer):
    service = ServiceMasterLiveSerializer()

    class Meta:
        model = RadiologyTemplateMasterLive
        fields = "__all__"


from master.serializers import *


class ServiceTestLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceTestLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["test_name"] = str(instance.test_name) if instance.test_name else None
        rep["service_name_code"] = (
            str(instance.test_name.code) if instance.test_name else None
        )

        return rep


class ServiceTestExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceTestLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ServiceTestTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceTestTemp
        fields = "__all__"


class ServiceTestLiveSerializerView(serializers.ModelSerializer):

    # test_name = serializers.StringRelatedField()

    class Meta:
        model = ServiceTestLive
        exclude = ["branch"]


class ServiceTestTempSerializerView(serializers.ModelSerializer):

    test_name = serializers.StringRelatedField()

    class Meta:
        model = ServiceTestTemp
        fields = "__all__"


class ServiceTestTempPASerializer(serializers.ModelSerializer):
    test_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ServiceTestTemp
        fields = "__all__"


class ServiceTestLiveViewSerializer(serializers.ModelSerializer):
    test_name = ServiceMasterLiveSerializer()

    class Meta:
        model = fields = "__all__"


from master.serializers import *


class AdmissionWardTypeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionWardTypeLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["floor_name"] = str(instance.floor_name.floor_name) if  instance.floor_name else None
    #     rep["room_number"] = str(instance.room_number.room_number) if  instance.room_number else None

    #     return rep


class AdmissionWardTypeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionWardTypeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class AdmissionWardTypeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionWardTypeTemp
        fields = "__all__"


class AdmissionWardTypeLiveSerializerView(serializers.ModelSerializer):

    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()

    class Meta:
        model = AdmissionWardTypeLive
        exclude = ["branch"]


class AdmissionWardTypeTempSerializerView(serializers.ModelSerializer):

    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()

    class Meta:
        model = AdmissionWardTypeTemp
        fields = "__all__"


class AdmissionWardTypeTempPASerializer(serializers.ModelSerializer):
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()

    class Meta:
        model = AdmissionWardTypeTemp
        fields = "__all__"


class AdmissionWardTypeLiveViewSerializer(serializers.ModelSerializer):
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()

    class Meta:
        model = AdmissionWardTypeLive
        fields = "__all__"


from master.serializers import *


class DoctorScheduleTableLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorScheduleTableLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["select_doctor"] = (
            str(instance.select_doctor.doctor_name) if instance.select_doctor else None
        )

        return rep


class DoctorScheduleTableExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorScheduleTableLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DoctorScheduleTableTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorScheduleTableTemp
        fields = "__all__"


class DoctorScheduleTableLiveSerializerView(serializers.ModelSerializer):

    select_doctor = serializers.StringRelatedField()

    class Meta:
        model = DoctorScheduleTableLive
        exclude = ["branch"]


class DoctorScheduleTableTempSerializerView(serializers.ModelSerializer):

    select_doctor = serializers.StringRelatedField()

    class Meta:
        model = DoctorScheduleTableTemp
        fields = "__all__"


class DoctorScheduleTableTempPASerializer(serializers.ModelSerializer):
    select_doctor = DoctorTableLiveSerializer()

    class Meta:
        model = DoctorScheduleTableTemp
        fields = "__all__"


class DoctorScheduleTableLiveViewSerializer(serializers.ModelSerializer):
    select_doctor = DoctorTableLiveSerializer()

    class Meta:
        model = DoctorScheduleTableLive
        fields = "__all__"


from master.serializers import *


class CityMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CityMasterLive
        fields = "__all__"


class CityMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CityMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class CityMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CityMasterTemp
        fields = "__all__"


class CityMasterLiveSerializerView(serializers.ModelSerializer):

    district = serializers.StringRelatedField()

    class Meta:
        model = CityMasterLive
        exclude = ["branch"]


class CityMasterTempSerializerView(serializers.ModelSerializer):

    district = serializers.StringRelatedField()

    class Meta:
        model = CityMasterTemp
        fields = "__all__"


class CityMasterTempPASerializer(serializers.ModelSerializer):
    district = DistrictMasterLiveSerializer()

    class Meta:
        model = CityMasterTemp
        fields = "__all__"


class CityMasterLiveViewSerializer(serializers.ModelSerializer):
    district = DistrictMasterLiveSerializer()

    class Meta:
        model = CityMasterLive
        fields = "__all__"


from master.serializers import *


class OpdPackageServiceMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageServiceMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["package_name"] = (
            str(instance.package_name.package_name.service_name)
            if instance.package_name
            else None
        )

        return rep


class OpdPackageServiceMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdPackageServiceMainLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class OpdPackageServiceMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageServiceMainTemp
        fields = "__all__"


class OpdPackageServiceMainLiveSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageServiceMainLive
        exclude = ["branch"]


class OpdPackageServiceMainTempSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageServiceMainTemp
        fields = "__all__"


class OpdPackageServiceMainTempPASerializer(serializers.ModelSerializer):
    package_name = OpdPackageMasterLiveSerializer()

    class Meta:
        model = OpdPackageServiceMainTemp
        fields = "__all__"


class OpdPackageServiceMainLiveViewSerializer(serializers.ModelSerializer):
    package_name = OpdPackageMasterLiveSerializer()

    class Meta:
        model = OpdPackageServiceMainLive
        fields = "__all__"


from master.serializers import *


class OpdPackageServiceTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageServiceTempLive
        fields = "__all__"
        validators = [
            UniqueTogetherValidator(
                queryset=OpdPackageServiceTempLive.objects.filter(is_deactivate=False),
                fields=["branch", "package_name", "service_name"],
                message="This OpdPackageMaster with the same package_name and service_name exists for this branch.",
            )
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["package_name"] = (
            str(instance.package_name.package_name.service_name)
            if instance.package_name
            else None
        )
        rep["service_name"] = (
            str(instance.service_name) if instance.service_name else None
        )

        return rep


class OpdPackageServiceTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdPackageServiceTempLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class OpdPackageServiceTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = OpdPackageServiceTempTemp
        fields = "__all__"


class OpdPackageServiceTempLiveSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageServiceTempLive
        exclude = ["branch"]


class OpdPackageServiceTempTempSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = OpdPackageServiceTempTemp
        fields = "__all__"


class OpdPackageServiceTempTempPASerializer(serializers.ModelSerializer):
    package_name = OpdPackageMasterLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = OpdPackageServiceTempTemp
        fields = "__all__"


class OpdPackageServiceTempLiveViewSerializer(serializers.ModelSerializer):
    package_name = OpdPackageMasterLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = OpdPackageServiceTempLive
        fields = "__all__"


from master.serializers import *


class LabTemplateMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = LabTemplateMasterLive
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["profile_name"] = str(instance.profile_name.profile_name.service_name) if  instance.profile_name else None

    #     return rep


class LabTemplateMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTemplateMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class LabTemplateMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = LabTemplateMasterTemp
        fields = "__all__"


class LabTemplateMasterLiveSerializerView(serializers.ModelSerializer):

    # profile_name = serializers.StringRelatedField()

    class Meta:
        model = LabTemplateMasterLive
        exclude = ["branch"]


class LabTemplateMasterTempSerializerView(serializers.ModelSerializer):

    profile_name = serializers.StringRelatedField()

    class Meta:
        model = LabTemplateMasterTemp
        fields = "__all__"


class LabTemplateMasterTempPASerializer(serializers.ModelSerializer):
    profile_name = ProfileMasterLiveSerializer()

    class Meta:
        model = LabTemplateMasterTemp
        fields = "__all__"


class LabTemplateMasterLiveViewSerializer(serializers.ModelSerializer):
    profile_name = ProfileMasterLiveSerializer()

    class Meta:
        model = LabTemplateMasterLive
        fields = "__all__"


from master.serializers import *


class ProfileServiceLiveSerializer(serializers.ModelSerializer):
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProfileServiceLive
        fields = "__all__"

    #     validators = [
    #         UniqueTogetherValidator(
    #             queryset=ProfileServiceLive.objects.filter(is_deactivate=False),
    #             fields=['branch', 'profile_name', 'service_name'],
    #             message='This ProfileService with the same profile and service already exists for this branch.'
    #         )
    #     ]
    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep["profile_name"] = str(instance.profile_name.service_name) if  instance.profile_name else None
    #     rep["service_name"] = str(instance.service_name) if  instance.service_name else None

    #     return rep


class ProfileServiceLiveDataSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProfileServiceLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        # rep["profile_name"] = str(instance.profile_name.code) if  instance.profile_name else None
        rep["service_name"] = (
            str(instance.service_name.code) if instance.service_name else None
        )

        return rep


class ProfileServiceExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfileServiceLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ProfileServiceTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProfileServiceTemp
        fields = "__all__"


class ProfileServiceMainSerializer(serializers.ModelSerializer):
    profile = ProfileMasterLiveSerializer()

    class Meta:
        model = ProfileServiceMain
        fields = "__all__"


class ProfileServiceLiveSerializerView(serializers.ModelSerializer):

    # profile_name = serializers.StringRelatedField()
    # service_name = serializers.StringRelatedField()

    class Meta:
        model = ProfileServiceLive
        exclude = ["branch"]


class ProfileServiceTempSerializerView(serializers.ModelSerializer):

    # profile_name = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = ProfileServiceTemp
        fields = "__all__"


class ProfileServiceTempPASerializer(serializers.ModelSerializer):
    # profile_name = ProfileMasterLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProfileServiceTemp
        fields = "__all__"


class ProfileServiceLiveViewSerializer(serializers.ModelSerializer):
    # profile_name = ProfileMasterLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = ProfileServiceLive
        fields = "__all__"


from master.serializers import *


class AdmissionWardCateLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionWardCateLive
        fields = "__all__"
        validators = [
            UniqueTogetherValidator(
                queryset=AdmissionWardCateLive.objects.filter(is_deactivate=False),
                fields=[
                    "branch",
                    "floor_name",
                    "room_number",
                    "ward_type",
                    "category_name",
                ],
                message="This Admission Ward Cate with the same floor_name, room_number, ward_type and category_name exists for this branch.",
            )
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["floor_name"] = (
            str(instance.floor_name.floor_name) if instance.floor_name else None
        )
        rep["room_number"] = (
            str(instance.room_number.room_number) if instance.room_number else None
        )
        rep["ward_type"] = (
            str(instance.ward_type.ward_type) if instance.ward_type else None
        )

        return rep


class AdmissionWardCateExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdmissionWardCateLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class AdmissionWardCateTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = AdmissionWardCateTemp
        fields = "__all__"


class AdmissionWardCateLiveSerializerView(serializers.ModelSerializer):

    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()
    ward_type = serializers.StringRelatedField()

    class Meta:
        model = AdmissionWardCateLive
        exclude = ["branch"]


class AdmissionWardCateTempSerializerView(serializers.ModelSerializer):

    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()
    ward_type = serializers.StringRelatedField()

    class Meta:
        model = AdmissionWardCateTemp
        fields = "__all__"


class AdmissionWardCateTempPASerializer(serializers.ModelSerializer):
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()

    class Meta:
        model = AdmissionWardCateTemp
        fields = "__all__"


class AdmissionWardCateLiveViewSerializer(serializers.ModelSerializer):
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()

    class Meta:
        model = AdmissionWardCateLive
        fields = "__all__"


from master.serializers import *


class CorporateMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CorporateMasterLive
        fields = "__all__"

    # def to_representation(self, instance):
    # rep = super().to_representation(instance)
    # rep["designation"] = str(instance.designation.designation) if  instance.designation else None
    # rep["city"] = str(instance.city.city) if  instance.city else None
    # rep["tpa_name"] = str(instance.tpa_name.tpa_name) if  instance.tpa_name else None

    # return rep


class CorporateMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CorporateMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class CorporateMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CorporateMasterTemp
        fields = "__all__"


class CorporateMasterLiveSerializerView(serializers.ModelSerializer):

    designation = serializers.StringRelatedField()
    city = serializers.StringRelatedField()

    class Meta:
        model = CorporateMasterLive
        exclude = ["branch"]


class CorporateMasterTempSerializerView(serializers.ModelSerializer):

    designation = serializers.StringRelatedField()
    city = serializers.StringRelatedField()

    class Meta:
        model = CorporateMasterTemp
        fields = "__all__"


class CorporateMasterTempPASerializer(serializers.ModelSerializer):
    designation = DesignationLiveSerializer()
    city = CityMasterLiveSerializer()

    class Meta:
        model = CorporateMasterTemp
        fields = "__all__"


class CorporateMasterLiveViewSerializer(serializers.ModelSerializer):
    designation = DesignationLiveSerializer()
    city = CityMasterLiveSerializer()

    class Meta:
        model = CorporateMasterLive
        fields = "__all__"


from master.serializers import *


class BedMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedMasterLive
        fields = "__all__"
        validators = [
            UniqueTogetherValidator(
                queryset=BedMasterLive.objects.filter(is_deactivate=False),
                fields=[
                    "branch",
                    "wing_name",
                    "floor_name",
                    "room_number",
                    "ward_type",
                    "ward_category",
                ],
                message="This BedMasterLive with the same wing_name, floor_name, room_number,ward_type and ward_category exists for this branch.",
            )
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["wing_name"] = (
            str(instance.wing_name.wing_name) if instance.wing_name else None
        )
        rep["floor_name"] = (
            str(instance.floor_name.floor_name) if instance.floor_name else None
        )
        rep["room_number"] = (
            str(instance.room_number.room_number) if instance.room_number else None
        )
        rep["ward_type"] = (
            str(instance.ward_type.ward_type) if instance.ward_type else None
        )
        rep["ward_category"] = (
            str(instance.ward_category.category_name)
            if instance.ward_category
            else None
        )

        return rep


class BedMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BedMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BedMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedMasterTemp
        fields = "__all__"


class BedMasterLiveSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()
    ward_type = serializers.StringRelatedField()
    ward_category = serializers.StringRelatedField()

    class Meta:
        model = BedMasterLive
        exclude = ["branch"]


class BedMasterTempSerializerView(serializers.ModelSerializer):

    wing_name = serializers.StringRelatedField()
    floor_name = serializers.StringRelatedField()
    room_number = serializers.StringRelatedField()
    ward_type = serializers.StringRelatedField()
    ward_category = serializers.StringRelatedField()

    class Meta:
        model = BedMasterTemp
        fields = "__all__"


class BedMasterTempPASerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_category = AdmissionWardCateLiveSerializer()

    class Meta:
        model = BedMasterTemp
        fields = "__all__"


class BedMasterLiveViewSerializer(serializers.ModelSerializer):
    wing_name = WingMasterLiveSerializer()
    floor_name = FloorMasterLiveSerializer()
    room_number = RoomMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_category = AdmissionWardCateLiveSerializer()

    class Meta:
        model = BedMasterLive
        fields = "__all__"


from master.serializers import *


class IpdPackageMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["package_name"] = (
            str(instance.package_name) if instance.package_name else None
        )
        rep["department"] = (
            str(instance.department.service_department) if instance.department else None
        )
        rep["req_ward_type"] = (
            str(instance.req_ward_type.ward_type) if instance.req_ward_type else None
        )
        rep["req_ward_cate"] = (
            str(instance.req_ward_cate.category_name)
            if instance.req_ward_cate
            else None
        )

        return rep


class IpdPackageMasterLiveApiSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        return rep


class IpdPackageMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IpdPackageMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class IpdPackageMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageMasterTemp
        fields = "__all__"


class IpdPackageMasterLiveSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    req_ward_type = serializers.StringRelatedField()
    req_ward_cate = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageMasterLive
        exclude = ["branch"]


class IpdPackageMasterTempSerializerView(serializers.ModelSerializer):

    package_name = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    req_ward_type = serializers.StringRelatedField()
    req_ward_cate = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageMasterTemp
        fields = "__all__"


class IpdPackageMasterTempPASerializer(serializers.ModelSerializer):
    package_name = ServiceMasterLiveSerializer()
    department = ServiceDepartmentLiveSerializer()
    req_ward_type = AdmissionWardTypeLiveSerializer()
    req_ward_cate = AdmissionWardCateLiveSerializer()

    class Meta:
        model = IpdPackageMasterTemp
        fields = "__all__"


class IpdPackageMasterLiveViewSerializer(serializers.ModelSerializer):
    package_name = ServiceMasterLiveSerializer()
    department = ServiceDepartmentLiveSerializer()
    req_ward_type = AdmissionWardTypeLiveSerializer()
    req_ward_cate = AdmissionWardCateLiveSerializer()

    class Meta:
        model = IpdPackageMasterLive
        fields = "__all__"


from master.serializers import *


class ProfileChargeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProfileChargeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["tariff_id"] = (
            str(instance.tariff_id.tariff_name) if instance.tariff_id else None
        )
        # rep["profile_id"] = str(instance.profile_id.profile_name) if  instance.profile_id else None
        rep["ward_type"] = (
            str(instance.ward_type.ward_type) if instance.ward_type else None
        )
        rep["ward_category"] = (
            str(instance.ward_category.category_name)
            if instance.ward_category
            else None
        )
        rep["service_category"] = (
            str(instance.service_category.service_category)
            if instance.service_category
            else None
        )
        rep["service_sub_category"] = (
            str(instance.service_sub_category.service_sub_category)
            if instance.service_sub_category
            else None
        )

        return rep


class ProfileChargeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfileChargeMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ProfileChargeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProfileChargeMasterTemp
        fields = "__all__"


class ProfileChargeMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ProfileChargeMasterLive
        exclude = ["branch"]


class ProfileChargeMasterTempSerializerView(serializers.ModelSerializer):

    tariff_id = serializers.StringRelatedField()
    # profile_id = serializers.StringRelatedField()
    ward_type = serializers.StringRelatedField()
    ward_category = serializers.StringRelatedField()
    service_category = serializers.StringRelatedField()
    service_sub_category = serializers.StringRelatedField()

    class Meta:
        model = ProfileChargeMasterTemp
        fields = "__all__"


class ProfileChargeMasterTempPASerializer(serializers.ModelSerializer):
    tariff_id = TariffMasterLiveSerializer()
    profile_id = ProfileMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_category = AdmissionWardCateLiveSerializer()
    service_category = ServiceCategoryLiveSerializer()
    service_sub_category = ServiceSubCategoryLiveSerializer()

    class Meta:
        model = ProfileChargeMasterTemp
        fields = "__all__"


class ProfileChargeMasterLiveViewSerializer(serializers.ModelSerializer):
    tariff_id = TariffMasterLiveSerializer()
    profile_id = ProfileMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_category = AdmissionWardCateLiveSerializer()
    service_category = ServiceCategoryLiveSerializer()
    service_sub_category = ServiceSubCategoryLiveSerializer()

    class Meta:
        model = ProfileChargeMasterLive
        fields = "__all__"


from master.serializers import *


class RoomDefinationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomDefinationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["ward_type"] = (
            str(instance.ward_type.ward_type) if instance.ward_type else None
        )
        rep["ward_name"] = (
            str(instance.ward_name.ward_name) if instance.ward_name else None
        )
        rep["ward_cate"] = (
            str(instance.ward_cate.category_name) if instance.ward_cate else None
        )
        rep["wing"] = str(instance.wing.wing_name) if instance.wing else None
        rep["floor"] = str(instance.floor.floor_name) if instance.floor else None
        rep["department"] = (
            str(instance.department.room_no) if instance.department else None
        )
        rep["nursing_counter"] = (
            str(instance.nursing_counter.counter_name)
            if instance.nursing_counter
            else None
        )
        rep["room_no"] = str(instance.room_no.room_no) if instance.room_no else None
        rep["gender"] = str(instance.gender.gender) if instance.gender else None

        return rep


class RoomDefinationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomDefinationLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class RoomDefinationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RoomDefinationTemp
        fields = "__all__"


class RoomDefinationLiveSerializerView(serializers.ModelSerializer):

    ward_type = serializers.StringRelatedField()
    ward_name = serializers.StringRelatedField()
    ward_cate = serializers.StringRelatedField()
    wing = serializers.StringRelatedField()
    floor = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    nursing_counter = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()

    class Meta:
        model = RoomDefinationLive
        exclude = ["branch"]


class RoomDefinationTempSerializerView(serializers.ModelSerializer):

    ward_type = serializers.StringRelatedField()
    ward_name = serializers.StringRelatedField()
    ward_cate = serializers.StringRelatedField()
    wing = serializers.StringRelatedField()
    floor = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    nursing_counter = serializers.StringRelatedField()
    room_no = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()

    class Meta:
        model = RoomDefinationTemp
        fields = "__all__"


class RoomDefinationTempPASerializer(serializers.ModelSerializer):
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_name = WardNameLiveSerializer()
    ward_cate = AdmissionWardCateLiveSerializer()
    wing = WingMasterLiveSerializer()
    floor = FloorMasterLiveSerializer()
    department = RoomNumberMasterLiveSerializer()
    nursing_counter = NursingStationCounterLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()

    class Meta:
        model = RoomDefinationTemp
        fields = "__all__"


class RoomDefinationLiveViewSerializer(serializers.ModelSerializer):
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_name = WardNameLiveSerializer()
    ward_cate = AdmissionWardCateLiveSerializer()
    wing = WingMasterLiveSerializer()
    floor = FloorMasterLiveSerializer()
    department = RoomNumberMasterLiveSerializer()
    nursing_counter = NursingStationCounterLiveSerializer()
    room_no = RoomNumberMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()

    class Meta:
        model = RoomDefinationLive
        fields = "__all__"


from master.serializers import *


class ServiceChargeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceChargeMasterLive
        fields = "__all__"
        validators = [
            UniqueTogetherValidator(
                queryset=ServiceChargeMasterLive.objects.filter(is_deactivate=False),
                fields=["branch", "tariff_name", "service_service"],
                message="This ServiceChargeMaster with the same service_name exists for this branch and tariff.",
            )
        ]

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["tariff_name"] = (
            str(instance.tariff_name.tariff_name) if instance.tariff_name else None
        )
        rep["service_service"] = (
            str(instance.service_service.service_name)
            if instance.service_service
            else None
        )
        rep["ward_type"] = (
            str(instance.ward_type.ward_type) if instance.ward_type else None
        )
        rep["ward_category"] = (
            str(instance.ward_category.category_name)
            if instance.ward_category
            else None
        )
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class ServiceChargeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceChargeMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ServiceChargeMasterLiveSerializerCreate(serializers.ModelSerializer):
    service_service = ServiceMasterLiveSerializer()

    class Meta:
        model = ServiceChargeMasterLive
        fields = "__all__"


class ServiceChargeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ServiceChargeMasterTemp
        fields = "__all__"


class ServiceChargeMasterLiveSerializerView(serializers.ModelSerializer):

    tariff_name = serializers.StringRelatedField()
    service_service = serializers.StringRelatedField()
    ward_type = serializers.StringRelatedField()
    ward_category = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = ServiceChargeMasterLive
        exclude = ["branch"]


class ServiceChargeMasterTempSerializerView(serializers.ModelSerializer):

    tariff_name = serializers.StringRelatedField()
    service_service = serializers.StringRelatedField()
    ward_type = serializers.StringRelatedField()
    ward_category = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = ServiceChargeMasterTemp
        fields = "__all__"


class ServiceChargeMasterTempPASerializer(serializers.ModelSerializer):
    tariff_name = TariffMasterLiveSerializer()
    service_service = ServiceMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_category = AdmissionWardCateLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = ServiceChargeMasterTemp
        fields = "__all__"


class ServiceChargeMasterLiveViewSerializer(serializers.ModelSerializer):
    tariff_name = TariffMasterLiveSerializer()
    service_service = ServiceMasterLiveSerializer()
    ward_type = AdmissionWardTypeLiveSerializer()
    ward_category = AdmissionWardCateLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = ServiceChargeMasterLive
        fields = "__all__"


from master.serializers import *


class BillingGroupCorporateMasterLiveSerializer(serializers.ModelSerializer):
    corporate_name = serializers.StringRelatedField()
    biiling_group = serializers.StringRelatedField()

    class Meta:
        model = BillingGroupCorporateMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["corporate_name"] = (
            str(instance.corporate_name.corporate_name)
            if instance.corporate_name
            else None
        )
        rep["biiling_group"] = (
            str(instance.biiling_group.billing_group)
            if instance.biiling_group
            else None
        )
        rep["biiling_group_code"] = (
            str(instance.biiling_group.code) if instance.biiling_group else None
        )

        return rep


class BillingGroupCorporateMasterLiveSerializer1(serializers.ModelSerializer):
    class Meta:
        model = BillingGroupCorporateMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["corporate_name"] = (
            str(instance.corporate_name.corporate_name)
            if instance.corporate_name
            else None
        )
        rep["biiling_group"] = (
            str(instance.biiling_group.billing_group)
            if instance.biiling_group
            else None
        )
        return rep


class BillingGroupCorporateMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillingGroupCorporateMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BillingGroupCorporateMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BillingGroupCorporateMasterTemp
        fields = "__all__"


class BillingGroupCorporateMasterLiveSerializerView(serializers.ModelSerializer):

    corporate_name = serializers.StringRelatedField()
    biiling_group = serializers.StringRelatedField()

    class Meta:
        model = BillingGroupCorporateMasterLive
        exclude = ["branch"]


class BillingGroupCorporateMasterTempSerializerView(serializers.ModelSerializer):

    corporate_name = serializers.StringRelatedField()
    biiling_group = serializers.StringRelatedField()

    class Meta:
        model = BillingGroupCorporateMasterTemp
        fields = "__all__"


class BillingGroupCorporateMasterTempPASerializer(serializers.ModelSerializer):
    corporate_name = CorporateMasterLiveSerializer()
    biiling_group = BillingGroupLiveSerializer()

    class Meta:
        model = BillingGroupCorporateMasterTemp
        fields = "__all__"


class BillingGroupCorporateMasterLiveViewSerializer(serializers.ModelSerializer):
    corporate_name = CorporateMasterLiveSerializer()
    biiling_group = BillingGroupLiveSerializer()

    class Meta:
        model = BillingGroupCorporateMasterLive
        fields = "__all__"


from master.serializers import *


class IpdPackageMainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["package"] = (
            str(instance.package.package_name.service_name)
            if instance.package
            else None
        )

        return rep


class IpdPackageMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IpdPackageMainLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class IpdPackageMainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageMainTemp
        fields = "__all__"


class IpdPackageMainLiveSerializerView(serializers.ModelSerializer):

    package = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageMainLive
        exclude = ["branch"]


class IpdPackageMainTempSerializerView(serializers.ModelSerializer):

    package = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageMainTemp
        fields = "__all__"


class IpdPackageMainTempPASerializer(serializers.ModelSerializer):
    package = IpdPackageMasterLiveSerializer()

    class Meta:
        model = IpdPackageMainTemp
        fields = "__all__"


class IpdPackageMainLiveViewSerializer(serializers.ModelSerializer):
    package = IpdPackageMasterLiveSerializer()

    class Meta:
        model = IpdPackageMainLive
        fields = "__all__"


from master.serializers import *


class IpdPackageSubLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageSubLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["ipd_package_main"] = (
            str(instance.ipd_package_main.package.package_name.service_name)
            if instance.ipd_package_main
            else None
        )
        rep["package"] = (
            str(instance.package.package_name.service_name)
            if instance.package
            else None
        )
        rep["service"] = str(instance.service) if instance.service else None
        rep["medicine"] = str(instance.medicine.name) if instance.medicine else None
        rep["bed_charge"] = (
            str(instance.bed_charge.bed_charge) if instance.bed_charge else None
        )

        return rep


class IpdPackageSubExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IpdPackageSubLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class IpdPackageSubTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageSubTemp
        fields = "__all__"


class IpdPackageSubLiveSerializerView(serializers.ModelSerializer):

    ipd_package_main = serializers.StringRelatedField()
    package = serializers.StringRelatedField()
    service = serializers.StringRelatedField()
    medicine = serializers.StringRelatedField()
    bed_charge = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageSubLive
        exclude = ["branch"]


class IpdPackageSubTempSerializerView(serializers.ModelSerializer):

    ipd_package_main = serializers.StringRelatedField()
    package = serializers.StringRelatedField()
    service = serializers.StringRelatedField()
    medicine = serializers.StringRelatedField()
    bed_charge = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageSubTemp
        fields = "__all__"


class IpdPackageSubTempPASerializer(serializers.ModelSerializer):
    ipd_package_main = IpdPackageMasterLiveSerializer()
    package = IpdPackageMasterLiveSerializer()
    service = ServiceMasterLiveSerializer()
    medicine = InventoryItemMasterLiveSerializer()
    bed_charge = BedChargeLiveSerializer()

    class Meta:
        model = IpdPackageSubTemp
        fields = "__all__"


class IpdPackageSubLiveViewSerializer(serializers.ModelSerializer):
    ipd_package_main = IpdPackageMasterLiveSerializer()
    package = IpdPackageMasterLiveSerializer()
    service = ServiceMasterLiveSerializer()
    medicine = InventoryItemMasterLiveSerializer()
    bed_charge = BedChargeLiveSerializer()

    class Meta:
        model = IpdPackageSubLive
        fields = "__all__"


from master.serializers import *


class IpdPackageTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["package"] = (
            str(instance.package.package_name.service_name)
            if instance.package
            else None
        )
        rep["service"] = str(instance.service) if instance.service else None

        return rep


class IpdPackageTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IpdPackageTempLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class IpdPackageTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IpdPackageTempTemp
        fields = "__all__"


class IpdPackageTempLiveSerializerView(serializers.ModelSerializer):

    package = serializers.StringRelatedField()
    service = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageTempLive
        exclude = ["branch"]


class IpdPackageTempTempSerializerView(serializers.ModelSerializer):

    package = serializers.StringRelatedField()
    service = serializers.StringRelatedField()

    class Meta:
        model = IpdPackageTempTemp
        fields = "__all__"


class IpdPackageTempTempPASerializer(serializers.ModelSerializer):
    package = IpdPackageMasterLiveSerializer()
    service = ServiceMasterLiveSerializer()

    class Meta:
        model = IpdPackageTempTemp
        fields = "__all__"


class IpdPackageTempLiveViewSerializer(serializers.ModelSerializer):
    package = IpdPackageMasterLiveSerializer()
    service = ServiceMasterLiveSerializer()

    class Meta:
        model = IpdPackageTempLive
        fields = "__all__"


class HolidayMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = HolidayMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class HolidayMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = HolidayMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class HolidayMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = HolidayMasterTemp
        fields = "__all__"


class HolidayMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = HolidayMasterLive
        exclude = ["branch"]


class HolidayMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = HolidayMasterTemp
        fields = "__all__"


class HolidayMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = HolidayMasterTemp
        fields = "__all__"


class HolidayMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = HolidayMasterLive
        fields = "__all__"


class WardTypeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardTypeLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["ward_type"] = str(instance.ward_type) if instance.ward_type else None

        return rep


class WardTypeExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = WardTypeLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class WardTypeTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardTypeTemp
        fields = "__all__"


class WardTypeLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WardTypeLive
        exclude = ["branch"]


class WardTypeTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WardTypeTemp
        fields = "__all__"


class WardTypeTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = WardTypeTemp
        fields = "__all__"


class WardTypeLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardTypeLive
        fields = "__all__"


class ShiftMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShiftMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ShiftMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShiftMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ShiftMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShiftMasterTemp
        fields = "__all__"


class ShiftMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ShiftMasterLive
        exclude = ["branch"]


class ShiftMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ShiftMasterTemp
        fields = "__all__"


class ShiftMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ShiftMasterTemp
        fields = "__all__"


class ShiftMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShiftMasterLive
        fields = "__all__"


class DiagnosisMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DiagnosisMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DiagnosisMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class DiagnosisMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisMasterTemp
        fields = "__all__"


class DiagnosisMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisMasterLive
        fields = "__all__"


class DiagnosisMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisMasterTemp
        fields = "__all__"


class DiagnosisMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisMasterTemp
        fields = "__all__"


class DiagnosisMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DiagnosisMasterLive
        fields = "__all__"


class BedLocationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedLocationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BedLocationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BedLocationLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BedLocationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedLocationTemp
        fields = "__all__"


class BedLocationLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BedLocationLive
        exclude = ["branch"]


class BedLocationTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BedLocationTemp
        fields = "__all__"


class BedLocationTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BedLocationTemp
        fields = "__all__"


class BedLocationLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BedLocationLive
        fields = "__all__"


class ProlongedBleedingAtPuncturedSitesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProlongedBleedingAtPuncturedSitesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ProlongedBleedingAtPuncturedSitesExportLiveSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = ProlongedBleedingAtPuncturedSitesLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class ProlongedBleedingAtPuncturedSitesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProlongedBleedingAtPuncturedSitesTemp
        fields = "__all__"


class ProlongedBleedingAtPuncturedSitesLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ProlongedBleedingAtPuncturedSitesLive
        exclude = ["branch"]


class ProlongedBleedingAtPuncturedSitesTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = ProlongedBleedingAtPuncturedSitesTemp
        fields = "__all__"


class ProlongedBleedingAtPuncturedSitesTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = ProlongedBleedingAtPuncturedSitesTemp
        fields = "__all__"


class ProlongedBleedingAtPuncturedSitesLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProlongedBleedingAtPuncturedSitesLive
        fields = "__all__"


class BankMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BankMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BankMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BankMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class BankMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BankMasterTemp
        fields = "__all__"


class BankMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BankMasterLive
        fields = "__all__"


class BankMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = BankMasterTemp
        fields = "__all__"


class BankMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BankMasterTemp
        fields = "__all__"


class BankMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BankMasterLive
        fields = "__all__"


class MostCommonDocumentTypeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = MostCommonDocumentTypeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class MostCommonDocumentTypeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = MostCommonDocumentTypeMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class MostCommonDocumentTypeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = MostCommonDocumentTypeMasterTemp
        fields = "__all__"


class MostCommonDocumentTypeMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = MostCommonDocumentTypeMasterLive
        exclude = ["branch"]


class MostCommonDocumentTypeMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = MostCommonDocumentTypeMasterTemp
        fields = "__all__"


class MostCommonDocumentTypeMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = MostCommonDocumentTypeMasterTemp
        fields = "__all__"


class MostCommonDocumentTypeMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = MostCommonDocumentTypeMasterLive
        fields = "__all__"


class VolumeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = VolumeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class VolumeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = VolumeMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class VolumeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = VolumeMasterTemp
        fields = "__all__"


class VolumeMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = VolumeMasterLive
        exclude = ["branch"]


class VolumeMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = VolumeMasterTemp
        fields = "__all__"


class VolumeMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = VolumeMasterTemp
        fields = "__all__"


class VolumeMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = VolumeMasterLive
        fields = "__all__"


class InsDocumentLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsDocumentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class InsDocumentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsDocumentLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InsDocumentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsDocumentTemp
        fields = "__all__"


class InsDocumentLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = InsDocumentLive
        fields = "__all__"


class InsDocumentTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = InsDocumentTemp
        fields = "__all__"


class InsDocumentTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = InsDocumentTemp
        fields = "__all__"


class InsDocumentLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsDocumentLive
        fields = "__all__"


class PatientTypeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientTypeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PatientTypeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientTypeMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PatientTypeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientTypeMasterTemp
        fields = "__all__"


class PatientTypeMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PatientTypeMasterLive
        fields = "__all__"


class PatientTypeMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PatientTypeMasterTemp
        fields = "__all__"


class PatientTypeMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientTypeMasterTemp
        fields = "__all__"


class PatientTypeMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PatientTypeMasterLive
        fields = "__all__"


class SampleMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = SampleMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class SampleMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SampleMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class SampleMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = SampleMasterTemp
        fields = "__all__"


class SampleMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = SampleMasterLive
        exclude = ["branch"]


class SampleMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = SampleMasterTemp
        fields = "__all__"


class SampleMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = SampleMasterTemp
        fields = "__all__"


class SampleMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = SampleMasterLive
        fields = "__all__"


class WardCategoryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardCategoryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class WardCategoryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = WardCategoryLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class WardCategoryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardCategoryTemp
        fields = "__all__"


class WardCategoryLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WardCategoryLive
        exclude = ["branch"]


class WardCategoryTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = WardCategoryTemp
        fields = "__all__"


class WardCategoryTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = WardCategoryTemp
        fields = "__all__"


class WardCategoryLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = WardCategoryLive
        fields = "__all__"


# mani
class TemporaryAccessMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class TemporaryAccessMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TemporaryAccessMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class TemporaryAccessMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessMasterTemp
        fields = "__all__"


class TemporaryAccessMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessMasterLive
        exclude = ["branch"]


class TemporaryAccessMasterTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessMasterTemp
        fields = "__all__"


class TemporaryAccessMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessMasterTemp
        fields = "__all__"


class TemporaryAccessMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = TemporaryAccessMasterLive
        fields = "__all__"


class PostEquipPreparationMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PostEquipPreparationMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostEquipPreparationMasterLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PostEquipPreparationMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationMasterTemp
        fields = "__all__"


class PostEquipPreparationMasterLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationMasterLive
        fields = "__all__"


class PostEquipPreparationMasterTempSerializerView(serializers.ModelSerializer):
    class Meta:
        model = PostEquipPreparationMasterTemp
        fields = "__all__"


class PostEquipPreparationMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationMasterTemp
        fields = "__all__"


class PostEquipPreparationMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationMasterLive
        fields = "__all__"


class PostEquipPreparationLivesSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationLive
        fields = "__all__"


class PostEquipPreparationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if instance.visit_id else None
        rep["post_preparation"] = (
            str(instance.post_preparation) if instance.post_preparation else None
        )

        return rep


class PostEquipPreparationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostEquipPreparationLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class PostEquipPreparationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PostEquipPreparationTemp
        fields = "__all__"


class PostEquipPreparationLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    post_preparation = serializers.StringRelatedField()

    class Meta:
        model = PostEquipPreparationLive
        exclude = ["branch"]


class PostEquipPreparationTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    post_preparation = serializers.StringRelatedField()

    class Meta:
        model = PostEquipPreparationTemp
        fields = "__all__"


class PostEquipPreparationTempPASerializer(serializers.ModelSerializer):
    # uhid = PatientsRegistrationsAllInOneLiveSerializer()
    # visit_id = PatientVisitMainsLiveSerializer()
    post_preparation = PostEquipPreparationMasterLiveSerializer(many=True)

    class Meta:
        model = PostEquipPreparationTemp
        fields = "__all__"


class PostEquipPreparationLiveViewSerializer(serializers.ModelSerializer):
    # uhid = PatientsRegistrationsAllInOneLiveSerializer()
    # visit_id = PatientVisitMainsLiveSerializer()
    post_preparation = PostEquipPreparationMasterLiveSerializer(many=True)

    class Meta:
        model = PostEquipPreparationLive
        fields = "__all__"


class NationalityLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = NationalityLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class NationalityExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = NationalityLive  # Replace with your model
        fields = "__all__"  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get("context", {}).get("fields", None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class NationalityTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = NationalityTemp
        fields = "__all__"


class NationalityLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = NationalityLive
        exclude = ["branch"]


class NationalityTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = NationalityTemp
        fields = "__all__"


class NationalityTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = NationalityTemp
        fields = "__all__"


class NationalityLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = NationalityLive
        fields = "__all__"


# =====================================New serializers===============================


class BasicInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = BasicInfo
        fields = "__all__"


class LifestyleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lifestyle
        fields = "__all__"


class MedicalHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalHistory
        fields = "__all__"


class ReproductiveHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ReproductiveHistory
        fields = "__all__"


# class ScreeningSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Screening
#         fields = "__all__"


class ScreeningSymptomSerializer(serializers.ModelSerializer):
    class Meta:
        model = ScreeningSymptom
        fields = "__all__"


class SocialFactorsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SocialFactors
        fields = "__all__"


class SymptomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Symptom
        fields = "__all__"


class WomenHealthScreeningSerializer(serializers.ModelSerializer):
    class Meta:
        model = WomenHealthScreening
        fields = "__all__"


class ANCVisitSerializer(serializers.ModelSerializer):
    class Meta:
        model = ANCVisit
        fields = "__all__"


class DangerSignSerializer(serializers.ModelSerializer):
    class Meta:
        model = DangerSign
        fields = "__all__"


class LabTestSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTest
        fields = "__all__"


class EducationTopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = EducationTopic
        fields = "__all__"


class PatientEducationContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientEducationContent
        fields = "__all__"


class DoctorScheduleTableTimeLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorScheduleTimeTableLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        return rep


class DoctorSlotTableLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DoctorSlotTableLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        return rep


class LabTestOrderLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTestOrderLive
        fields = "__all__"
        read_only_fields = ("created_by", "updated_by", "created_at", "updated_at")

    def to_representation(self, instance):
        representation = super().to_representation(instance)

        # List of all boolean fields in the model
        boolean_fields = [
            "cbc",
            "esr",
            "platelet",
            "hba1c",
            "coagulation",
            "bmp",
            "cmp",
            "lipid",
            "liver",
            "kidney",
            "thyroid",
            "cardiac",
            "glucose",
            "electrolytes",
            "blood_culture",
            "urine_culture",
            "throat_culture",
            "stool_culture",
            "wound_culture",
            "crp",
            "rheumatoid",
            "ana",
            "hepatitis",
            "hiv",
            "chest_xray",
            "abdominal_xray",
            "ct_scan",
            "mri",
            "ultrasound",
            "echo",
            "ekg",
            "tumor_markers",
            "drug_levels",
            "allergy",
            "genetic",
            "hormonal",
            "fasting",
            "urgent_results",
        ]

        # Remove boolean fields that are False
        for field in boolean_fields:
            if field in representation and not representation[field]:
                del representation[field]

        return representation


# =-==============================================Slot Table Serializers===================================================


# ChatGPT
class DoctorSlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = DoctorSlotTableLive
        fields = [
            "slot_start_time",
            "slot_end_time",
            "token_number",
            "is_booked",
            "is_break",
            "include_break_time",
            "break_start_time",
            "break_end_time",
        ]


class DoctorScheduleSerializer(serializers.ModelSerializer):
    slots = DoctorSlotSerializer(many=True, read_only=True)

    class Meta:
        model = DoctorScheduleTimeTableLive
        fields = [
            "code",
            "branch",
            "select_doctor",
            "doctor_schedule_day",
            "doctor_schedule_date",
            "doctor_schedule_start_time",
            "doctor_schedule_end_time",
            "average_consulting_time",
            "consultation_type",
            "slots",
        ]


class LabTestResultLiveVersionSerializer(serializers.ModelSerializer):
    # select_test = LabTestOrderLiveSerializer()
    # doctor_name = DoctorTableLiveSerializer()
    # uhid = PatientsRegistrationsAllInOneLiveSerializer()
    class Meta:
        model = LabTestResultLiveVersion
        fields = "__all__"


from rest_framework import serializers
from .models import GenericMedicine, PrescriptionMedication


class GenericMedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = GenericMedicine
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["medicine_name"] = instance.Medicine_name
        return rep


class PrescriptionMedicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrescriptionMedication
        fields = "__all__"

    # def to_representation(self, instance):
    #     rep = super().to_representation(instance)
    #     rep['medication_name'] = instance.medication.Medicine_name if instance.medication else None
    #     return rep


class PrescriptionMedicationviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrescriptionMedication
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["medication"] = (
            instance.medication.Medicine_name if instance.medication else None
        )
        rep["uhid"] = instance.uhid.first_name if instance.uhid else None
        return rep


class PrescriptionMedicationdetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrescriptionMedication
        fields = "__all__"


class HolidayMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = HolidayMaster
        fields = "__all__"


class HolidayMasterAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = HolidayMasterLive
        fields = "__all__"


# chandru
class TimeTakenSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeTaken
        fields = "__all__"


class ServiceSubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceSubCategory
        fields = "_all_"


class ServiceSubCategoryAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceSubCategory
        fields = "_all_"


class ServiceSubCategorySerializer(serializers.ModelSerializer):
    service_category = ServiceCategoryLiveSerializer()

    class Meta:
        model = ServiceSubCategoryLive
        fields = "__all__"


class ServiceSubCategoryAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceSubCategoryLive
        fields = "__all__"


class VisitTypeMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitTypeMasterLive
        fields = "__all__"


class VisitTypeMasterAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitTypeMasterLive
        fields = "__all__"


class DialysisMembraneMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisMembraneMasterLive
        fields = "__all__"


class DialysisMembraneMasterAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisMembraneMasterLive
        fields = "__all__"


class DialysisDayMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisDayMasterLive
        fields = "__all__"


class DialysisDayMasterAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisDayMasterLive
        fields = "__all__"


class DialysisDurationSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisDurationLive
        fields = "__all__"


class WeeklyFrequencySerializer(serializers.ModelSerializer):
    class Meta:
        model = WeeklyFrequencyLive
        fields = "__all__"


class AccessSiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessSiteLive
        fields = "__all__"


class AccessSiteAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = AccessSiteLive
        fields = "__all__"


class TemporaryAccessMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = TemporaryAccessMasterLive
        fields = "__all__"


class TemporaryAccessMasterAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = TemporaryAccessMasterLive
        fields = "__all__"


class PostDialysisDischargeSheetLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostDialysisDischargeSheetLive
        fields = "__all__"


class PostDialysisDischargeSheetLiveViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostDialysisDischargeSheetLive
        fields = "__all__"


class IsoUfSerializer(serializers.ModelSerializer):
    class Meta:
        model = IsoUfLive
        fields = "__all__"


class IsoUfAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = IsoUfLive
        fields = "__all__"


# manii

from registration.models import *


class VisitPatientSerializer(serializers.ModelSerializer):
    uhid = serializers.CharField(source="uhid.uhid", read_only=True)
    first_name = serializers.CharField(source="uhid.first_name", read_only=True)
    last_name = serializers.CharField(source="uhid.last_name", read_only=True)
    patient_phone = serializers.CharField(source="uhid.patient_phone", read_only=True)
    insurance_name = serializers.CharField(
        source="insurance_name.name", read_only=True
    )  # assuming CorporateMasterLive has `name` field

    class Meta:
        model = PatientVisitMainsLive
        fields = [
            "visit_id",
            "uhid",
            "first_name",
            "last_name",
            "patient_phone",
            "insurance_name",
        ]


# serializers.py
from registration.api_serializers import *


class VisitDiagnosisSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitDiagnosis
        fields = "__all__"
        read_only_fields = ["sequence_no", "diagnosed_by", "created_by", "branch"]


class VisitDiagnosisSerializer3(serializers.ModelSerializer):
    icd_code = serializers.StringRelatedField()

    class Meta:
        model = VisitDiagnosis
        fields = "__all__"
        read_only_fields = ["sequence_no", "diagnosed_by", "created_by", "branch"]


class VisitPatientInfoSerializer(serializers.Serializer):
    visit_id = serializers.CharField()
    uhid = serializers.CharField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    patient_phone = serializers.CharField(allow_null=True)
    insurance_name = serializers.CharField(allow_null=True)


class BillingServiceSerializer(serializers.Serializer):
    """
    Serializer for each individual service inside the billing request.
    """

    service_id = serializers.CharField(required=True)
    quantity = serializers.IntegerField(required=True, min_value=1)
    charge = serializers.FloatField(required=False, default=0.0)
    discount = serializers.FloatField(required=False, default=0.0)


class BillingCreateSerializer(serializers.Serializer):
    """
    Serializer for CreateBillingView input validation.
    """

    visit_id = serializers.CharField(required=True)
    payment_mode = serializers.ChoiceField(
        choices=[
            ("cash", "Cash"),
            ("card", "Card"),
            ("upi", "UPI"),
            ("insurance", "Insurance"),
            ("credit", "Credit"),
        ],
        required=True,
    )
    services = BillingServiceSerializer(many=True, required=True)
    diagnosis_codes = serializers.ListField(
        child=serializers.CharField(), required=False, allow_empty=True
    )

    def validate_services(self, services):
        """
        Ensure at least one service and all service IDs are valid.
        """
        if not services:
            raise serializers.ValidationError("At least one service must be provided.")

        for s in services:
            if "service_id" not in s or not s["service_id"]:
                raise serializers.ValidationError(
                    "Each service must include a valid service_id."
                )
        return services


class TariffMasterLiveSerializer1(serializers.ModelSerializer):
    InsuranceSchemeMaster = InsuranceSchemeMasterSerializer(read_only=True)

    class Meta:
        model = TariffMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class InsuranceCalculationSerializer(serializers.Serializer):
    visit_id = serializers.CharField(max_length=50)
    services = serializers.ListField(child=serializers.DictField())


class OpdBillingSubLiveSerializer1(serializers.ModelSerializer):
    class Meta:
        model = OpdBillingSubLive
        fields = "__all__"


class OpdBillingMainLiveSerializer1(serializers.ModelSerializer):
    opd_sub_items = OpdBillingSubLiveSerializer1(
        many=True, write_only=True, required=False
    )

    class Meta:
        model = OpdBillingMainLive
        fields = "__all__"

    def create(self, validated_data):
        sub_items_data = validated_data.pop("opd_sub_items", [])

        # 🔹 Create main bill
        main_bill = OpdBillingMainLive.objects.create(**validated_data)

        # 🔹 Create related sub records
        for sub_data in sub_items_data:
            OpdBillingSubLive.objects.create(bill_no=main_bill, **sub_data)  # FK link

        return main_bill


class OpdBillingSubSerializer3(serializers.Serializer):
    code = serializers.CharField()
    branch = serializers.CharField(source="branch.code", default=None)
    service_name = serializers.CharField(
        source="service_name.service_name", default=None
    )
    service_charge = serializers.FloatField()
    quantity = serializers.IntegerField()
    discount = serializers.FloatField()
    payable_amount = serializers.FloatField(allow_null=True)
    net_amount = serializers.FloatField()
    paid_amount = serializers.FloatField(allow_null=True)
    outstanding_amount = serializers.FloatField(allow_null=True)
    order_id = serializers.CharField(allow_null=True)
    requisition_id = serializers.CharField(allow_null=True)


class OpdBillingMainSummarySerializer3(serializers.Serializer):
    code = serializers.CharField()
    bill_no = serializers.CharField()
    bill_date_time = serializers.DateTimeField()
    uhid = serializers.CharField(source="uhid.code", allow_null=True)
    patient_name = serializers.CharField(source="uhid.patient_name", allow_null=True)
    service_charge = serializers.FloatField()
    quantity = serializers.IntegerField()
    discount = serializers.FloatField()
    payable_amount = serializers.FloatField()
    net_amount = serializers.FloatField()
    paid_amount = serializers.FloatField()
    outstanding_amount = serializers.FloatField()
    payment_mode = serializers.CharField(allow_null=True)


class DialysisDishchargeMedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisDishchargeMedicine
        fields = [
            "visit_id",
            "med_name",
            "dosage",
        ]


class DialysisDishchargeMedicineUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisDishchargeMedicine
        fields = ["med_name", "dosage"]


class DialysisDishchargeMedicineSerializerview(serializers.ModelSerializer):
    class Meta:
        model = DialysisDishchargeMedicine
        fields = "__all__"


class DialysisPrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DialysisPrescription
        # use exact field names as in your model (note: 'namw1' used as provided)
        fields = ["id", "branch", "visit_id", "main_id", "namw1", "name2"]
        read_only_fields = ["id"]


class DialysisPrescriptionSerializerUpdate(serializers.ModelSerializer):
    class Meta:
        model = DialysisPrescription
        # use exact field names as in your model (note: 'namw1' used as provided)
        fields = ["id", "namw1", "name2"]


class PostDialysisDishchargeMedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostDialysisDishchargeMedicine
        # use exact field names from your model
        fields = [
            "id",
            "branch",
            "visit_id",
            "main_id",
            "post_med_name",
            "outs_ource_med_name",
        ]
        read_only_fields = ["id"]


class PostDialysisDishchargeMedicineSerializerview(serializers.ModelSerializer):
    post_med_name = InventoryItemMasterLiveSerializerView()

    class Meta:
        model = PostDialysisDishchargeMedicine
        # use exact field names from your model
        fields = [
            "id",
            "branch",
            "visit_id",
            "main_id",
            "post_med_name",
            "outs_ource_med_name",
        ]
        read_only_fields = ["id"]


class PostDialysisDishchargeMedicineSerializerUpdate(serializers.ModelSerializer):
    class Meta:
        model = PostDialysisDishchargeMedicine
        # use exact field names from your model
        fields = ["id", "post_med_name", "outs_ource_med_name"]


class PatientsRegistrationsAllInOneLiveSerializer11(serializers.ModelSerializer):
    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = "__all__"


class PatientVisitMainsLiveSerializer11(serializers.ModelSerializer):
    class Meta:
        model = PatientVisitMainsLive
        fields = "__all__"
