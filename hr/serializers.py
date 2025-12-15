from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer


class HRShiftMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = HRShiftMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class HRShiftMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = HRShiftMasterLive  # Replace with your model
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


class HRShiftMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = HRShiftMasterTemp
        fields = "__all__"
        
class HRShiftMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = HRShiftMasterLive
        exclude = ["branch"]

class HRShiftMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = HRShiftMasterTemp
        fields = "__all__"


class HRShiftMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = HRShiftMasterTemp
        fields = "__all__"

class HRShiftMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = HRShiftMasterLive
        fields = "__all__"



class LeaveMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class LeaveMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeaveMasterLive  # Replace with your model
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


class LeaveMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveMasterTemp
        fields = "__all__"
        
class LeaveMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = LeaveMasterLive
        exclude = ["branch"]

class LeaveMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = LeaveMasterTemp
        fields = "__all__"


class LeaveMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveMasterTemp
        fields = "__all__"

class LeaveMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveMasterLive
        fields = "__all__"


from master.serializers import *

class TrainingEvaluationLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = TrainingEvaluationLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["dept_id"] = str(instance.dept_id) if  instance.dept_id else None

        return rep


class TrainingEvaluationExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingEvaluationLive  # Replace with your model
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


class TrainingEvaluationTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = TrainingEvaluationTemp
        fields = "__all__"
        
class TrainingEvaluationLiveSerializerView(serializers.ModelSerializer):

    dept_id = serializers.StringRelatedField()

    class Meta:
        model = TrainingEvaluationLive
        exclude = ["branch"]

class TrainingEvaluationTempSerializerView(serializers.ModelSerializer):

    dept_id = serializers.StringRelatedField()

    class Meta:
        model = TrainingEvaluationTemp
        fields = "__all__"


class TrainingEvaluationTempPASerializer(serializers.ModelSerializer):
    dept_id = DepartmentMasterLiveSerializer()

    class Meta:
        model = TrainingEvaluationTemp
        fields = "__all__"

class TrainingEvaluationLiveViewSerializer(serializers.ModelSerializer):
    dept_id = DepartmentMasterLiveSerializer()

    class Meta:
        model = TrainingEvaluationLive
        fields = "__all__"


from master.serializers import *
from hr.serializers import *

class EmployeeDetailLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeDetailLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["department_id"] = str(instance.department_id) if  instance.department_id else None
        rep["shift_id"] = str(instance.shift_id) if  instance.shift_id else None
        rep["gender"] = str(instance.gender) if  instance.gender else None

        return rep


class EmployeeDetailExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeDetailLive  # Replace with your model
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


class EmployeeDetailTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeDetailTemp
        fields = "__all__"
        
class EmployeeDetailLiveSerializerView(serializers.ModelSerializer):

    department_id = serializers.StringRelatedField()
    shift_id = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()

    class Meta:
        model = EmployeeDetailLive
        exclude = ["branch"]

class EmployeeDetailTempSerializerView(serializers.ModelSerializer):

    department_id = serializers.StringRelatedField()
    shift_id = serializers.StringRelatedField()
    gender = serializers.StringRelatedField()

    class Meta:
        model = EmployeeDetailTemp
        fields = "__all__"


class EmployeeDetailTempPASerializer(serializers.ModelSerializer):
    department_id = DepartmentMasterLiveSerializer()
    shift_id = HRShiftMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()

    class Meta:
        model = EmployeeDetailTemp
        fields = "__all__"

class EmployeeDetailLiveViewSerializer(serializers.ModelSerializer):
    department_id = DepartmentMasterLiveSerializer()
    shift_id = HRShiftMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()

    class Meta:
        model = EmployeeDetailLive
        fields = "__all__"


from hr.serializers import *

class EmployeeAttendanceLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeAttendanceLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["emp_id"] = str(instance.emp_id) if  instance.emp_id else None

        return rep


class EmployeeAttendanceExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeAttendanceLive  # Replace with your model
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


class EmployeeAttendanceTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeAttendanceTemp
        fields = "__all__"
        
class EmployeeAttendanceLiveSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeAttendanceLive
        exclude = ["branch"]

class EmployeeAttendanceTempSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeAttendanceTemp
        fields = "__all__"


class EmployeeAttendanceTempPASerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeeAttendanceTemp
        fields = "__all__"

class EmployeeAttendanceLiveViewSerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeeAttendanceLive
        fields = "__all__"


from hr.serializers import *

class EmployeeBankDetailLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeBankDetailLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["employee_id"] = str(instance.employee_id) if  instance.employee_id else None

        return rep


class EmployeeBankDetailExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeBankDetailLive  # Replace with your model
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


class EmployeeBankDetailTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeBankDetailTemp
        fields = "__all__"
        
class EmployeeBankDetailLiveSerializerView(serializers.ModelSerializer):

    employee_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeBankDetailLive
        exclude = ["branch"]

class EmployeeBankDetailTempSerializerView(serializers.ModelSerializer):

    employee_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeBankDetailTemp
        fields = "__all__"


class EmployeeBankDetailTempPASerializer(serializers.ModelSerializer):
    employee_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeeBankDetailTemp
        fields = "__all__"

class EmployeeBankDetailLiveViewSerializer(serializers.ModelSerializer):
    employee_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeeBankDetailLive
        fields = "__all__"


from hr.serializers import *
from master.serializers import *

class EmployeeLeavesLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeLeavesLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["leave_type"] = str(instance.leave_type) if  instance.leave_type else None
        rep["emp_id"] = str(instance.emp_id) if  instance.emp_id else None
        rep["dept_id"] = str(instance.dept_id) if  instance.dept_id else None

        return rep


class EmployeeLeavesExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeLeavesLive  # Replace with your model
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


class EmployeeLeavesTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeLeavesTemp
        fields = "__all__"
        
class EmployeeLeavesLiveSerializerView(serializers.ModelSerializer):

    leave_type = serializers.StringRelatedField()
    emp_id = serializers.StringRelatedField()
    dept_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeLeavesLive
        exclude = ["branch"]

class EmployeeLeavesTempSerializerView(serializers.ModelSerializer):

    leave_type = serializers.StringRelatedField()
    emp_id = serializers.StringRelatedField()
    dept_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeLeavesTemp
        fields = "__all__"


class EmployeeLeavesTempPASerializer(serializers.ModelSerializer):
    leave_type = LeaveMasterLiveSerializer()
    emp_id = EmployeeDetailLiveSerializer()
    dept_id = DepartmentMasterLiveSerializer()

    class Meta:
        model = EmployeeLeavesTemp
        fields = "__all__"

class EmployeeLeavesLiveViewSerializer(serializers.ModelSerializer):
    leave_type = LeaveMasterLiveSerializer()
    emp_id = EmployeeDetailLiveSerializer()
    dept_id = DepartmentMasterLiveSerializer()

    class Meta:
        model = EmployeeLeavesLive
        fields = "__all__"


from hr.serializers import *
from master.serializers import *

class EmployeePaymentDetailLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeePaymentDetailLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["emp_id"] = str(instance.emp_id) if  instance.emp_id else None
        rep["dept_id"] = str(instance.dept_id) if  instance.dept_id else None

        return rep


class EmployeePaymentDetailExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeePaymentDetailLive  # Replace with your model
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


class EmployeePaymentDetailTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeePaymentDetailTemp
        fields = "__all__"
        
class EmployeePaymentDetailLiveSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()
    dept_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeePaymentDetailLive
        exclude = ["branch"]

class EmployeePaymentDetailTempSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()
    dept_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeePaymentDetailTemp
        fields = "__all__"


class EmployeePaymentDetailTempPASerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()
    dept_id = DepartmentMasterLiveSerializer()

    class Meta:
        model = EmployeePaymentDetailTemp
        fields = "__all__"

class EmployeePaymentDetailLiveViewSerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()
    dept_id = ()

    class Meta:
        model = EmployeePaymentDetailLive
        fields = "__all__"


from hr.serializers import *

class EmployeePermissionLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeePermissionLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["emp_id"] = str(instance.emp_id) if  instance.emp_id else None

        return rep


class EmployeePermissionExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeePermissionLive  # Replace with your model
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


class EmployeePermissionTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeePermissionTemp
        fields = "__all__"
        
class EmployeePermissionLiveSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeePermissionLive
        exclude = ["branch"]

class EmployeePermissionTempSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeePermissionTemp
        fields = "__all__"


class EmployeePermissionTempPASerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeePermissionTemp
        fields = "__all__"

class EmployeePermissionLiveViewSerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeePermissionLive
        fields = "__all__"


from master.serializers import *
from hr.serializers import *

class EmployeeSalaryStructureLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeSalaryStructureLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["dept_id"] = str(instance.dept_id) if  instance.dept_id else None
        rep["emp_id"] = str(instance.emp_id) if  instance.emp_id else None

        return rep


class EmployeeSalaryStructureExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeSalaryStructureLive  # Replace with your model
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


class EmployeeSalaryStructureTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeSalaryStructureTemp
        fields = "__all__"
        
class EmployeeSalaryStructureLiveSerializerView(serializers.ModelSerializer):

    dept_id = serializers.StringRelatedField()
    emp_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeSalaryStructureLive
        exclude = ["branch"]

