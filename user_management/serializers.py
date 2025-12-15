from rest_framework import serializers
from .models import *

class RoleSerializer(serializers.ModelSerializer):
    # created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # update_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = Role
        exclude=['permissions']
        
class RoleGETSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields=['permissions']

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = "__all__"

class BranchSerializer(serializers.ModelSerializer):
    company=CompanySerializer()
    class Meta:
        model = Branch
        fields = "__all__"

class UserSerializer(serializers.ModelSerializer):
    roles = serializers.StringRelatedField()
    branch = BranchSerializer()
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = User
        fields = "__all__"

# chandru

class UserSerializer1(serializers.ModelSerializer):
    # roles = serializers.StringRelatedField()
    # # branch = BranchSerializer()
    # created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    # updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = User
        fields = "__all__"

        
class FunctionSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    update_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    class Meta:
        model = Function
        fields = "__all__"

class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Function
        fields = ["function_name"]

class LabTypeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTypeCreate
        fields = ['id', 'name', 'description']

class TestCreateSerializer(serializers.ModelSerializer):
    lab_type = serializers.CharField(source='lab_type.name', read_only=True)
    lab_type_id = serializers.PrimaryKeyRelatedField(
        queryset=LabTypeCreate.objects.all(),
        source='lab_type',
        write_only=True
    )

    class Meta:
        model = TestCreate
        fields = ['id', 'name', 'description', 'reference_range','price', 'lab_type', 'lab_type_id']
        
        
        

class LabTypeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTypeCreate
        fields = "__all__"

class LabTypeCreateAPISerializer(serializers.ModelSerializer):
    class Meta:
        model = LabTypeCreate
        fields = "__all__"

class TestCreateSerializer(serializers.ModelSerializer):
    lab_type = serializers.StringRelatedField()

    class Meta:
        model = TestCreate
        fields = "__all__"


class TestCreateAPISerializer(serializers.ModelSerializer):

    class Meta:
        model = TestCreate
        fields = "__all__"


#=====================================================================================================



from rest_framework import serializers
from .models import User

class UserBranchUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["branch"]
