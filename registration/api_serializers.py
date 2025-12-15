from rest_framework import serializers
# from .models import PatientsRegistrationsAllInOneLive
# from .models import PatientProfileLive 
from .models import *
from .serializers import *

class PatientsLiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientsRegistrationsAllInOneLive
        # fields = '__all__'
        # exclude=['uhid','patient_profile','registration_date_and_time','father_or_husband_name','mother_name','aadhar_card','pan_card','next_of_kin','nationality','email','staff_member','allow_photo_at_nursing_station','in_cash','is_senior_citizen','billing_group','nhif_ins_cor_id','card_number','valid_upto','sum_insured_amount','ins_doc_upload','ins_id_upload','is_inactive','appointment_id','update_status','patient_phone','next_of_kin_phone','email_otp_verification_status','otp_created_at','email_otp']
        fields = [
            'first_name', 'middle_name', 'last_name', 'age', 'dob', 'gender','title','patient_id','is_inactive',
            'patient_profile', 'blood_group', 'marital_status',
            'father_or_husband_name', 'mother_name', 'address',
            'referred_by', 'city', 'state', 'country', 'pin_code',
            'aadhar_card', 'pan_card', 'next_of_kin', 'nationality', 'email',
            'staff_member', 'is_senior_citizen', 'allow_photo_at_nursing_station',
            'in_cash', 'billing_group', 'nhif_ins_cor_name', 'nhif_ins_cor_id',
            'card_number', 'relation', 'relationship', 'valid_upto',
            'sum_insured_amount', 'ins_doc_upload', 'ins_id_upload',
            'patient_phone', 'next_of_kin_phone',
            'code', 'uhid', 'branch',
        ]

class MedicalInformationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalInformation
        fields = [
            "patient_id",   # 👈 add this
            "has_allergies",
            "allergies_list",
            "has_medical_conditions",
            "medical_conditions_description",
            "takes_medications",
            "medications_list",
            "additional_info",
        ]
        extra_kwargs = {"patient_id": {"write_only": True}}


