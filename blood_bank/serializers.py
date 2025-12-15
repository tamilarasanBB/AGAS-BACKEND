from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class BloodComponentsDaysChoicesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodComponentsDaysChoicesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BloodComponentsDaysChoicesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodComponentsDaysChoicesLive  # Replace with your model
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


class BloodComponentsDaysChoicesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodComponentsDaysChoicesTemp
        fields = "__all__"
        
class BloodComponentsDaysChoicesLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = BloodComponentsDaysChoicesLive
        exclude = ["branch"]

class BloodComponentsDaysChoicesTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = BloodComponentsDaysChoicesTemp
        fields = "__all__"


class BloodComponentsDaysChoicesTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodComponentsDaysChoicesTemp
        fields = "__all__"

class BloodComponentsDaysChoicesLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodComponentsDaysChoicesLive
        fields = "__all__"



class DonorTypeMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorTypeMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class DonorTypeMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorTypeMasterLive  # Replace with your model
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


class DonorTypeMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorTypeMasterTemp
        fields = "__all__"
        
class DonorTypeMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = DonorTypeMasterLive
        exclude = ["branch"]

class DonorTypeMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = DonorTypeMasterTemp
        fields = "__all__"


class DonorTypeMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorTypeMasterTemp
        fields = "__all__"

class DonorTypeMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorTypeMasterLive
        fields = "__all__"


from master.serializers import *

class BloodComponentLiveSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodComponentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None

        return rep


class BloodComponentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodComponentLive  # Replace with your model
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


class BloodComponentTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodComponentTemp
        fields = "__all__"
        
class BloodComponentLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    blood_group = serializers.StringRelatedField()

    class Meta:
        model = BloodComponentLive
        exclude = ["branch"]

class BloodComponentTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    blood_group = serializers.StringRelatedField()

    class Meta:
        model = BloodComponentTemp
        fields = "__all__"


class BloodComponentTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = BloodComponentTemp
        fields = "__all__"

class BloodComponentLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = BloodComponentLive
        fields = "__all__"


from blood_bank.serializers import *

class BloodComponentsMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodComponentsMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["year"] = str(instance.year) if  instance.year else None

        return rep


class BloodComponentsMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodComponentsMasterLive  # Replace with your model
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


class BloodComponentsMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodComponentsMasterTemp
        fields = "__all__"
        
class BloodComponentsMasterLiveSerializerView(serializers.ModelSerializer):

    year = serializers.StringRelatedField()

    class Meta:
        model = BloodComponentsMasterLive
        exclude = ["branch"]

class BloodComponentsMasterTempSerializerView(serializers.ModelSerializer):

    year = serializers.StringRelatedField()

    class Meta:
        model = BloodComponentsMasterTemp
        fields = "__all__"


class BloodComponentsMasterTempPASerializer(serializers.ModelSerializer):
    year = BloodComponentsDaysChoicesLiveSerializer()

    class Meta:
        model = BloodComponentsMasterTemp
        fields = "__all__"

class BloodComponentsMasterLiveViewSerializer(serializers.ModelSerializer):
    year = BloodComponentsDaysChoicesLiveSerializer()

    class Meta:
        model = BloodComponentsMasterLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class ComponentSeparationParentLiveSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ComponentSeparationParentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["component_id"] = str(instance.component_id) if  instance.component_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None

        return rep


class ComponentSeparationParentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentSeparationParentLive  # Replace with your model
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


class ComponentSeparationParentTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ComponentSeparationParentTemp
        fields = "__all__"
        
class ComponentSeparationParentLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    component_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = ComponentSeparationParentLive
        exclude = ["branch"]

class ComponentSeparationParentTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    component_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = ComponentSeparationParentTemp
        fields = "__all__"


class ComponentSeparationParentTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    component_id = BloodComponentLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = ComponentSeparationParentTemp
        fields = "__all__"

class ComponentSeparationParentLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    component_id = BloodComponentLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = ComponentSeparationParentLive
        fields = "__all__"


from blood_bank.serializers import *

class ComponentSeparationChildLiveSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ComponentSeparationChildLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class ComponentSeparationChildExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentSeparationChildLive  # Replace with your model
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


class ComponentSeparationChildTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ComponentSeparationChildTemp
        fields = "__all__"
        
class ComponentSeparationChildLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ComponentSeparationChildLive
        exclude = ["branch"]

class ComponentSeparationChildTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ComponentSeparationChildTemp
        fields = "__all__"


class ComponentSeparationChildTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ComponentSeparationChildTemp
        fields = "__all__"

class ComponentSeparationChildLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ComponentSeparationChildLive
        fields = "__all__"


from master.serializers import *
from blood_bank.serializers import *

class ComponentTempLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ComponentTempLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class ComponentTempExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentTempLive  # Replace with your model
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


class ComponentTempTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ComponentTempTemp
        fields = "__all__"
        
class ComponentTempLiveSerializerView(serializers.ModelSerializer):

    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ComponentTempLive
        exclude = ["branch"]

class ComponentTempTempSerializerView(serializers.ModelSerializer):

    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ComponentTempTemp
        fields = "__all__"


class ComponentTempTempPASerializer(serializers.ModelSerializer):
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ComponentTempTemp
        fields = "__all__"

class ComponentTempLiveViewSerializer(serializers.ModelSerializer):
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ComponentTempLive
        fields = "__all__"


from master.serializers import *

class DonorRegistrationsLiveSerializer(serializers.ModelSerializer):
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DonorRegistrationsLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["title"] = str(instance.title) if  instance.title else None
        rep["gender"] = str(instance.gender) if  instance.gender else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["referred_by"] = str(instance.referred_by) if  instance.referred_by else None
        rep["city"] = str(instance.city) if  instance.city else None
        rep["state"] = str(instance.state) if  instance.state else None
        rep["country"] = str(instance.country) if  instance.country else None

        return rep


class DonorRegistrationsExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorRegistrationsLive  # Replace with your model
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


class DonorRegistrationsTempSerializer(serializers.ModelSerializer):
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = DonorRegistrationsTemp
        fields = "__all__"
        
class DonorRegistrationsLiveSerializerView(serializers.ModelSerializer):
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    title = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    referred_by = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()
    country = serializers.StringRelatedField()

    class Meta:
        model = DonorRegistrationsLive
        exclude = ["branch"]

class DonorRegistrationsTempSerializerView(serializers.ModelSerializer):
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    title = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    referred_by = serializers.StringRelatedField()
    city = serializers.StringRelatedField()
    state = serializers.StringRelatedField()
    country = serializers.StringRelatedField()

    class Meta:
        model = DonorRegistrationsTemp
        fields = "__all__"


class DonorRegistrationsTempPASerializer(serializers.ModelSerializer):
    title = TitleMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    blood_group = BloodMasterLiveSerializer()
    referred_by = DoctorTableLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    country = CountryMasterLiveSerializer()

    class Meta:
        model = DonorRegistrationsTemp
        fields = "__all__"

class DonorRegistrationsLiveViewSerializer(serializers.ModelSerializer):
    title = TitleMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()
    # registration_date_and_time = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    blood_group = BloodMasterLiveSerializer()
    referred_by = DoctorTableLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    country = CountryMasterLiveSerializer()

    class Meta:
        model = DonorRegistrationsLive
        fields = "__all__"


from blood_bank.serializers import *

class DonorVisitLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorVisitLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["donor_id"] = str(instance.donor_id) if  instance.donor_id else None
        rep["donor_type"] = str(instance.donor_type) if  instance.donor_type else None

        return rep


class DonorVisitExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorVisitLive  # Replace with your model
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


class DonorVisitTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorVisitTemp
        fields = "__all__"
        
class DonorVisitLiveSerializerView(serializers.ModelSerializer):

    donor_id = serializers.StringRelatedField()
    donor_type = serializers.StringRelatedField()

    class Meta:
        model = DonorVisitLive
        exclude = ["branch"]

class DonorVisitTempSerializerView(serializers.ModelSerializer):

    donor_id = serializers.StringRelatedField()
    donor_type = serializers.StringRelatedField()

    class Meta:
        model = DonorVisitTemp
        fields = "__all__"