class EmployeeSalaryStructureTempSerializerView(serializers.ModelSerializer):

    dept_id = serializers.StringRelatedField()
    emp_id = serializers.StringRelatedField()

    class Meta:
        model = EmployeeSalaryStructureTemp
        fields = "__all__"


class EmployeeSalaryStructureTempPASerializer(serializers.ModelSerializer):
    dept_id = DepartmentMasterLiveSerializer()
    emp_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeeSalaryStructureTemp
        fields = "__all__"

class EmployeeSalaryStructureLiveViewSerializer(serializers.ModelSerializer):
    dept_id = DepartmentMasterLiveSerializer()
    emp_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = EmployeeSalaryStructureLive
        fields = "__all__"


from hr.serializers import *
from master.serializers import *

class ShiftAssignLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShiftAssignLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["emp_id"] = str(instance.emp_id) if  instance.emp_id else None
        rep["dept_id"] = str(instance.dept_id) if  instance.dept_id else None
        rep["shift_id"] = str(instance.shift_id) if  instance.shift_id else None

        return rep


class ShiftAssignExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = ShiftAssignLive  # Replace with your model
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


class ShiftAssignTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShiftAssignTemp
        fields = "__all__"
        
class ShiftAssignLiveSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()
    dept_id = serializers.StringRelatedField()
    shift_id = serializers.StringRelatedField()

    class Meta:
        model = ShiftAssignLive
        exclude = ["branch"]

class ShiftAssignTempSerializerView(serializers.ModelSerializer):

    emp_id = serializers.StringRelatedField()
    dept_id = serializers.StringRelatedField()
    shift_id = serializers.StringRelatedField()

    class Meta:
        model = ShiftAssignTemp
        fields = "__all__"


class ShiftAssignTempPASerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()
    dept_id = DepartmentMasterLiveSerializer()
    shift_id = HRShiftMasterLiveSerializer()

    class Meta:
        model = ShiftAssignTemp
        fields = "__all__"

class ShiftAssignLiveViewSerializer(serializers.ModelSerializer):
    emp_id = EmployeeDetailLiveSerializer()
    dept_id = DepartmentMasterLiveSerializer()
    shift_id = HRShiftMasterLiveSerializer()

    class Meta:
        model = ShiftAssignLive
        fields = "__all__"


from hr.serializers import *

class UploadDocumentLiveSerializer(serializers.ModelSerializer):
    uploaded_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = UploadDocumentLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep["employee_id"] = str(instance.employee_id) if  instance.employee_id else None

        return rep


class UploadDocumentExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadDocumentLive  # Replace with your model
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


class UploadDocumentTempSerializer(serializers.ModelSerializer):
    uploaded_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    class Meta:
        model = UploadDocumentTemp
        fields = "__all__"
        
class UploadDocumentLiveSerializerView(serializers.ModelSerializer):
    uploaded_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    employee_id = serializers.StringRelatedField()

    class Meta:
        model = UploadDocumentLive
        exclude = ["branch"]

class UploadDocumentTempSerializerView(serializers.ModelSerializer):
    uploaded_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')

    employee_id = serializers.StringRelatedField()

    class Meta:
        model = UploadDocumentTemp
        fields = "__all__"


class UploadDocumentTempPASerializer(serializers.ModelSerializer):
    uploaded_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    employee_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = UploadDocumentTemp
        fields = "__all__"

class UploadDocumentLiveViewSerializer(serializers.ModelSerializer):
    uploaded_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    employee_id = EmployeeDetailLiveSerializer()

    class Meta:
        model = UploadDocumentLive
        fields = "__all__"



class FileTitleMasterLiveSerializer(serializers.ModelSerializer):

    class Meta:
        model = FileTitleMasterLive
        fields = "__all__"

    def to_representation(self, instance):
        rep = super().to_representation(instance)

        return rep


class FileTitleMasterExportLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = FileTitleMasterLive  # Replace with your model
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


class FileTitleMasterTempSerializer(serializers.ModelSerializer):

    class Meta:
        model = FileTitleMasterTemp
        fields = "__all__"
        
class FileTitleMasterLiveSerializerView(serializers.ModelSerializer):


    class Meta:
        model = FileTitleMasterLive
        exclude = ["branch"]

class FileTitleMasterTempSerializerView(serializers.ModelSerializer):


    class Meta:
        model = FileTitleMasterTemp
        fields = "__all__"


class FileTitleMasterTempPASerializer(serializers.ModelSerializer):

    class Meta:
        model = FileTitleMasterTemp
        fields = "__all__"

class FileTitleMasterLiveViewSerializer(serializers.ModelSerializer):

    class Meta:
        model = FileTitleMasterLive
        fields = "__all__"

