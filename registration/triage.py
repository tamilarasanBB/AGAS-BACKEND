from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Triage
from datetime import date
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

def calculate_age(dob):
    """Return age in years from date of birth."""
    if dob is None:
        return None
    today = date.today()
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    return age

def get_bp_level(sys, dia, age):
    if not sys or not dia:
        return None
    if sys < 90 or dia < 60:
        return "Low"
    elif sys <= 120 and dia <= 80:
        return "Medium"
    elif sys > 140 or dia > 90:
        return "High"
    return "Medium"

def get_bmi_level(bmi):
    if not bmi:
        return None
    if bmi < 18.5:
        return "Low"
    elif bmi < 25:
        return "Medium"
    else:
        return "High"

def get_hr_level(hr):
    if not hr:
        return None
    if hr < 60:
        return "Low"
    elif hr <= 100:
        return "Medium"
    else:
        return "High"

def get_temp_level(temp):
    if not temp:
        return None
    if temp < 36:
        return "Low"
    elif temp <= 37.5:
        return "Medium"
    else:
        return "High"

def get_rr_level(rr):
    if not rr:
        return None
    if rr < 12:
        return "Low"
    elif rr <= 20:
        return "Medium"
    else:
        return "High"

def get_spo2_level(spo2):
    if not spo2:
        return None
    if spo2 < 94:
        return "Low"
    else:
        return "Medium"  # 94-100 normal

def get_blood_sugar_level(bs):
    if bs is None:
        return None
    if bs < 70:
        return "High"  # Hypoglycemia is dangerous
    elif 70 <= bs <= 100:
        return "Low"   # Normal
    elif 101 <= bs <= 125:
        return "Medium"  # Prediabetes
    else:
        return "High"  # Diabetes / Hyperglycemia

def get_urine_output_level(uo):
    if uo is None:
        return None
    if uo < 100:
        return "High"  # Anuria
    elif 100 <= uo < 400:
        return "Medium"  # Oliguria
    else:
        return "Low"  # Normal

def get_gcs_level(gcs):
    if gcs is None:
        return None
    if gcs <= 8:
        return "High"  # Severe
    elif 9 <= gcs <= 12:
        return "Medium"  # Moderate
    elif 13 <= gcs <= 15:
        return "Low"  # Mild / Normal
    else:
        return None

@api_view(['GET'])
@authentication_classes([JWTAuthentication])
@permission_classes([IsAuthenticated])
def triage_risk_level(request, pk):
    
    try:
        triage = Triage.objects.get(pk=pk)
        patient = triage.uhid  # Patient details
        age=None
        if patient.age is None:
            age = calculate_age(patient.dob)
        print("=======000000000000000000000000000000000000000000")
        result = {
            "triage": {
                "bp": f"{triage.systolic_bp}/{triage.diastolic_bp}",
                "bp_level": get_bp_level(triage.systolic_bp, triage.diastolic_bp,age),
                "bmi": triage.bmi,
                "bmi_level": get_bmi_level(triage.bmi),
                "heart_rate": triage.heart_rate,
                "hr_level": get_hr_level(triage.heart_rate),
                "respiratory_rate": triage.respiratory_rate,
                "rr_level": get_rr_level(triage.respiratory_rate),
                "temperature": triage.temperature,
                "temp_level": get_temp_level(triage.temperature),
                "spo2": triage.spo2,
                "spo2_level": get_spo2_level(triage.spo2),
                "blood_sugar": triage.blood_sugar,
                "blood_sugar_level": get_blood_sugar_level(triage.blood_sugar),
                "urine_output": triage.urine_output,
                "urine_output_level": get_urine_output_level(triage.urine_output),
                "gcs_score": triage.gcs_score,
                "gcs_level": get_gcs_level(triage.gcs_score),
            }
        }
        return Response(result)
    except Triage.DoesNotExist:
        return Response({"error": "Triage not found"}, status=404)