class DonorVisitTempPASerializer(serializers.ModelSerializer):
    donor_id = DonorRegistrationsLiveSerializer()
    donor_type = DonorTypeMasterLiveSerializer()

    class Meta:
        model = DonorVisitTemp
        fields = "__all__"

class DonorVisitLiveViewSerializer(serializers.ModelSerializer):
    donor_id = DonorRegistrationsLiveSerializer()
    donor_type = DonorTypeMasterLiveSerializer()

    class Meta:
        model = DonorVisitLive
        fields = "__all__"


from registration.serializers import *
from master.serializers import *
from blood_bank.serializers import *

class ExternalBloodRequestLiveSerializer(serializers.ModelSerializer):
    request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ExternalBloodRequestLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None
        rep["doctor_in_charge"] = str(instance.doctor_in_charge) if  instance.doctor_in_charge else None

        return rep


class ExternalBloodRequestExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExternalBloodRequestLive  # Replace with your model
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


class ExternalBloodRequestTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ExternalBloodRequestTemp
        fields = "__all__"
        
class ExternalBloodRequestLiveSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()
    doctor_in_charge = serializers.StringRelatedField()

    class Meta:
        model = ExternalBloodRequestLive
        exclude = ["branch"]

class ExternalBloodRequestTempSerializerView(serializers.ModelSerializer):

    uhid = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()
    doctor_in_charge = serializers.StringRelatedField()

    class Meta:
        model = ExternalBloodRequestTemp
        fields = "__all__"


class ExternalBloodRequestTempPASerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()
    doctor_in_charge = DoctorTableLiveSerializer()

    class Meta:
        model = ExternalBloodRequestTemp
        fields = "__all__"

class ExternalBloodRequestLiveViewSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()
    doctor_in_charge = DoctorTableLiveSerializer()

    class Meta:
        model = ExternalBloodRequestLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class BloodDiscardLiveSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodDiscardLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["donor_visit_id"] = str(instance.donor_visit_id) if  instance.donor_visit_id else None
        rep["donor_id"] = str(instance.donor_id) if  instance.donor_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class BloodDiscardExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodDiscardLive  # Replace with your model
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


class BloodDiscardTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodDiscardTemp
        fields = "__all__"
        
class BloodDiscardLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = BloodDiscardLive
        exclude = ["branch"]

class BloodDiscardTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = BloodDiscardTemp
        fields = "__all__"


class BloodDiscardTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = BloodDiscardTemp
        fields = "__all__"

class BloodDiscardLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = BloodDiscardLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class BloodStockLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodStockLive
        fields = "__all__"
        read_only_fields = ['datetime'] 

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["donor_visit_id"] = str(instance.donor_visit_id) if  instance.donor_visit_id else None
        rep["donor_id"] = str(instance.donor_id) if  instance.donor_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None

        return rep


class BloodStockExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodStockLive  # Replace with your model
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


class BloodStockTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodStockTemp
        fields = "__all__"
        
class BloodStockLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = BloodStockLive
        exclude = ["branch"]

class BloodStockTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = BloodStockTemp
        fields = "__all__"


class BloodStockTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = BloodStockTemp
        fields = "__all__"

class BloodStockLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = BloodStockLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class CollectBloodEntryLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = CollectBloodEntryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["donor_visit_id"] = str(instance.donor_visit_id) if  instance.donor_visit_id else None
        rep["donor_id"] = str(instance.donor_id) if  instance.donor_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None

        return rep


class CollectBloodEntryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollectBloodEntryLive  # Replace with your model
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


class CollectBloodEntryTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = CollectBloodEntryTemp
        fields = "__all__"
        
class CollectBloodEntryLiveSerializerView(serializers.ModelSerializer):

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = CollectBloodEntryLive
        exclude = ["branch"]

class CollectBloodEntryTempSerializerView(serializers.ModelSerializer):

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = CollectBloodEntryTemp
        fields = "__all__"


class CollectBloodEntryTempPASerializer(serializers.ModelSerializer):
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = CollectBloodEntryTemp
        fields = "__all__"

