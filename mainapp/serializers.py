from rest_framework import serializers
from .models import *
from user_management.serializers import *

#  ms setup serializer
class MSSerializer(serializers.Serializer):
    ms_id = serializers.CharField(max_length=100)
    ms_payload = serializers.JSONField(initial=dict)

class ModelRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModelRegistration
        fields = "__all__"

class AuthorizeRequestSerializer(serializers.ModelSerializer):
    table_name=ModelRegistrationSerializer()
    sender_user=UserSerializer()
    approval_user=UserSerializer()
    next_approval_user=UserSerializer()
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S")
    class Meta:
        model = AuthorizeRequest
        fields = "__all__"

class GenericReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = GenericReport
        fields = '__all__'
   
class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "first_name", "last_name"]
   
   
class AuditLogSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField()
    created_by = serializers.SerializerMethodField()
    updated_by = serializers.SerializerMethodField()

    class Meta:
        model = AuditLog
        fields = "__all__"

    def get_user(self, obj):
        if obj.user:
            return obj.user.first_name or obj.user.email or str(obj.user.id)
        return ""

    def get_created_by(self, obj):
        if obj.created_by:
            return obj.created_by.first_name or obj.created_by.email or str(obj.created_by.id)
        return ""

    def get_updated_by(self, obj):
        if obj.updated_by:
            return obj.updated_by.first_name or obj.updated_by.email or str(obj.updated_by.id)
        return ""

   
# class AuditLogSerializer(serializers.ModelSerializer):
#     user = serializers.CharField(source='user.username', read_only=True)
#     created_by = serializers.CharField(source='created_by.username', read_only=True)
#     updated_by = serializers.CharField(source='updated_by.username', read_only=True)

#     class Meta:
#         model = AuditLog
#         fields = "__all__"

        
# class AuditLogSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = AuditLog
#         fields = "__all__"
        