class PatientsLiveSerializer1(serializers.ModelSerializer):
    dob = serializers.DateField(required=False, allow_null=True)
    email = serializers.EmailField(required=False, allow_null=True, allow_blank=True)
    next_of_kin = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    next_of_kin_phone = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    relationship = serializers.PrimaryKeyRelatedField(
        queryset=RelationMasterLive.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = [
            "first_name",
            "last_name",
            "dob",
            "gender",
            "blood_group",
            "marital_status",
            "email",
            "patient_phone",
            "address",
            "country",
            "city",
            "state",
            "pin_code",
            "next_of_kin",
            "relationship",
            "next_of_kin_phone",
            "created_by",
            "code",
            "uhid",
            "branch",
        ]
        extra_kwargs = {
    # string fields
    "first_name": {"required": False, "allow_blank": True},
    "last_name": {"required": False, "allow_blank": True},
     "email": {"required": False, "allow_blank": True},    
    "address": {"required": False, "allow_blank": True},
    "pin_code": {"required": False, "allow_blank": True},
    "next_of_kin": {"required": False, "allow_blank": True},
    "code": {"required": False, "allow_blank": True},
    "uhid": {"required": False, "allow_blank": True},
    
    # non-string fields
    "dob": {"required": False, "allow_null": True},
                # DateField
    "created_by": {"required": False, "allow_null": True},   # ForeignKey
    "gender": {"required": False, "allow_null": True},       # ForeignKey
    "blood_group": {"required": False, "allow_null": True},  # ForeignKey
    "marital_status": {"required": False, "allow_null": True}, # ForeignKey
    "country": {"required": False, "allow_null": True},      # ForeignKey
    "state": {"required": False, "allow_null": True},        # ForeignKey
    "city": {"required": False, "allow_null": True},         # ForeignKey
    "relationship": {"required": False, "allow_null": True}, # ForeignKey
    
    "patient_phone": {"required": False},    # Integer/BigIntegerField → remove allow_blank
    "next_of_kin_phone": {"required": False},# Integer/BigIntegerField → remove allow_blank
}



class PatientProfileLiveSerializer1(serializers.ModelSerializer):
    class Meta:
        model = PatientProfileLive
        fields = [
            'title',
            'first_name',
            'patient_phone',
            'last_name',
            'dob',
            'age',
            'gender',
            'blood_group',
            'marital_status',
            'father_or_husband_name',
            'is_senior_citizen',
            'patient_profile',
            'email',
            
            'address',
            'city',
            'state',
            'country',
            'next_of_kin',
            'relationship',
            
            'next_of_kin_phone',
            # These are auto-generated or set in the view
            'code',
            'uhid',
            
            
           
        ]
class TriageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Triage
        fields = "__all__"

#mani
# class TriageCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Triage
#         fields = [
#             "branch", "uhid", "systolic_bp", "diastolic_bp", "triage_id",
#             "heart_rate", "respiratory_rate", "temperature", "spo2",
#             "weight", "height", "bmi", "blood_sugar", "urine_output",
#             "gcs_score", "avpu_scale", "comments", "symptoms", "meet_link"
#         ]
#         extra_kwargs = {field: {"required": False, "allow_null": True} for field in fields}

#     def validate(self, data):
#         numeric_fields = [
#             "systolic_bp", "diastolic_bp", "heart_rate", "respiratory_rate",
#             "temperature", "spo2", "weight", "height", "bmi", "blood_sugar",
#             "urine_output", "gcs_score"
#         ]
#         for field in numeric_fields:
#             if field in data and data[field] == '':
#                 data[field] = None
#         return data




class TriageCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Triage
        fields = [
            "branch", "uhid", "systolic_bp", "diastolic_bp","triage_id",
            "heart_rate", "respiratory_rate", "temperature", "spo2",
            "weight", "height", "bmi", "blood_sugar", "urine_output",
            "gcs_score", "avpu_scale", "comments", "symptoms", "meet_link"
        ]




class TriageSerializer(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializerView()
    class Meta:
        model = Triage
        fields = "__all__"
        extra_kwargs = {
            "hospital_name": {"required": False, "allow_blank": True, "allow_null": True},
            "hospital_address": {"required": False, "allow_blank": True, "allow_null": True},
            "comments": {"required": False, "allow_blank": True, "allow_null": True},
            "symptoms": {"required": False, "allow_blank": True, "allow_null": True},
        }



class TriageViewSerializer(serializers.ModelSerializer):
    uhid=PatientProfileLiveSerializer1()
    visit_id=PatientVisitMainsLiveSerializer()
    class Meta:
        model=Triage
        fields = '__all__'


class PatientsLiveCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = '__all__'

class TriageSerializer1(serializers.ModelSerializer):
    uhid = PatientsRegistrationsAllInOneLiveSerializerView()
    class Meta:
        model = Triage
        fields = "__all__"



class PatientsLiveSerializer2(serializers.ModelSerializer):
    referred_by = ReferredByMasterLiveSerializer()
    blood_group = BloodMasterLiveSerializer()
    gender = GenderMasterLiveSerializer()
    marital_status = MaritalStatusMasterLiveSerializer()
    city = CityMasterLiveSerializer()
    state = StateMasterLiveSerializer()
    country = CountryMasterLiveSerializer()
    relationship = RelationMasterLiveSerializer()

    class Meta:
        model = PatientsRegistrationsAllInOneLive
        fields = '__all__'
        # exclude=['uhid','patient_profile','registration_date_and_time','father_or_husband_name','mother_name','aadhar_card','pan_card','next_of_kin','nationality','email','staff_member','allow_photo_at_nursing_station','in_cash','is_senior_citizen','billing_group','nhif_ins_cor_id','card_number','valid_upto','sum_insured_amount','ins_doc_upload','ins_id_upload','is_inactive','appointment_id','update_status','patient_phone','next_of_kin_phone','email_otp_verification_status','otp_created_at','email_otp']
        # fields = [
        #     'first_name', 'middle_name', 'last_name', 'age', 'dob', 'gender','title','patient_id','is_inactive',
        #     'patient_profile', 'blood_group', 'marital_status',
        #     'father_or_husband_name', 'mother_name', 'address',
        #     'referred_by', 'city', 'state', 'country', 'pin_code',
        #     'aadhar_card', 'pan_card', 'next_of_kin', 'nationality', 'email',
        #     'staff_member', 'is_senior_citizen', 'allow_photo_at_nursing_station',
        #     'in_cash', 'billing_group', 'nhif_ins_cor_name', 'nhif_ins_cor_id',
        #     'card_number', 'relation', 'relationship', 'valid_upto',
        #     'sum_insured_amount', 'ins_doc_upload', 'ins_id_upload',
        #     'patient_phone', 'next_of_kin_phone',
        #     'code', 'uhid', 'branch',
        # ]


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = OpdPaymentLive
        fields = [
            "code", "branch", "uhid", "visit_no", "bill_no",
            "mode_type", "net_amount", "paid_amount",
            "outstanding_amount", "bank_no", "card_no",
            "paid_by", "ref_number", "card_holder_name",
            "receipt_no", "payment_type", "receiving_bank_name"
        ]





class ICD10MasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ICD10Master
        fields = '__all__'  # or list fields explicitly
        read_only_fields = ('created_at', 'updated_at', 'created_by', 'updated_by')





class VisitDiagnosisReportSerializer(serializers.ModelSerializer):
    icd_code_title = serializers.CharField(source='icd_code.title', read_only=True)
    icd_code_code = serializers.CharField(source='icd_code.code', read_only=True)
    
    class Meta:
        model = VisitDiagnosis
        fields = [
            'visit', 'diagnosis_type', 'diagnosis_name',
            'icd_code_code', 'icd_code_title', 'notes',
            'diagnosed_by', 'diagnosed_on', 'priority'
        ]
        
        

class VisitDiagnosisSerializer(serializers.ModelSerializer):
    icd_code_value = serializers.CharField(write_only=True, required=False)
    visit_id = serializers.CharField(write_only=True, required=False)

    class Meta:
        model = VisitDiagnosis
        fields = '__all__'
        extra_fields = ['icd_code_value', 'visit_id']

    def create(self, validated_data):
        icd_code_value = validated_data.pop('icd_code_value', None)
        visit_id = validated_data.pop('visit_id', None)
        request = self.context.get('request')

        # ✅ Get visit object using visit_id
        if visit_id:
            try:
                visit = PatientVisitMainsLive.objects.get(visit_id=visit_id)
                validated_data['visit_id'] = visit.code
            except PatientVisitMainsLive.DoesNotExist:
                raise serializers.ValidationError({'visit': 'Invalid visit_id'})

        # ✅ Get ICD object using code if string is given
        if icd_code_value:
            try:
                icd_obj = ICD10Master.objects.get(code=icd_code_value)
                validated_data['icd_code'] = icd_obj
            except ICD10Master.DoesNotExist:
                raise serializers.ValidationError({'icd_code': 'Invalid ICD code'})

        # ✅ Set diagnosed_by automatically
        if request and request.user.is_authenticated:
            validated_data['diagnosed_by'] = request.user

        return super().create(validated_data)