class CollectBloodEntryLiveViewSerializer(serializers.ModelSerializer):
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = CollectBloodEntryLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class CollectPlateletEntryLiveSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = CollectPlateletEntryLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["donor_visit_id"] = str(instance.donor_visit_id) if  instance.donor_visit_id else None
        rep["donor_id"] = str(instance.donor_id) if  instance.donor_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None

        return rep


class CollectPlateletEntryExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollectPlateletEntryLive  # Replace with your model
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


class CollectPlateletEntryTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = CollectPlateletEntryTemp
        fields = "__all__"
        
class CollectPlateletEntryLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = CollectPlateletEntryLive
        exclude = ["branch"]

class CollectPlateletEntryTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()

    class Meta:
        model = CollectPlateletEntryTemp
        fields = "__all__"


class CollectPlateletEntryTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = CollectPlateletEntryTemp
        fields = "__all__"

class CollectPlateletEntryLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()

    class Meta:
        model = CollectPlateletEntryLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class ComponentsStockLiveSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ComponentsStockLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["donor_visit_id"] = str(instance.donor_visit_id) if  instance.donor_visit_id else None
        rep["donor_id"] = str(instance.donor_id) if  instance.donor_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class ComponentsStockExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ComponentsStockLive  # Replace with your model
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


class ComponentsStockTempSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ComponentsStockTemp
        fields = "__all__"
        
class ComponentsStockLiveSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ComponentsStockLive
        exclude = ["branch"]

