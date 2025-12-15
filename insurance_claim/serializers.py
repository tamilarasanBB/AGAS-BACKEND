from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer

from master.serializers import *
from registration.serializers import *
from in_patient.serializers import *

class InsurancePaymentDetailMainLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentDetailMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["pay_type"] = str(instance.pay_type) if  instance.pay_type else None
        rep["location_id"] = str(instance.location_id) if  instance.location_id else None
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None

        return rep


class InsurancePaymentDetailMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsurancePaymentDetailMainLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InsurancePaymentDetailMainTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentDetailMainTemp
        fields = "__all__"
        
class InsurancePaymentDetailMainLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    pay_type = serializers.StringRelatedField()
    location_id = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()

    class Meta:
        model = InsurancePaymentDetailMainLive
        exclude = ["branch"]

class InsurancePaymentDetailMainTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    pay_type = serializers.StringRelatedField()
    location_id = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()

    class Meta:
        model = InsurancePaymentDetailMainTemp
        fields = "__all__"


class InsurancePaymentDetailMainTempPASerializer(serializers.ModelSerializer):
    pay_type = PaymentModeLiveSerializer()
    location_id = LocationMasterLiveSerializer()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentDetailMainTemp
        fields = "__all__"

class InsurancePaymentDetailMainLiveViewSerializer(serializers.ModelSerializer):
    pay_type = PaymentModeLiveSerializer()
    location_id = LocationMasterLiveSerializer()
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentDetailMainLive
        fields = "__all__"


from in_patient.serializers import *

class IPDInsuranceChecklistParentLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDInsuranceChecklistParentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None

        return rep


class IPDInsuranceChecklistParentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IPDInsuranceChecklistParentLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class IPDInsuranceChecklistParentTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDInsuranceChecklistParentTemp
        fields = "__all__"
        
class IPDInsuranceChecklistParentLiveSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()

    class Meta:
        model = IPDInsuranceChecklistParentLive
        exclude = ["branch"]

class IPDInsuranceChecklistParentTempSerializerView(serializers.ModelSerializer):

    bill_no = serializers.StringRelatedField()

    class Meta:
        model = IPDInsuranceChecklistParentTemp
        fields = "__all__"


class IPDInsuranceChecklistParentTempPASerializer(serializers.ModelSerializer):
    bill_no = IPDBillingMainLiveSerializer()

    class Meta:
        model = IPDInsuranceChecklistParentTemp
        fields = "__all__"

class IPDInsuranceChecklistParentLiveViewSerializer(serializers.ModelSerializer):
    bill_no = IPDBillingMainLiveSerializer()

    class Meta:
        model = IPDInsuranceChecklistParentLive
        fields = "__all__"


from registration.serializers import *

