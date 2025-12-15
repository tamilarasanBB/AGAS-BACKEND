from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from master.serializers import *


class RISReportLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = RISReportLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class RISReportExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RISReportLive  # Replace with your model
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


class RISReportTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RISReportTemp
        fields = "__all__"


class RISReportLiveSerializerView(serializers.ModelSerializer):

    location = serializers.StringRelatedField()

    class Meta:
        model = RISReportLive
        exclude = ["branch"]


class RISReportTempSerializerView(serializers.ModelSerializer):

    location = serializers.StringRelatedField()

    class Meta:
        model = RISReportTemp
        fields = "__all__"


class RISReportTempPASerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = RISReportTemp
        fields = "__all__"


class RISReportLiveViewSerializer(serializers.ModelSerializer):
    location = LocationMasterLiveSerializer()

    class Meta:
        model = RISReportLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *


class LabPendingInvestigationLiveSerializer(serializers.ModelSerializer):
    # order_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # validated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # result_entry_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # report_generated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = LabPendingInvestigationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if instance.visit_id else None
        rep["admission_id"] = (
            str(instance.admission_id) if instance.admission_id else None
        )
        rep["bill_no"] = str(instance.bill_no) if instance.bill_no else None
        rep["service_name"] = (
            str(instance.service_name) if instance.service_name else None
        )

        return rep


class LabPendingInvestigationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabPendingInvestigationLive  # Replace with your model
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


class LabPendingInvestigationTempSerializer(serializers.ModelSerializer):
    # order_date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # validated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # result_entry_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # report_generated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = LabPendingInvestigationTemp
        fields = "__all__"


class LabPendingInvestigationLiveSerializerView(serializers.ModelSerializer):
    order_date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    report_generated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = LabPendingInvestigationLive
        exclude = ["branch"]


class LabPendingInvestigationTempSerializerView(serializers.ModelSerializer):
    order_date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    report_generated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = LabPendingInvestigationTemp
        fields = "__all__"


class LabPendingInvestigationTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    service_name = ServiceMasterLiveSerializer()
    order_date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    report_generated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = LabPendingInvestigationTemp
        fields = "__all__"


class LabPendingInvestigationLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    service_name = ServiceMasterLiveSerializer()
    order_date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    report_generated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = LabPendingInvestigationLive
        fields = "__all__"


class LabPendingInvestigationLiveAPISerializer(serializers.ModelSerializer):

    class Meta:
        model = LabPendingInvestigationLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *
from in_patient.serializers import *


class PendingInvestigationIPDLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at_ipd = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = PendingInvestigationIPDLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if instance.visit_id else None
        rep["bill_no"] = str(instance.bill_no) if instance.bill_no else None
        rep["profile_name"] = (
            str(instance.profile_name) if instance.profile_name else None
        )
        rep["service_name"] = (
            str(instance.service_name) if instance.service_name else None
        )
        rep["admission_id"] = (
            str(instance.admission_id) if instance.admission_id else None
        )
        rep["service_category"] = (
            str(instance.service_category) if instance.service_category else None
        )
        rep["service_sub_category"] = (
            str(instance.service_sub_category)
            if instance.service_sub_category
            else None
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


class PendingInvestigationIPDExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PendingInvestigationIPDLive  # Replace with your model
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


class PendingInvestigationIPDTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at_ipd = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = PendingInvestigationIPDTemp
        fields = "__all__"


class PendingInvestigationIPDLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at_ipd = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    profile_name = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_category = serializers.StringRelatedField()
    service_sub_category = serializers.StringRelatedField()
    service_department = serializers.StringRelatedField()
    service_sub_department = serializers.StringRelatedField()

    class Meta:
        model = PendingInvestigationIPDLive
        exclude = ["branch"]


class PendingInvestigationIPDTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at_ipd = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    profile_name = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    service_category = serializers.StringRelatedField()
    service_sub_category = serializers.StringRelatedField()
    service_department = serializers.StringRelatedField()
    service_sub_department = serializers.StringRelatedField()

    class Meta:
        model = PendingInvestigationIPDTemp
        fields = "__all__"


class PendingInvestigationIPDTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    profile_name = ProfileChargeMasterLiveSerializer()
    service_name = ServiceChargeMasterLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_category = ServiceCategoryLiveSerializer()
    service_sub_category = ServiceSubCategoryLiveSerializer()
    service_department = ServiceDepartmentLiveSerializer()
    service_sub_department = ServiceSubDepartmentLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at_ipd = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = PendingInvestigationIPDTemp
        fields = "__all__"


class PendingInvestigationIPDLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    profile_name = ProfileChargeMasterLiveSerializer()
    service_name = ServiceChargeMasterLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    service_category = ServiceCategoryLiveSerializer()
    service_sub_category = ServiceSubCategoryLiveSerializer()
    service_department = ServiceDepartmentLiveSerializer()
    service_sub_department = ServiceSubDepartmentLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at_ipd = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = PendingInvestigationIPDLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *


class PendingInvestigationmainLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = PendingInvestigationmainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if instance.visit_id else None
        rep["bill_no"] = str(instance.bill_no) if instance.bill_no else None
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class PendingInvestigationmainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PendingInvestigationmainLive  # Replace with your model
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


class PendingInvestigationmainTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = PendingInvestigationmainTemp
        fields = "__all__"


class PendingInvestigationmainLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = PendingInvestigationmainLive
        exclude = ["branch"]


class PendingInvestigationmainTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = PendingInvestigationmainTemp
        fields = "__all__"


class PendingInvestigationmainTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    location = LocationMasterLiveSerializer()

    class Meta:
        model = PendingInvestigationmainTemp
        fields = "__all__"


class PendingInvestigationmainLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    location = LocationMasterLiveSerializer()

    class Meta:
        model = PendingInvestigationmainLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *


class RISPendingInvestigationmainLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = RISPendingInvestigationmainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["bill_no"] = str(instance.bill_no) if instance.bill_no else None
        rep["uhid"] = str(instance.uhid) if instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if instance.visit_id else None
        rep["service"] = str(instance.service) if instance.service else None
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class RISPendingInvestigationmainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = RISPendingInvestigationmainLive  # Replace with your model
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


class RISPendingInvestigationmainTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = RISPendingInvestigationmainTemp
        fields = "__all__"


class RISPendingInvestigationmainLiveSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    service = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = RISPendingInvestigationmainLive
        exclude = ["branch"]


class RISPendingInvestigationmainTempSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    service = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = RISPendingInvestigationmainTemp
        fields = "__all__"


class RISPendingInvestigationmainTempPASerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    service = ServiceMasterLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = RISPendingInvestigationmainTemp
        fields = "__all__"


class RISPendingInvestigationmainLiveViewSerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    service = ServiceMasterLiveSerializer()
    location = LocationMasterLiveSerializer()

    class Meta:
        model = RISPendingInvestigationmainLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *


class SampleCollectedLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectedLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if instance.visit_id else None
        rep["bill_no"] = str(instance.bill_no) if instance.bill_no else None
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class SampleCollectedExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SampleCollectedLive  # Replace with your model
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


class SampleCollectedTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectedTemp
        fields = "__all__"


class SampleCollectedLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = SampleCollectedLive
        exclude = ["branch"]


class SampleCollectedTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = SampleCollectedTemp
        fields = "__all__"


class SampleCollectedTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    location = LocationMasterLiveSerializer()

    class Meta:
        model = SampleCollectedTemp
        fields = "__all__"


class SampleCollectedLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    location = LocationMasterLiveSerializer()

    class Meta:
        model = SampleCollectedLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *


class SampleCollectedIPDLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectedIPDLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if instance.uhid else None
        rep["visit_id"] = str(instance.visit_id) if instance.visit_id else None
        rep["bill_no"] = str(instance.bill_no) if instance.bill_no else None
        rep["location"] = str(instance.location) if instance.location else None

        return rep


class SampleCollectedIPDExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SampleCollectedIPDLive  # Replace with your model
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


class SampleCollectedIPDTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectedIPDTemp
        fields = "__all__"


class SampleCollectedIPDLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = SampleCollectedIPDLive
        exclude = ["branch"]


class SampleCollectedIPDTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    bill_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()

    class Meta:
        model = SampleCollectedIPDTemp
        fields = "__all__"


class SampleCollectedIPDTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    location = LocationMasterLiveSerializer()

    class Meta:
        model = SampleCollectedIPDTemp
        fields = "__all__"


class SampleCollectedIPDLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    visit_id = PatientVisitMainsLiveSerializer()
    bill_no = OpdBillingMainLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    validated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    result_entry_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    location = LocationMasterLiveSerializer()

    class Meta:
        model = SampleCollectedIPDLive
        fields = "__all__"


from laboratory.serializers import *
from master.serializers import *


class LabResultEntryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["test_id"] = str(instance.test_id) if instance.test_id else None
        rep["service_name"] = (
            str(instance.service_name) if instance.service_name else None
        )

        return rep


class LabResultEntryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabResultEntryLive  # Replace with your model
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


class LabResultEntryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryTemp
        fields = "__all__"


class LabResultEntryLiveSerializerView(serializers.ModelSerializer):

    test_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = LabResultEntryLive
        exclude = ["branch"]


class LabResultEntryTempSerializerView(serializers.ModelSerializer):

    test_id = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = LabResultEntryTemp
        fields = "__all__"


class LabResultEntryTempPASerializer(serializers.ModelSerializer):
    test_id = LabPendingInvestigationLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = LabResultEntryTemp
        fields = "__all__"


class LabResultEntryLiveViewSerializer(serializers.ModelSerializer):
    test_id = LabPendingInvestigationLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = LabResultEntryLive
        fields = "__all__"


from laboratory.serializers import *
from master.serializers import *


class LabSampleCollectedLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = LabSampleCollectedLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["pat_id"] = str(instance.pat_id) if instance.pat_id else None
        rep["profile_name"] = (
            str(instance.profile_name) if instance.profile_name else None
        )
        rep["service_name"] = (
            str(instance.service_name) if instance.service_name else None
        )

        return rep


class LabSampleCollectedExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabSampleCollectedLive  # Replace with your model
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


class LabSampleCollectedTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = LabSampleCollectedTemp
        fields = "__all__"


class LabSampleCollectedLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    pat_id = serializers.StringRelatedField()
    profile_name = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = LabSampleCollectedLive
        exclude = ["branch"]


class LabSampleCollectedTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    pat_id = serializers.StringRelatedField()
    profile_name = serializers.StringRelatedField()
    service_name = serializers.StringRelatedField()

    class Meta:
        model = LabSampleCollectedTemp
        fields = "__all__"


class LabSampleCollectedTempPASerializer(serializers.ModelSerializer):
    pat_id = LabPendingInvestigationLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    profile_name = ProfileMasterLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = LabSampleCollectedTemp
        fields = "__all__"


class LabSampleCollectedLiveViewSerializer(serializers.ModelSerializer):
    pat_id = LabPendingInvestigationLiveSerializer()
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    profile_name = ProfileMasterLiveSerializer()
    service_name = ServiceMasterLiveSerializer()

    class Meta:
        model = LabSampleCollectedLive
        fields = "__all__"


class SampleCollectionLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectionLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class SampleCollectionExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SampleCollectionLive  # Replace with your model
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


class SampleCollectionTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectionTemp
        fields = "__all__"


class SampleCollectionLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectionLive
        exclude = ["branch"]


class SampleCollectionTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectionTemp
        fields = "__all__"


class SampleCollectionTempPASerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectionTemp
        fields = "__all__"


class SampleCollectionLiveViewSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = SampleCollectionLive
        fields = "__all__"


class LabResultEntryRecordsLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryRecordsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class LabResultEntryRecordsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabResultEntryRecordsLive  # Replace with your model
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


class LabResultEntryRecordsTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryRecordsTemp
        fields = "__all__"


class LabResultEntryRecordsLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryRecordsLive
        exclude = ["branch"]


class LabResultEntryRecordsTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryRecordsTemp
        fields = "__all__"


class LabResultEntryRecordsTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryRecordsTemp
        fields = "__all__"


class LabResultEntryRecordsLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = LabResultEntryRecordsLive
        fields = "__all__"


class PAPSMEARLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = PAPSMEARLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class PAPSMEARExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PAPSMEARLive  # Replace with your model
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


class PAPSMEARTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = PAPSMEARTemp
        fields = "__all__"


class PAPSMEARLiveSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PAPSMEARLive
        exclude = ["branch"]


class PAPSMEARTempSerializerView(serializers.ModelSerializer):

    class Meta:
        model = PAPSMEARTemp
        fields = "__all__"


class PAPSMEARTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = PAPSMEARTemp
        fields = "__all__"


class PAPSMEARLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = PAPSMEARLive
        fields = "__all__"


class ValidationRecordLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = ValidationRecordLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class ValidationRecordExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ValidationRecordLive  # Replace with your model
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


class ValidationRecordTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = ValidationRecordTemp
        fields = "__all__"


class ValidationRecordLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = ValidationRecordLive
        exclude = ["branch"]


class ValidationRecordTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = ValidationRecordTemp
        fields = "__all__"


class ValidationRecordTempPASerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = ValidationRecordTemp
        fields = "__all__"


class ValidationRecordLiveViewSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = ValidationRecordLive
        fields = "__all__"


class LabPendingInvestigationtestLiveSerializer(serializers.ModelSerializer):

    select_test = LabTestOrderLiveSerializer()
    doctor_name = DoctorTableLiveSerializer()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = LabPendingInvestigationLive
        fields = "__all__"


# chandru


class LabTestResultTempSerializer(serializers.ModelSerializer):
    # Accept objects for foreign keys
    # uhid = serializers.PrimaryKeyRelatedField(
    #     queryset=PatientsRegistrationsAllInOneLive.objects.all()
    # )
    # visit_id = serializers.PrimaryKeyRelatedField(
    #     queryset=PatientVisitMainsLive.objects.all(),
    #     allow_null=True,
    #     required=False
    # )
    # doctor_name = serializers.PrimaryKeyRelatedField(
    #     queryset=DoctorTableLive.objects.all(),
    #     allow_null=True,
    #     required=False
    # )
    # service_name = serializers.PrimaryKeyRelatedField(
    #     queryset=ServiceMasterLive.objects.all(),
    #     allow_null=True,
    #     required=False
    # )

    class Meta:
        model = LabTestResultTemp
        fields = [
            "id",
            "name",
            "uhid",
            "visit_id",
            "doctor_name",
            "service_name",
            "status",
            "test_range",
            "value",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]


class LabTestResultMainSerializer(serializers.ModelSerializer):
    uhid = serializers.PrimaryKeyRelatedField(
        queryset=PatientsRegistrationsAllInOneLive.objects.all()
    )
    visit_id = serializers.PrimaryKeyRelatedField(
        queryset=PatientVisitMainsLive.objects.all(), allow_null=True, required=False
    )
    doctor_name = serializers.PrimaryKeyRelatedField(
        queryset=DoctorTableLive.objects.all(), allow_null=True, required=False
    )
    service_name = serializers.PrimaryKeyRelatedField(
        queryset=ServiceMasterLive.objects.all(), allow_null=True, required=False
    )

    class Meta:
        model = LabTestResultMain
        fields = [
            "id",
            "name",
            "uhid",
            "visit_id",
            "doctor_name",
            "service_name",
            "status",
            "test_range",
            "value",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]


# chandru


class LabTestResultTempSerializer(serializers.ModelSerializer):
    # Accept objects for foreign keys
    # uhid = serializers.PrimaryKeyRelatedField(
    #     queryset=PatientsRegistrationsAllInOneLive.objects.all()
    # )
    # visit_id = serializers.PrimaryKeyRelatedField(
    #     queryset=PatientVisitMainsLive.objects.all(),
    #     allow_null=True,
    #     required=False
    # )
    # doctor_name = serializers.PrimaryKeyRelatedField(
    #     queryset=DoctorTableLive.objects.all(),
    #     allow_null=True,
    #     required=False
    # )
    # service_name = serializers.PrimaryKeyRelatedField(
    #     queryset=ServiceMasterLive.objects.all(),
    #     allow_null=True,
    #     required=False
    # )

    class Meta:
        model = LabTestResultTemp
        fields = [
            "id",
            "name",
            "uhid",
            "visit_id",
            "doctor_name",
            "service_name",
            "status",
            "test_range",
            "value",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["created_at", "updated_at"]


class LabTestResultMainSerializer(serializers.ModelSerializer):
    uhid = serializers.PrimaryKeyRelatedField(
        queryset=PatientsRegistrationsAllInOneLive.objects.all()
    )
    visit_id = serializers.PrimaryKeyRelatedField(
        queryset=PatientVisitMainsLive.objects.all(), allow_null=True, required=False
    )
    doctor_name = serializers.PrimaryKeyRelatedField(
        queryset=DoctorTableLive.objects.all(), allow_null=True, required=False
    )
    service_name = serializers.PrimaryKeyRelatedField(
        queryset=ServiceMasterLive.objects.all(), allow_null=True, required=False
    )

    class Meta:
        model = LabTestResultMain
        fields = [
            "id",
            "name",
            "uhid",
            "visit_id",
            "doctor_name",
            "service_name",
            "status",
            "test_range",
            "value",
            "created_at",
            "updated_at",
        ]

        read_only_fields = ["created_at", "updated_at"]


class LabTestResultMainSerializerGET(serializers.ModelSerializer):

    class Meta:
        model = LabTestResultMain
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["doctor_name"] = (
            str(instance.doctor_name.doctor_name) if instance.doctor_name else None
        )
        rep["service_name"] = (
            str(instance.service_name.service_name) if instance.service_name else None
        )

        return rep


class PendingInvestigationmainLiveSerializerView(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer(read_only=True)
    uhid = PatientsRegistrationsAllInOneLiveSerializer(read_only=True)
    visit_id = PatientVisitMainsLiveSerializer(read_only=True)
    location = LocationMasterLiveSerializer(read_only=True)
    date_time = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")

    class Meta:
        model = PendingInvestigationmainLive
        fields = "__all__"


class SampleMasterLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = SampleMasterLive
        fields = "__all__"


class SampleCollectedLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = SampleCollectedLive
        fields = "__all__"

    def create(self, validated_data):
        print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
        request = self.context.get("request")

        def fetch_or_error(model, field, value, lookup="code"):
            """Dynamic safe lookup"""
            try:
                return model.objects.get(**{lookup: value})
            except model.DoesNotExist:
                raise serializers.ValidationError(
                    {field: f"Invalid {field}: '{value}' — record not found."}
                )

        # Raw values from request
        uhid_code = request.data.get("uhid")
        visit_code = request.data.get("visit_id")
        bill_code = request.data.get("bill_no")
        location_code = request.data.get("location")
        branch_code = request.data.get("branch")
        print("uhid_code", uhid_code)
        print("visit_code", visit_code)
        print("bill_code", bill_code)
        print("location_code", location_code)
        print("branch_code", branch_code)
        # Convert codes to objects safely
        if uhid_code:
            validated_data["uhid"] = fetch_or_error(
                PatientsRegistrationsAllInOneLive, "uhid", uhid_code, "code"
            )

        if visit_code:
            validated_data["visit_id"] = fetch_or_error(
                PatientVisitMainsLive, "visit_id", visit_code, "visit_id"
            )

        if bill_code:
            validated_data["bill_no"] = fetch_or_error(
                OpdBillingMainLive, "bill_no", bill_code, "bill_no"
            )

        if location_code:
            validated_data["location"] = fetch_or_error(
                LocationMasterLive, "location", location_code, "code"
            )

        if branch_code:
            validated_data["branch"] = fetch_or_error(
                Branch, "branch", branch_code, "code"
            )

        return SampleCollectedLive.objects.create(**validated_data)



#maniii

class TubeTypeMasterSerializer(serializers.ModelSerializer):
    sample_type = serializers.SlugRelatedField(
        slug_field="code",
        queryset=SampleMasterLive.objects.all(),
        allow_null=True,
        required=False,
    )

    class Meta:
        model = TubeTypeMaster
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        # extra readable fields (optional)
        if instance.sample_type:
            rep["sample_type_name"] = instance.sample_type.sample_name
            rep["sample_type_code"] = instance.sample_type.code
        return rep