class ComponentsStockTempSerializerView(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ComponentsStockTemp
        fields = "__all__"


class ComponentsStockTempPASerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ComponentsStockTemp
        fields = "__all__"

class ComponentsStockLiveViewSerializer(serializers.ModelSerializer):
    datetime = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ComponentsStockLive
        fields = "__all__"


from blood_bank.serializers import *

class DonorResultDetailLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorResultDetailLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["donor_visit_id"] = str(instance.donor_visit_id) if  instance.donor_visit_id else None
        rep["donor_id"] = str(instance.donor_id) if  instance.donor_id else None

        return rep


class DonorResultDetailExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonorResultDetailLive  # Replace with your model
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


class DonorResultDetailTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = DonorResultDetailTemp
        fields = "__all__"
        
class DonorResultDetailLiveSerializerView(serializers.ModelSerializer):

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()

    class Meta:
        model = DonorResultDetailLive
        exclude = ["branch"]

class DonorResultDetailTempSerializerView(serializers.ModelSerializer):

    donor_visit_id = serializers.StringRelatedField()
    donor_id = serializers.StringRelatedField()

    class Meta:
        model = DonorResultDetailTemp
        fields = "__all__"


class DonorResultDetailTempPASerializer(serializers.ModelSerializer):
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()

    class Meta:
        model = DonorResultDetailTemp
        fields = "__all__"

class DonorResultDetailLiveViewSerializer(serializers.ModelSerializer):
    donor_visit_id = DonorVisitLiveSerializer()
    donor_id = DonorRegistrationsLiveSerializer()

    class Meta:
        model = DonorResultDetailLive
        fields = "__all__"


from registration.serializers import *
from in_patient.serializers import *
from master.serializers import *
from blood_bank.serializers import *

class BloodRequestWardLiveSerializer(serializers.ModelSerializer):
    request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodRequestWardLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["uhid"] = str(instance.uhid) if  instance.uhid else None
        rep["admission_id"] = str(instance.admission_id) if  instance.admission_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class BloodRequestWardExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodRequestWardLive  # Replace with your model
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


class BloodRequestWardTempSerializer(serializers.ModelSerializer):
    request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodRequestWardTemp
        fields = "__all__"
        
class BloodRequestWardLiveSerializerView(serializers.ModelSerializer):
    request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = BloodRequestWardLive
        exclude = ["branch"]

class BloodRequestWardTempSerializerView(serializers.ModelSerializer):
    request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    uhid = serializers.StringRelatedField()
    admission_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = BloodRequestWardTemp
        fields = "__all__"


class BloodRequestWardTempPASerializer(serializers.ModelSerializer):
    request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = BloodRequestWardTemp
        fields = "__all__"

class BloodRequestWardLiveViewSerializer(serializers.ModelSerializer):
    request_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    uhid = PatientsRegistrationsAllInOneLiveSerializer()
    admission_id = AdmissionInfosLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = BloodRequestWardLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class ExternalBloodIssueLiveSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ExternalBloodIssueLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["request_id"] = str(instance.request_id) if  instance.request_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class ExternalBloodIssueExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExternalBloodIssueLive  # Replace with your model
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


class ExternalBloodIssueTempSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = ExternalBloodIssueTemp
        fields = "__all__"
        
class ExternalBloodIssueLiveSerializerView(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    request_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ExternalBloodIssueLive
        exclude = ["branch"]

class ExternalBloodIssueTempSerializerView(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    request_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = ExternalBloodIssueTemp
        fields = "__all__"


class ExternalBloodIssueTempPASerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    request_id = ExternalBloodRequestLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ExternalBloodIssueTemp
        fields = "__all__"

class ExternalBloodIssueLiveViewSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    request_id = ExternalBloodRequestLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = ExternalBloodIssueLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class BloodIssueMainLiveSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodIssueMainLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["enter_request_id"] = str(instance.enter_request_id) if  instance.enter_request_id else None
        rep["inter_request_id"] = str(instance.inter_request_id) if  instance.inter_request_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class BloodIssueMainExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodIssueMainLive  # Replace with your model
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


class BloodIssueMainTempSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = BloodIssueMainTemp
        fields = "__all__"
        
class BloodIssueMainLiveSerializerView(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    enter_request_id = serializers.StringRelatedField()
    inter_request_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = BloodIssueMainLive
        exclude = ["branch"]

class BloodIssueMainTempSerializerView(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    enter_request_id = serializers.StringRelatedField()
    inter_request_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = BloodIssueMainTemp
        fields = "__all__"


class BloodIssueMainTempPASerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    enter_request_id = ExternalBloodRequestLiveSerializer()
    inter_request_id = BloodRequestWardLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = BloodIssueMainTemp
        fields = "__all__"

class BloodIssueMainLiveViewSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    enter_request_id = ExternalBloodRequestLiveSerializer()
    inter_request_id = BloodRequestWardLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = BloodIssueMainLive
        fields = "__all__"


from blood_bank.serializers import *
from master.serializers import *

class InternalBloodIssueLiveSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InternalBloodIssueLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["request_id"] = str(instance.request_id) if  instance.request_id else None
        rep["blood_group"] = str(instance.blood_group) if  instance.blood_group else None
        rep["blood_components"] = str(instance.blood_components) if  instance.blood_components else None

        return rep


class InternalBloodIssueExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = InternalBloodIssueLive  # Replace with your model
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


class InternalBloodIssueTempSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = InternalBloodIssueTemp
        fields = "__all__"
        
class InternalBloodIssueLiveSerializerView(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    request_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = InternalBloodIssueLive
        exclude = ["branch"]

class InternalBloodIssueTempSerializerView(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    request_id = serializers.StringRelatedField()
    blood_group = serializers.StringRelatedField()
    blood_components = serializers.StringRelatedField()

    class Meta:
        model = InternalBloodIssueTemp
        fields = "__all__"


class InternalBloodIssueTempPASerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    request_id = BloodRequestWardLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = InternalBloodIssueTemp
        fields = "__all__"

class InternalBloodIssueLiveViewSerializer(serializers.ModelSerializer):
    issue_date = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    request_id = BloodRequestWardLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    blood_components = BloodComponentsMasterLiveSerializer()

    class Meta:
        model = InternalBloodIssueLive
        fields = "__all__"



class BloodServiceMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodServiceMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class BloodServiceMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodServiceMasterLive  # Replace with your model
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


class BloodServiceMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodServiceMasterTemp
        fields = "__all__"
        
class BloodServiceMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = BloodServiceMasterLive
        exclude = ["branch"]

class BloodServiceMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = BloodServiceMasterTemp
        fields = "__all__"


class BloodServiceMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodServiceMasterTemp
        fields = "__all__"

class BloodServiceMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = BloodServiceMasterLive
        fields = "__all__"