class InsuranceChecklistParentLiveSerializer(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsuranceChecklistParentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None

        return rep


class InsuranceChecklistParentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsuranceChecklistParentLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InsuranceChecklistParentTempSerializer(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsuranceChecklistParentTemp
        fields = "__all__"
        
class InsuranceChecklistParentLiveSerializerView(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    bill_no = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()

    class Meta:
        model = InsuranceChecklistParentLive
        exclude = ["branch"]

class InsuranceChecklistParentTempSerializerView(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    bill_no = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()

    class Meta:
        model = InsuranceChecklistParentTemp
        fields = "__all__"


class InsuranceChecklistParentTempPASerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = InsuranceChecklistParentTemp
        fields = "__all__"

class InsuranceChecklistParentLiveViewSerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = InsuranceChecklistParentLive
        fields = "__all__"


from registration.serializers import *

class InsuranceRaisingQueriesLiveSerializer(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsuranceRaisingQueriesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["bill_no"] = str(instance.bill_no) if  instance.bill_no else None
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None

        return rep


class InsuranceRaisingQueriesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsuranceRaisingQueriesLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InsuranceRaisingQueriesTempSerializer(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsuranceRaisingQueriesTemp
        fields = "__all__"
        
class InsuranceRaisingQueriesLiveSerializerView(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    bill_no = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()

    class Meta:
        model = InsuranceRaisingQueriesLive
        exclude = ["branch"]

class InsuranceRaisingQueriesTempSerializerView(serializers.ModelSerializer):
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    bill_no = serializers.StringRelatedField()
    uhid = serializers.StringRelatedField()

    class Meta:
        model = InsuranceRaisingQueriesTemp
        fields = "__all__"


class InsuranceRaisingQueriesTempPASerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = InsuranceRaisingQueriesTemp
        fields = "__all__"

class InsuranceRaisingQueriesLiveViewSerializer(serializers.ModelSerializer):
    bill_no = OpdBillingMainLiveSerializer()
    bill_datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveSerializer()

    class Meta:
        model = InsuranceRaisingQueriesLive
        fields = "__all__"



class InsurancePaymentBillDetailLiveSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentBillDetailLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class InsurancePaymentBillDetailExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsurancePaymentBillDetailLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InsurancePaymentBillDetailTempSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentBillDetailTemp
        fields = "__all__"
        
class InsurancePaymentBillDetailLiveSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')


    class Meta:
        model = InsurancePaymentBillDetailLive
        exclude = ["branch"]

class InsurancePaymentBillDetailTempSerializerView(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')


    class Meta:
        model = InsurancePaymentBillDetailTemp
        fields = "__all__"


class InsurancePaymentBillDetailTempPASerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentBillDetailTemp
        fields = "__all__"

class InsurancePaymentBillDetailLiveViewSerializer(serializers.ModelSerializer):
    date_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InsurancePaymentBillDetailLive
        fields = "__all__"



class InsuranceCheckListMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceCheckListMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class InsuranceCheckListMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsuranceCheckListMasterLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InsuranceCheckListMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceCheckListMasterTemp
        fields = "__all__"
        
class InsuranceCheckListMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = InsuranceCheckListMasterLive
        exclude = ["branch"]

class InsuranceCheckListMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = InsuranceCheckListMasterTemp
        fields = "__all__"


class InsuranceCheckListMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceCheckListMasterTemp
        fields = "__all__"

class InsuranceCheckListMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceCheckListMasterLive
        fields = "__all__"



class IPDInsuranceChecklistChildLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDInsuranceChecklistChildLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class IPDInsuranceChecklistChildExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = IPDInsuranceChecklistChildLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class IPDInsuranceChecklistChildTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDInsuranceChecklistChildTemp
        fields = "__all__"
        
class IPDInsuranceChecklistChildLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = IPDInsuranceChecklistChildLive
        exclude = ["branch"]

class IPDInsuranceChecklistChildTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = IPDInsuranceChecklistChildTemp
        fields = "__all__"


class IPDInsuranceChecklistChildTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDInsuranceChecklistChildTemp
        fields = "__all__"

class IPDInsuranceChecklistChildLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = IPDInsuranceChecklistChildLive
        fields = "__all__"



class InsuranceChecklistChildLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceChecklistChildLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class InsuranceChecklistChildExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsuranceChecklistChildLive  # Replace with your model
        fields = '__all__'  # Default: all fields

    def __init__(self, *args, **kwargs):
        # Get the dynamic fields argument from context
        fields = kwargs.get('context', {}).get('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            # Filter the fields based on the `fields` parameter
            allowed = set(fields)
            existing = set(self.fields.keys())
            # Remove fields that are not in the `allowed` set
            for field_name in existing - allowed:
                self.fields.pop(field_name)


class InsuranceChecklistChildTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceChecklistChildTemp
        fields = "__all__"
        
class InsuranceChecklistChildLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = InsuranceChecklistChildLive
        exclude = ["branch"]

class InsuranceChecklistChildTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = InsuranceChecklistChildTemp
        fields = "__all__"


class InsuranceChecklistChildTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceChecklistChildTemp
        fields = "__all__"

class InsuranceChecklistChildLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = InsuranceChecklistChildLive
        fields = "__all__"


class InsuranceMailTemplateSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsuranceMailTemplate
        fields = "__all__"





