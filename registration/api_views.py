from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from mainapp.id_configure import *

# from master.models import TitleMasterLive
from .models import PatientsRegistrationsAllInOneLive
from .api_serializers import *
from django.shortcuts import render, get_object_or_404
from rest_framework_simplejwt.tokens import AccessToken
from datetime import timedelta
from django.utils import timezone
from user_management.serializers import *

from master.models import *
from in_patient.models import *
from appointment.models import *
from master.serializers import *
from in_patient.serializers import *
from appointment.serializers import *
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication

from collections import defaultdict

from io import BytesIO
from django.core.files.base import ContentFile
import barcode
from barcode.writer import ImageWriter
from Bbhimsv2_backend.utils import save_audit


def log_create(self, request, patient):
    AuditLog.objects.create(
        id=generate_hybrid_id("AuditLog"),
        branch=request.user.branch,
        user=request.user,
        action="CREATE",
        model_name="PatientsRegistrations",
        object_id=patient.code,  # patient unique ID
        description=f"New patient created: {patient.code}",
        ip_address=request.META.get("REMOTE_ADDR"),
        created_by=request.user,
        updated_by=request.user,
    )


# class PatientsListCreateView(APIView):
#     def get(self, request):
#         records = PatientsRegistrationsAllInOneLive.objects.all()
#         serializer = PatientsLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         print('====request.POST====', request.POST)
#         print('====request.FILES====', request.FILES)

#         # Use request.POST for form data, request.FILES for uploaded files
#         data = request.POST.copy()
#         print("datssssssssssssss1",data)
#         # uhid_generated = generate_unique_id('PatientsRegistrationsAllInOne')
#         # print("Generated UHID:", uhid_generated)
#         data['code'] = generate_random_id('ABC')
#         data['uhid'] = generate_random_id('UHID')
#         data['is_inactive'] = False
#         data['branch'] = request.user.branch.id  # Assuming branch is set from the authenticated user
#         data['patient_id'] = request.user.id  # user

#         print("Generated Code:", data['code'],data['uhid'],data['branch'],data['patient_id'],data['title'])
#         files = request.FILES

#         # Merge file fields into data if serializer expects them
#         for key in files:
#             data[key] = files[key]

#         serializer = PatientProfileLiveSerializer1(data=data)
#         if serializer.is_valid():
#             patient_instance = serializer.save()
#             print('✅ Patient Saved:', serializer.data)
#             print('jjjjjjjjjjjj', patient_instance.title.code)

#             # Now create PatientProfile linked to the above patient
#             profile_data = {
#                 "code": generate_random_id("PROFILE"),
#                 "title": patient_instance.title.code,
#                 "uhid": patient_instance.code,  # or use patient_instance.id if uhid is FK to PatientsRegistrationsAllInOneLive
#                 "user": request.user.code,
#                 "first_name": patient_instance.first_name,
#                 "last_name": patient_instance.last_name,
#                 "dob": patient_instance.dob,
#                 "age": patient_instance.age,
#                 "gender": patient_instance.gender.id if patient_instance.gender else None,
#                 "blood_group": patient_instance.blood_group.id if patient_instance.blood_group else None,
#                 "marital_status": patient_instance.marital_status.id if patient_instance.marital_status else None,
#                 "father_or_husband_name": patient_instance.father_or_husband_name,
#                 "is_senior_citizen": patient_instance.is_senior_citizen,
#                 "patient_profile": files.get("patient_profile"),  # Optional: profile photo
#                 "email": patient_instance.email,
#                 "address": patient_instance.address,
#                 "patient_phone": patient_instance.patient_phone,
#                 "next_of_kin": patient_instance.next_of_kin,
#                 "relationship": patient_instance.relationship.id if patient_instance.relationship else None,
#                 "next_of_kin_phone": patient_instance.next_of_kin_phone,
#                 "city": patient_instance.city.code if patient_instance.city else None,
#                 "state": patient_instance.state.code if patient_instance.state else None,
#                 "country": patient_instance.country.code if patient_instance.country else None,
#             }

#             profile_serializer = PatientProfileLiveSerializer1(data=profile_data)
#             if profile_serializer.is_valid():
#                 profile_serializer.save()
#                 print("✅ PatientProfile created:", profile_serializer.data)
#             else:
#                 print("⚠️ Profile creation failed:", profile_serializer.errors)

#             return Response(serializer.data, status=status.HTTP_201_CREATED)

#         else:
#             print('===serializer.errors===', serializer.errors)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# oldd
# class PatientsListCreateView(APIView):
#     def get(self, request):
#         records = PatientsRegistrationsAllInOneLive.objects.all()
#         serializer = PatientsLiveSerializer2(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         print("workkkkkkkkkkkkkkkkkkkkk")
#         print("CONTENT TYPE:", request.content_type)
#         print("RAW BODY:", request.body.decode())
#         print("REQUEST DATA:", request.data)

#         data = request.data.copy()
#         optional_fields = ['dob', 'email','relationship','next_of_kin_phone']
#         for field in optional_fields:
#             if data.get(field) == '':
#                 data[field] = None
#         print("datadatadata=====",data)

#         # Add system-generated fields
#         data['created_by'] = request.user.id
#         data['code'] = generate_random_id('ABC')
#         data['uhid'] = generate_random_id('UHID')


#         # ✅ Handle file uploads
#         files = request.FILES
#         for key in files:
#             data[key] = files[key]

#         # ✅ Extract and remove medical_info11 before patient serializer
#         medical_info_list = data.pop("medical_info11", [])

#         # ✅ Save Patient
#         serializer = PatientsLiveSerializer1(data=data)
#         print("VALID?", serializer.is_valid())
#         print("ERRORS:", serializer.errors)
#         if serializer.is_valid():
#             patient_instance = serializer.save()
#             print('✅ Patient Saved:', patient_instance.code)

#             # ✅ Save Medical Information with serializer
#             if isinstance(medical_info_list, list):
#                 for med in medical_info_list:
#                     med_data = med.copy()
#                     med_data["patient_id"] = patient_instance.code
#                     med_data["created_by"] = request.user.id if request.user.is_authenticated else None

#                     med_serializer = MedicalInformationSerializer(data=med_data)
#                     if med_serializer.is_valid():
#                         med_serializer.save(patient_id=patient_instance, created_by=request.user)
#                         print("✅ Medical Information Saved")
#                     else:
#                         print("❌ Medical Info Error:", med_serializer.errors)

#             # ✅ Return patient + medical info in response
#             response_serializer = PatientsLiveSerializer1(patient_instance)
#             return Response(response_serializer.data, status=status.HTTP_201_CREATED)

#         else:
#             print('=== Patient registration errors ===', serializer.errors)
#             return Response(
#                 {"error": "Patient registration failed", "details": serializer.errors},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

# class PatientsListReportView(APIView):
#     def get(self, request):
#         print("kkkjujjdahkjhakj")
#         records = PatientsRegistrationsAllInOneLive.objects.all().order_by('-created_at')
#         print("recordskkkajka",records)
#         serializer = PatientsLiveSerializer2(records, many=True)
#         return Response(serializer.data)

# ==============================================================================================================


# class PatientsListCreateView(APIView):

#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         branch = request.user.branch
#         records = PatientsRegistrationsAllInOneLive.objects.filter(
#             is_deactivate=False, branch=branch
#         ).order_by("-created_at")
#         serializer = PatientsLiveSerializer2(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         print("workkkkkkkkkkkkkkkkkkkkk")
#         print("CONTENT TYPE:", request.content_type)
#         print("RAW BODY:", request.body.decode())
#         print("REQUEST DATA:", request.data)

#         data = request.data.copy()
#         optional_fields = ["dob", "email", "relationship", "next_of_kin_phone"]
#         for field in optional_fields:
#             if data.get(field) == "":
#                 data[field] = None
#         print("datadatadata=====", data)

#         # Add system-generated fields
#         data["branch"] = request.user.branch.id
#         data["created_by"] = request.user.id

#         data["code"] = generate_random_id("ABC")
#         data["uhid"] = generate_random_id("UHID")

#         # ✅ Handle file uploads
#         files = request.FILES
#         for key in files:
#             data[key] = files[key]

#         # ✅ Extract and remove medical_info11 before patient serializer
#         medical_info_list = data.pop("medical_info11", [])

#         # ✅ Save Patient
#         serializer = PatientsLiveSerializer1(data=data)
#         print("VALID?", serializer.is_valid())
#         print("ERRORS:", serializer.errors)
#         if serializer.is_valid():
#             patient_instance = serializer.save()
#             print("✅ Patient Saved:", patient_instance.code)

#             # ====== ADDED: Generate Code128 barcode image for the UHID and save to qr_image ======
#             try:
#                 # Get UHID value (the field you generated above)
#                 uhid_value = patient_instance.uhid

#                 # Get Code128 barcode class and set writer to ImageWriter (requires Pillow)
#                 barcode_class = barcode.get_barcode_class("code128")
#                 writer = ImageWriter()

#                 # Prepare in-memory buffer and barcode object
#                 buffer = BytesIO()
#                 barcode_obj = barcode_class(uhid_value, writer=writer)

#                 # Render the barcode into the buffer. Adjust writer options if needed.
#                 barcode_obj.write(
#                     buffer,
#                     {
#                         "module_width": 0.2,
#                         "module_height": 15.0,
#                         "font_size": 10,
#                         "text_distance": 1,
#                     },
#                 )

#                 # Rewind and save to the model's ImageField (qr_image)
#                 buffer.seek(0)
#                 filename = f"{uhid_value}.png"
#                 # patient_instance.qr_image must be an ImageField on your model
#                 patient_instance.qr_image.save(
#                     filename, ContentFile(buffer.getvalue()), save=True
#                 )
#                 buffer.close()
#                 print("✅ Barcode image created and saved to qr_image")
#             except Exception as e:
#                 # Log the error — barcode generation failure should not stop registration
#                 print("❌ Barcode generation failed:", str(e))
#             # ====== END ADDED BLOCK ======

#             # ✅ Save Medical Information with serializer
#             if isinstance(medical_info_list, list):
#                 for med in medical_info_list:
#                     med_data = med.copy()
#                     med_data["patient_id"] = patient_instance.code
#                     med_data["created_by"] = (
#                         request.user.id if request.user.is_authenticated else None
#                     )

#                     med_serializer = MedicalInformationSerializer(data=med_data)
#                     if med_serializer.is_valid():
#                         med_serializer.save(
#                             patient_id=patient_instance, created_by=request.user
#                         )
#                         print("✅ Medical Information Saved")
#                     else:
#                         print("❌ Medical Info Error:", med_serializer.errors)

#             # ✅ Return patient + medical info in response
#             response_serializer = PatientsLiveSerializer1(patient_instance)
#             return Response(response_serializer.data, status=status.HTTP_201_CREATED)

#         else:
#             print("=== Patient registration errors ===", serializer.errors)
#             return Response(
#                 {"error": "Patient registration failed", "details": serializer.errors},
#                 status=status.HTTP_400_BAD_REQUEST,
#             )


from Bbhimsv2_backend.utils import save_audit  # <- our new utility


class PatientsListCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = PatientsRegistrationsAllInOneLive.objects.filter(
            is_deactivate=False, branch=branch
        ).order_by("-created_at")
        serializer = PatientsLiveSerializer2(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        optional_fields = ["dob", "email", "relationship", "next_of_kin_phone"]
        for field in optional_fields:
            if data.get(field) == "":
                data[field] = None

        # System-generated fields
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        data["code"] = generate_random_id("ABC")
        data["uhid"] = generate_random_id("UHID")

        # File uploads
        for key in request.FILES:
            data[key] = request.FILES[key]

        # Extract medical info list
        medical_info_list = data.pop("medical_info11", [])

        # Save Patient
        serializer = PatientsLiveSerializer1(data=data)
        if serializer.is_valid():
            patient_instance = serializer.save()

            # Generate barcode
            try:
                uhid_value = patient_instance.uhid
                barcode_class = barcode.get_barcode_class("code128")
                writer = ImageWriter()
                buffer = BytesIO()
                barcode_obj = barcode_class(uhid_value, writer=writer)
                barcode_obj.write(
    buffer,
    {
        "module_width": 0.15,   # thinner bars
        "module_height": 2.0,   # shorter bars
        "font_size": 6,         # smaller text
        "text_distance": 0.5,   # closer text
        "quiet_zone": 1.0,      # smaller spacing
    }
)

              
                buffer.seek(0)
                patient_instance.qr_image.save(
                    f"{uhid_value}.png", ContentFile(buffer.getvalue()), save=True
                )
                buffer.close()
            except Exception as e:
                print("❌ Barcode generation failed:", e)

            # Save Medical Info
            if isinstance(medical_info_list, list):
                for med in medical_info_list:
                    med_data = med.copy()
                    med_data["patient_id"] = patient_instance.code
                    med_data["created_by"] = request.user.id
                    med_serializer = MedicalInformationSerializer(data=med_data)
                    if med_serializer.is_valid():
                        med_serializer.save(
                            patient_id=patient_instance, created_by=request.user
                        )

            # ====== 🔥 Save audit log 🔥 ======
            save_audit(
                request=request,
                action="CREATE",
                model_name="PatientsRegistrationsAllInOneLive",
                object_id=patient_instance.code,
                description=f"New patient created with UHID {patient_instance.uhid}",
                user=request.user,
            )
            print("✅ Audit log created for patient registration.")
            # Response
            response_serializer = PatientsLiveSerializer1(patient_instance)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)

        return Response(
            {"error": "Patient registration failed", "details": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


# CHANDRU


class PatientAdmissionCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        ✅ GET: Return both Patient + Admission data together
        """
        branch = request.user.branch
        admissions = AdmissionInfosLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        result = []

        for adm in admissions:
            # find the linked patient
            patient = PatientsRegistrationsAllInOneLive.objects.filter(
                code=adm.uhid.code
            ).first()
            patient_data = PatientsLiveSerializer1(patient).data if patient else {}
            admission_data = AdmissionInfosLiveSerializer(adm).data

            result.append({"patient": patient_data, "admission": admission_data})

        return Response(result, status=status.HTTP_200_OK)

    def post(self, request):
        data = (
            request.data.copy()
            if request.content_type == "application/json"
            else request.POST.dict()
        )

        # Split data for each model
        patient_fields = [
            "title",
            "first_name",
            "middle_name",
            "last_name",
            "dob",
            "gender",
            "blood_group",
            "marital_status",
            "father_or_husband_name",
            "mother_name",
            "mobile_number",
            "email_id",
            "address",
            "referred_by",
            "city",
            "state",
            "country",
            "pin_code",
            "aadhar_number",
            "pan_number",
            "alternate_contact_number",
            "nationality",
            "staff_member",
            "relationship",
            "billing_group",
            "insurance_corporate",
            "insurance_number",
        ]

        admission_fields = [
            "ward_type",
            "ward_category",
            "infected",
            "mlc_no",
            "primary_doctor",
            "department",
            "secondary_doctor",
            "ref_hospital",
            "schedule_id",
            "tariff_name",
            "bed_no",
            "co_pay",
            "co_pay_patient",
            "insurance_billing_group",
            "payment_method",
            "cash_amount",
            "card_amount",
            "upi_amount",
        ]

        patient_data = {key: data[key] for key in patient_fields if key in data}
        admission_data = {key: data[key] for key in admission_fields if key in data}

        # Add system fields
        patient_data["uhid"] = generate_random_id("UHIDOPD")
        patient_data["code"] = generate_random_id("PAT")
        patient_data["is_ipd"] = True
        patient_data["created_by"] = request.user.id

        admission_data["code"] = generate_random_id("ADM")
        admission_data["admission_id"] = admission_data["code"]
        admission_data["uhid"] = patient_data["uhid"]  # Link to patient
        admission_data["status"] = "admitted"
        admission_data["infected"] = True if data.get("infected") == "on" else False
        admission_data["mlc"] = True if data.get("mlc_no") else False
        admission_data["tariff_name"] = data.get("tariff_name")

        # ✅ Save Patient
        patient_serializer = PatientsLiveSerializer1(data=patient_data)
        if patient_serializer.is_valid():
            patient_instance = patient_serializer.save()

            # ====== 🔥 Audit Log: Patient Creation 🔥 ======
            save_audit(
                request=request,
                action="CREATE",
                model_name="PatientsRegistrationsAllInOneLive",
                object_id=patient_instance.code,
                description=f"New patient created with UHID {patient_instance.uhid}",
                user=request.user,
            )
        else:
            return Response(
                {"error": patient_serializer.errors}, status=status.HTTP_400_BAD_REQUEST
            )

        # ✅ Save Admission (after patient saved)
        admission_data["uhid"] = patient_instance.code  # ensure FK
        admission_serializer = AdmissionInfosLiveSerializer(data=admission_data)
        if admission_serializer.is_valid():
            admission_instance = admission_serializer.save()

            # ====== 🔥 Audit Log: Admission Creation 🔥 ======
            save_audit(
                request=request,
                action="CREATE",
                model_name="AdmissionInfosLive",
                object_id=admission_instance.code,
                description=f"New admission created for patient {patient_instance.code}",
                user=request.user,
            )
        else:
            return Response(
                {"error": admission_serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            {
                "success": True,
                "patient": patient_serializer.data,
                "admission": admission_serializer.data,
            },
            status=status.HTTP_201_CREATED,
        )


class AdmissionTrakingView(APIView):
    def get(self, request):
        records = AdmissionTracking.objects.all()
        serializer = AdmissionTrackingLiveSerializer(records, many=True)
        return Response(serializer.data)


class AdmissionDetailView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = AdmissionInfosLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = AdmissionInfosLiveViewSerializer(records, many=True)
        return Response(serializer.data)


class AdmissionDetailUpdate(APIView):
    def get_object(self, code):
        try:
            print("the code is ", code)
            return AdmissionInfosLive.objects.filter(uhid=code).first()
        except AdmissionInfosLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        print("the record is ", record)
        if not record:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = AdmissionInfosLiveViewSerializer(record)
        print("the serializer data os ", serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, code):
        print("Request Data:", request.data)
        data = request.data.copy()

        record = self.get_object(code)
        if not record:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )

        # Convert the old record data into a dict
        old_data = AdmissionInfosLivePUTSerializer(record).data
        print("Old record data:", old_data)

        # Serialize the new data
        serializer = AdmissionInfosLivePUTSerializer(record, data=data)
        print("the serializer is valid or not ", serializer.is_valid())
        if serializer.is_valid():
            # Save old data to tracking table
            tracking_serializer = AdmissionTrackingSerializer(data=old_data)
            if tracking_serializer.is_valid():
                print("the trackig serializer is done ")
                tracking_serializer.save()
            else:
                print("Tracking save error:", tracking_serializer.errors)

            # Now update the main record
            serializer.save()
            print("Updated record:", serializer.data)

            return Response(serializer.data, status=status.HTTP_200_OK)

        print("Main serializer errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        record.delete()
        return Response(
            {"message": "Record deleted successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )


# MANII


class PatientVisitCreateAPIView(APIView):
    """
    API to create a new Patient Visit

    """

    def post(self, request):
        data = request.data.copy()
        # Auto-generate code
        data["code"] = generate_random_id("VIC")
        data["visit_id"] = generate_random_id("VID")  # ✅ add this line

        # data['visit_id'] = generate_random_id('VID')
        # Assign branch from logged-in user
        if hasattr(request.user, "branch"):
            data["branch"] = request.user.branch.id

        serializer = PatientVisitMainsLiveFilterSerializer(data=data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(
                {
                    "success": True,
                    "message": "Patient visit created successfully",
                    "data": serializer.data,
                },
                status=status.HTTP_201_CREATED,
            )
        else:
            print("errors", serializer.errors)
            return Response(
                {"success": False, "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )


class PatientsCreateRetrieveUpdateDestroyView(APIView):

    def get_patient_by_code(self, code):
        """
        Get a patient by UHID or code
        """
        return PatientsRegistrationsAllInOneLive.objects.filter(uhid=code).first()

    def get_admissions_by_patient_code(self, patient_code):
        """
        Get admissions linked to a patient code
        """
        return AdmissionInfosLive.objects.filter(uhid=patient_code)

    def get(self, request, code=None):
        """
        GET: Return patient + admission data
        - If code matches a patient: return patient + any linked admissions
        - If code matches only admissions: return admission + linked patient
        - If no code: return all admissions + patients
        """
        result = []

        if code:
            # 1️⃣ Check if patient exists
            patient = self.get_patient_by_code(code)

            if patient:
                # Patient exists → get admissions (may be empty)
                admissions = self.get_admissions_by_patient_code(patient.code)
                if admissions.exists():
                    for adm in admissions:
                        result.append(
                            {
                                "patient": PatientsLiveSerializer1(patient).data,
                                "admission": AdmissionInfosLiveSerializer(adm).data,
                            }
                        )
                else:
                    # No admissions → still send patient data
                    result.append(
                        {
                            "patient": PatientsLiveSerializer1(patient).data,
                            "admission": None,
                        }
                    )
            else:
                # 2️⃣ Patient not found → maybe code exists in admission UHID
                admissions = AdmissionInfosLive.objects.filter(uhid=code)
                if admissions.exists():
                    for adm in admissions:
                        patient = adm.uhid  # linked patient object
                        patient_data = (
                            PatientsLiveSerializer1(patient).data if patient else {}
                        )
                        result.append(
                            {
                                "patient": patient_data,
                                "admission": AdmissionInfosLiveSerializer(adm).data,
                            }
                        )
                else:
                    return Response(
                        {"error": "Patient or Admission not found"}, status=404
                    )

        else:
            # 3️⃣ No code provided → return all admissions + linked patients
            admissions = AdmissionInfosLive.objects.all().order_by(
                "-admission_datetime"
            )
            for adm in admissions:
                patient = adm.uhid
                patient_data = PatientsLiveSerializer1(patient).data if patient else {}
                result.append(
                    {
                        "patient": patient_data,
                        "admission": AdmissionInfosLiveSerializer(adm).data,
                    }
                )

        return Response(result, status=status.HTTP_200_OK)


class PatientsRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        user = self.request.user
        return PatientsRegistrationsAllInOneLive.objects.filter(code=code).first()

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = PatientsRegistrationsAllInOneLiveViewSerializer(record)
            return Response({"data": serializer.data}, status=status.HTTP_200_OK)

        return Response(
            {"error": "Patient not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            data = request.data.copy()
            data["updated_by_id"] = request.user.id
            data["branch"] = request.user.branch.id
            

            # Handle file uploads
            if request.FILES:
                data.update(request.FILES)

            serializer = PatientsLiveSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()

                # ====== 🔥 Audit Log for UPDATE 🔥 ======
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="PatientsRegistrationsAllInOneLive",
                    object_id=record.code,
                    description=f"Patient {record.code} updated",
                    user=request.user,
                )

                return Response(serializer.data, status=status.HTTP_200_OK)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {"error": "Patient not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            # Optional: snapshot of patient data before delete
            snapshot = PatientsLiveSerializer(record).data

            record.delete()

            # ====== 🔥 Audit Log for DELETE 🔥 ======
            save_audit(
                request=request,
                action="DELETE",
                model_name="PatientsRegistrationsAllInOneLive",
                object_id=code,
                description=f"Patient {code} deleted. Snapshot: {snapshot}",
                user=request.user,
            )

            return Response(
                {"message": "Patient deleted"}, status=status.HTTP_204_NO_CONTENT
            )


# mani

from rest_framework.generics import ListAPIView
from master.models import *
from master.serializers import *


class TitleMasterLiveListAPI(ListAPIView):
    queryset = TitleMasterLive.objects.all()
    serializer_class = TitleMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class GenderMasterLiveListAPI(ListAPIView):
    queryset = GenderMasterLive.objects.all()
    serializer_class = GenderMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class BloodMasterLiveListAPI(ListAPIView):
    queryset = BloodMasterLive.objects.all()
    serializer_class = BloodMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class MaritalStatusMasterLiveListAPI(ListAPIView):
    queryset = MaritalStatusMasterLive.objects.all()
    serializer_class = MaritalStatusMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class CityMasterList(ListAPIView):
    queryset = CityMasterLive.objects.all()
    serializer_class = CityMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class StateMasterList(ListAPIView):
    queryset = StateMasterLive.objects.all()
    serializer_class = StateMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class CountryMasterList(ListAPIView):
    queryset = CountryMasterLive.objects.all()
    serializer_class = CountryMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class ReferredByMasterLiveList(ListAPIView):
    queryset = ReferredByMasterLive.objects.all()
    serializer_class = ReferredByMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class RelationMasterLiveList(ListAPIView):
    queryset = RelationMasterLive.objects.all()
    serializer_class = RelationMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class BillingGroupLiveList(ListAPIView):
    queryset = BillingGroupLive.objects.all()
    serializer_class = BillingGroupLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class CorporateMasterLiveList(ListAPIView):
    queryset = CorporateMasterLive.objects.all()
    serializer_class = CorporateMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class BranchMasterLiveList(ListAPIView):
    queryset = BranchMasterLive.objects.all()
    serializer_class = BranchMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class BranchLiveList(ListAPIView):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class ClinicalDepartmentLiveList(ListAPIView):
    queryset = ClinicalDepartmentLive.objects.all()
    serializer_class = ClinicalDepartmentLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


class LocationMasterLiveList(ListAPIView):
    queryset = LocationMasterLive.objects.all()
    serializer_class = LocationMasterLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


from user_management.serializers import *


class UserList(ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]

    def get_queryset(self):
        return User.objects.filter(pk=self.request.user.pk)


from master.models import *
from master.serializers import *
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
from datetime import datetime, timedelta

from datetime import datetime, timedelta


class DoctorListCreateAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        doctors = DoctorTableLive.objects.filter(is_deactivate=False, branch=branch)
        today_date = datetime.today().date()
        # Today
        today = BookedAppointmentsLive.objects.filter(
            patient_appointment_date=today_date
        ).count()

        # Within next 7 days (including today)
        week = BookedAppointmentsLive.objects.filter(
            patient_appointment_date__range=[
                today_date,
                today_date + timedelta(days=7),
            ],
            is_deactivate=False,
            branch=branch,
        ).count()

        # Within next 30 days (including today)
        month = BookedAppointmentsLive.objects.filter(
            patient_appointment_date__range=[
                today_date,
                today_date + timedelta(days=30),
            ],
            is_deactivate=False,
            branch=branch,
        ).count()

        print("today:", today)
        print("week:", week)
        print("month:", month)

        print("doctors=====ddd===", doctors)
        serializer = DoctorTableLiveSerializerView(doctors, many=True)

        json_data = {
            "today": today,
            "week": week,
            "month": month,
            "doctor": serializer.data,
        }
        return Response(json_data)

    def post(self, request):
        print("workinggggg")
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create doctors"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        print("dataaaaaaaaaaa", data)
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch
        data["created_by"] = request.user.id

        # Auto-generate password from name and DOB
        name = data.get("doctor_name", "")
        dob = data.get("doctor_date_of_birth", "")  # Format: YYYY-MM-DD

        password = None
        if name and dob:
            dob_parts = dob.split("-")  # ['YYYY', 'MM', 'DD']
            if len(dob_parts) == 3:
                password = (
                    name[:4].lower() + dob_parts[2] + dob_parts[1] + dob_parts[0][2:]
                )

        print("Generated raw password:", password)

        # Generate doctor_registration_no and user_id
        data["doctor_registration_no"] = generate_random_id("REG")
        user_id = generate_random_id("USR")

        # Add uploaded files
        files = request.FILES
        print("fileshhhh", files)
        for key in files:
            data[key] = files[key]

        serializer = DoctorTableLiveSerializer1(data=data, context={"request": request})
        if serializer.is_valid():
            doctor = serializer.save()
            role = Role.objects.filter(name="doctor").first()
            if role:
                role = role
            else:
                role = Role.objects.create(
                    name="doctor",
                    description="Doctor role",
                    branch=request.user.branch,
                    created_by=request.user,
                    update_by=request.user,
                )
            if password:
                user = User.objects.create(
                    email=data.get("doctor_email_address"),
                    password=make_password(password),
                    user_id=user_id,
                    roles=role,
                    first_name=data.get("doctor_name"),
                    dob=data.get("doctor_date_of_birth"),
                    is_active=True,
                    is_staff=False,
                    is_admin=False,
                    branch=request.user.branch,
                )
                doctor.user = user
                doctor.save()
                # --- SEND EMAIL ---
                try:
                    send_mail(
                        subject="Your Doctor Account Created",
                        message=f"Hello {name},\n\nYour account has been created.\n\nUser ID: {data.get('doctor_email_address')}\nPassword: {password}\n\n.",
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[data.get("doctor_email_address")],
                        fail_silently=False,
                    )
                except Exception as e:
                    print("Email sending failed:", e)

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DoctorRetrieveUpdateDeleteAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DoctorTableLive.objects.get(code=code)
        except DoctorTableLive.DoesNotExist:
            return None

    def get(self, request, code):
        doctor = self.get_object(code)
        if doctor:
            serializer = DoctorTableLiveSerializerView(doctor)
            return Response(serializer.data)
        return Response({"error": "Doctor not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update doctors"},
                status=status.HTTP_403_FORBIDDEN,
            )

        doctor = self.get_object(code)
        if doctor:
            data = request.data.copy()
            data["updated_by_id"] = request.user.id

            serializer = DoctorTableLiveSerializer(
                doctor, data=request.data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Doctor not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete doctors"},
                status=status.HTTP_403_FORBIDDEN,
            )

        doctor = self.get_object(code)
        if doctor:
            doctor.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({"error": "Doctor not found"}, status=status.HTTP_404_NOT_FOUND)


class DoctorListCreatesAPIView(APIView):

    def post(self, request):
        try:
            doctor_name = request.data.get("doctor_name", "").strip()
            location_code = request.data.get("location", "").strip()
            department_code = request.data.get("department", "").strip()

            print(
                f"Filters1 - Doctor: {doctor_name}, Location: {location_code}, Department: {department_code}"
            )

            # Start with all doctors
            qs = DoctorTableLive.objects.all().order_by("-created_at")

            # Apply filters
            if doctor_name:
                qs = qs.filter(doctor_name__icontains=doctor_name)

            if location_code:
                qs = qs.filter(location__code=location_code)

            if department_code:
                qs = qs.filter(cleanical_department__code=department_code)

            print(f"Found {qs.count()} doctors after filtering")

            if not qs.exists():
                return Response(
                    {
                        "message": "No doctors found matching your criteria",
                        "doctors": [],
                    },
                    status=status.HTTP_200_OK,
                )

            serializer = DoctorTableLivesSerializerView(qs, many=True)
            # Check what serializer.data contains
            print("Serializer Data:2", serializer.data)

            # Save filtered codes in session
            filtered_codes = [doc["code"] for doc in serializer.data]
            print("Filtered Codes to save:", filtered_codes)
            return Response(
                {"message": f"Found {qs.count()} doctors", "doctors": serializer.data},
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            print(f"Error in DoctorListCreatesAPIView: {str(e)}")
            import traceback

            traceback.print_exc()
            return Response(
                {
                    "error": "Internal server error while searching doctors",
                    "details": str(e),
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class FilterDoctorByDateAPIView(APIView):
    def post(self, request):
        filtered_doctors = []  # initialize first
        try:
            selected_date = request.data.get("available_date")
            doctors_code = request.data.get("doctor_codes", [])  # default empty list
            print("doctors_code==================", doctors_code, selected_date)

            if not selected_date:
                return Response(
                    {"status": "error", "message": "No date provided"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if not doctors_code:
                return Response(
                    {"status": "error", "message": "No doctor codes provided"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            doctors = DoctorTableLive.objects.filter(
                is_deactivate=False, code__in=doctors_code
            )
            print("doctors", doctors)

            for doctor in doctors:
                schedules = DoctorScheduleTimeTableLive.objects.filter(
                    select_doctor=doctor,
                    doctor_schedule_date=selected_date,
                    is_deactivate=False,
                )
                is_available = any(
                    DoctorSlotTableLive.objects.filter(
                        doctor=schedule, is_booked=False, is_deactivate=False
                    ).exists()
                    for schedule in schedules
                )

                filtered_doctors.append(
                    {
                        "doctor_name": doctor.doctor_name,
                        "doctor_code": doctor.code,
                        "department_name": (
                            doctor.cleanical_department.clinical_department
                            if doctor.cleanical_department
                            else ""
                        ),
                        "location_name": (
                            doctor.location.location_name if doctor.location else ""
                        ),
                        "doctor_email_address": doctor.doctor_email_address,
                        "doctor_fee": doctor.doctor_fee,
                        "is_available": (
                            "Available" if is_available else "Not Available"
                        ),
                    }
                )

            return Response(
                {"status": "success", "filtered_doctors": filtered_doctors},
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            import traceback

            traceback.print_exc()
            return Response(
                {
                    "status": "error",
                    "message": str(e),
                    "filtered_doctors": filtered_doctors,
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


from django.http import JsonResponse
from django.shortcuts import get_object_or_404


def selected_doctor_with_slots(request, code, date):
    """
    API: /master_apis/selecteddoctor/<doctor_code>/<date>/
    Returns doctor details and all slots for the given date.
    No authentication required.
    """
    try:
        # convert date string -> python date
        schedule_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        return JsonResponse(
            {"error": "Invalid date format. Use YYYY-MM-DD"}, status=400
        )

    # get doctor
    doctor = get_object_or_404(DoctorTableLive, code=code, is_deactivate=False)

    # get schedules for that doctor & date
    schedules = DoctorScheduleTimeTableLive.objects.filter(
        select_doctor=doctor, doctor_schedule_date=schedule_date, is_deactivate=False
    )

    # collect slots for those schedules
    slots = DoctorSlotTableLive.objects.filter(
        doctor__in=schedules,
        doctor__doctor_schedule_date=schedule_date,
        is_deactivate=False,
    ).order_by("slot_start_time")

    data = {
        "doctor": {
            "code": doctor.code,
            "name": doctor.doctor_name,
            "email": doctor.doctor_email_address,
            "phone": doctor.doctor_phone_no,
            "department": (
                doctor.cleanical_department.clinical_department
                if doctor.cleanical_department
                else None
            ),
            "qualification": doctor.doctor_qualification,
            "experience": doctor.experience,
            "language": doctor.language,
            "fee": doctor.doctor_fee,
            "online_fee": doctor.doctor_online_fee,
            "joining_date": doctor.doctor_appointment,
            "address": doctor.doctor_address,
            "address2": doctor.doctor_location,
        },
        "schedules": [
            {
                "schedule_code": schedule.code,
                "day": schedule.doctor_schedule_day,
                "date": str(schedule.doctor_schedule_date),
                "start_time": str(schedule.doctor_schedule_start_time),
                "end_time": str(schedule.doctor_schedule_end_time),
                "consultation_type": schedule.consultation_type,
            }
            for schedule in schedules
        ],
        "slots": [
            {
                "slot_code": slot.code,
                "start_time": str(slot.slot_start_time),
                "end_time": str(slot.slot_end_time),
                "token_number": slot.token_number,
                "is_booked": slot.is_booked,
                "is_break": slot.is_break,
            }
            for slot in slots
        ],
    }

    return JsonResponse(data, safe=False, status=200)


from appointment.models import *
import random
from django.core.mail import send_mail
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings


# class PatientEmailOTPAPIView(APIView):
#     """
#     POST: /api/patient-email-otp/
#     Body: { "email": "test@gmail.com" }

#     Step 1: Generate OTP & send to email
#     Step 2: Verify OTP
#     """

#     otp_store = {}  # temp dict, better use cache/Redis

#     def post(self, request, *args, **kwargs):
#         email = request.data.get("email")
#         otp = request.data.get("otp")  # user enters for verification

#         if not email:
#             return Response({"error": "Email required"}, status=status.HTTP_400_BAD_REQUEST)

#         # Case 1: if OTP not given -> generate & send
#         if not otp:
#             generated_otp = str(random.randint(100000, 999999))
#             # Store OTP temporarily
#             self.otp_store[email] = generated_otp

#             # Send OTP via mail
#             # Send OTP via mail
#             send_mail(
#                 subject="HealNile360 Hospital - Appointment Confirmation OTP",
#                 message=f"""
#             Dear Patient,

#             Thank you for choosing HealNile360 Hospital.

#             Your One-Time Password (OTP) for confirming your doctor appointment is: {generated_otp}

#             Please use this OTP to complete your appointment booking process.

#             Warm Regards,
#             HealNile360 Hospital Team
#                 """,
#                 from_email=settings.DEFAULT_FROM_EMAIL,
#                 recipient_list=[email],
#             )
#             return Response({"message": "OTP sent to email"}, status=status.HTTP_200_OK)

#         # Case 2: OTP verification
#         saved_otp = self.otp_store.get(email)
#         if not saved_otp or saved_otp != otp:
#             return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)

#         # OTP correct -> check patient record
#         try:
#             patient = PatientsRegistrationsAllInOneLive.objects.filter(email=email).last()
#             print('patientjjjjj',patient)
#             return Response({
#                 "status": "existing",
#                 "patient": {
#                     "patient_uhid": patient.code,
#                     "first_name": patient.first_name,
#                     "middle_name": patient.middle_name,
#                     "last_name": patient.last_name,
#                     "age": patient.age,
#                     "dob": patient.dob.strftime("%Y-%m-%d") if patient.dob else None,
#                     "gender": patient.gender.gender if patient.gender else None,  # assuming GenderMasterLive has 'name' field
#                     "email": patient.email,
#                     "patient_phone": patient.patient_phone,
#                 }
#             }, status=status.HTTP_200_OK)

#         except PatientsRegistrationsAllInOneLive.DoesNotExist:
#             return Response({
#                 "status": "new",
#                 "message": "New patient"
#             }, status=status.HTTP_200_OK)


class PatientEmailOTPAPIView(APIView):
    """
    Step 1: Generate and send OTP to email
    Step 2: Verify OTP and fetch patient if exists
    """

    otp_store = {}  # For demo only — use cache/Redis in production

    def post(self, request, *args, **kwargs):
        email = request.data.get("email")
        otp = request.data.get("otp")

        if not email:
            return Response(
                {"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST
            )

        # --- Step 1: Generate OTP ---
        if not otp:
            generated_otp = str(random.randint(100000, 999999))
            self.otp_store[email] = generated_otp

            try:
                send_mail(
                    subject="HealNile360 Hospital - Email Verification OTP",
                    message=f"""
                        Dear Patient,

                        Your OTP for HealNile360 Hospital verification is: {generated_otp}

                        Please use this OTP to complete your process.

                        Warm Regards,
                        HealNile360 Hospital Team
                                            """,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[email],
                )
            except Exception as e:
                return Response(
                    {"error": f"Failed to send email: {e}"},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR,
                )

            return Response({"message": "OTP sent to email"}, status=status.HTTP_200_OK)

        # --- Step 2: Verify OTP ---
        saved_otp = self.otp_store.get(email)

        if not saved_otp or saved_otp != otp:
            return Response(
                {"error": "Invalid or expired OTP"}, status=status.HTTP_400_BAD_REQUEST
            )

        # OTP verified, check patient record
        patient = PatientsRegistrationsAllInOneLive.objects.filter(email=email).last()

        if not patient:
            return Response(
                {"status": "new", "message": "New patient - registration required"},
                status=status.HTTP_200_OK,
            )

        # Return existing patient details
        return Response(
            {
                "status": "existing",
                "patient": {
                    "patient_uhid": patient.code,
                    "first_name": patient.first_name,
                    "middle_name": patient.middle_name,
                    "last_name": patient.last_name,
                    "age": patient.age,
                    "dob": patient.dob.strftime("%Y-%m-%d") if patient.dob else None,
                    "gender": getattr(patient.gender, "gender", None),
                    "email": patient.email,
                    "patient_phone": patient.patient_phone,
                },
            },
            status=status.HTTP_200_OK,
        )


from django.core.mail import send_mail
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404


class BookAppointmentAPIView(APIView):
    def post(self, request):
        data = request.data

        slot_code = data.get("slot_code")
        doctor_code = data.get("doctor_code")

        if not slot_code or not doctor_code:
            return Response(
                {"error": "slot_code and doctor_code are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Get slot
        slot = DoctorSlotTableLive.objects.filter(
            code=slot_code, is_deactivate=False
        ).first()
        doctor_schedule_code = slot.doctor if slot else None
        print("doctor_schedule_code==================", doctor_schedule_code)
        if not slot:
            return Response(
                {"error": "Slot not found"}, status=status.HTTP_400_BAD_REQUEST
            )

        if slot.is_booked:
            return Response(
                {"error": "This slot is already booked"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Get doctor schedule
        doctor_schedule = DoctorScheduleTimeTableLive.objects.filter(
            code=doctor_schedule_code, is_deactivate=False
        ).first()
        if not doctor_schedule:
            return Response(
                {"error": "Doctor schedule not found"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Get patient if UHID provided
        patient_uhid = data.get("patient_uhid")
        payment_type = data.get("payment_type")
        print("payment_type==================", payment_type)
        patient = None
        if patient_uhid:
            patient = PatientsRegistrationsAllInOneLive.objects.filter(
                code=patient_uhid
            ).first()
        else:
            patient = None
        # Create booked appointment
        patient_id = generate_random_id("PID")
        appointment = BookedAppointmentsLive.objects.create(
            code=patient_id,
            patient_uhid=patient,
            patient_id=None,
            first_name=data.get("first_name"),
            middle_name=data.get("middle_name"),
            last_name=data.get("last_name"),
            patient_gender=data.get("patient_gender"),
            patient_age=data.get("patient_age"),
            patient_mobile_number=data.get("patient_mobile_number"),
            patient_email_id=data.get("patient_email_id"),
            patient_appointment_date=data.get("patient_appointment_date"),
            patient_appointment_id=None,
            patient_scheduled_id=None,
            doctor_name=(
                doctor_schedule.select_doctor if doctor_schedule.select_doctor else ""
            ),
            slot_booking=slot,
            patient_payment_mode="online",
            payment_type=data.get("payment_type"),
            patient_status="online",
            patient_schedule_date_and_time=f"{slot.slot_start_time} - {slot.slot_end_time}",
        )

        # Mark slot as booked
        slot.is_booked = True
        slot.save()

        # Send email
        subject = "Your Appointment is Successfully Booked"
        doctor_fee = (
            doctor_schedule.select_doctor.doctor_fee
            if doctor_schedule.select_doctor
            else 0
        )
        message = f"""
        Dear {appointment.first_name} {appointment.last_name},

        Your appointment has been successfully booked. Here are the details:

        Doctor Name: {appointment.doctor_name}
        Appointment Date: {appointment.patient_appointment_date}
        Slot Time: {appointment.patient_schedule_date_and_time}
        Payment Mode: {appointment.patient_payment_mode}
        Payment Amount: {doctor_fee}

        Thank you for choosing our service.

        Regards,
        Your Clinic/Hospital
        """
        recipient = [appointment.patient_email_id]
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            recipient,
            fail_silently=False,
        )

        return Response(
            {
                "success": True,
                "appointment_code": appointment.code,
                "slot_code": slot.code,
                "email_sent": True,
            },
            status=status.HTTP_201_CREATED,
        )


# class BookAppointmentsAPIView(APIView):
#     def post(self, request):
#         data1 = request.data
#         data=data1.copy()
#         slot_code = data.get("slot_code")
#         print("slot_codekaj",slot_code)
#         doctor_code = data.get("doctor_code")
#         print("doctor_codefdklsjflka",doctor_code)


#         slot = DoctorSlotTableLive.objects.filter(code=slot_code, is_deactivate=False).first()
#         doctor_schedule_code = slot.doctor if slot else None


#         if not slot_code or not doctor_code:
#             return Response({"error": "slot_code and doctor_code are required"}, status=status.HTTP_400_BAD_REQUEST)

#         # Get slot
#         slot = DoctorSlotTableLive.objects.filter(code=slot_code, is_deactivate=False).first()
#         print("slotkfsdalklsa",slot)
#         doctor_schedule_code = slot.doctor if slot else None
#         print("doctor_schedule_c==",doctor_schedule_code)
#         if not slot:
#             return Response({"error": "Slot not found"}, status=status.HTTP_400_BAD_REQUEST)

#         if slot.is_booked:
#             return Response({"error": "This slot is already booked"}, status=status.HTTP_400_BAD_REQUEST)

#         # Get doctor schedule
#         doctor_schedule = DoctorScheduleTimeTableLive.objects.filter(code=doctor_schedule_code, is_deactivate=False).first()
#         if not doctor_schedule:
#             return Response({"error": "Doctor schedule not found"}, status=status.HTTP_400_BAD_REQUEST)

#         # Get patient if UHID provided

#         # Create booked appointment
#         patient_id = generate_random_id('PID')
#         appointment = BookedAppointmentsLive.objects.create(
#             code=patient_id,
#             patient_uhid=None,
#             patient_id=None,
#             first_name=data.get("first_name"),
#             middle_name=data.get("middle_name"),
#             last_name=data.get("last_name"),
#             patient_gender=data.get("patient_gender"),
#             patient_age=data.get("patient_age"),
#             patient_mobile_number=data.get("patient_mobile_number"),
#             patient_email_id=data.get("patient_email_id"),
#             patient_appointment_date=data.get("patient_appointment_date"),
#             patient_appointment_id=None,
#             patient_scheduled_id=None,
#             doctor_name=doctor_schedule.select_doctor,  # ✅ FIXED
#             slot_booking=slot,
#             patient_payment_mode="online",
#             payment_type=data.get("payment_type"),
#             patient_status="online",
#             patient_schedule_date_and_time=f"{slot.slot_start_time} - {slot.slot_end_time}"
#         )

#         print("appointmentllllll",appointment)

#         # Mark slot as booked
#         slot.is_booked = True
#         slot.save()

#         return Response({
#             "success": True,
#             "appointment_code": appointment.code,
#             "slot_code": slot.code
#         }, status=status.HTTP_201_CREATED)


class BookAppointmentsAPIView(APIView):
    def post(self, request):
        try:
            data = request.data
            print("== Incoming Payload ==", data)

            # Validate doctor and slot
            doctor = get_object_or_404(DoctorTableLive, code=data.get("doctor_code"))
            slot = get_object_or_404(DoctorSlotTableLive, code=data.get("slot_code"))

            # If slot is already booked
            if slot.is_booked:
                return Response(
                    {"error": "This slot is already booked."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Create booked appointment
            appointment = BookedAppointmentsLive.objects.create(
                code=generate_random_id("PID"),
                branch=doctor.branch,
                admin=(
                    request.user.username
                    if request.user.is_authenticated
                    else "offline_admin"
                ),
                first_name=data.get("first_name"),
                middle_name=data.get("middle_name", ""),
                last_name=data.get("last_name", ""),
                patient_age=data.get("patient_age"),
                patient_gender=data.get("patient_gender"),
                patient_mobile_number=data.get("patient_mobile_number"),
                patient_email_id=data.get("patient_email_id"),
                patient_appointment_date=data.get("patient_appointment_date"),
                payment_type=data.get("payment_type", "offline"),
                patient_status="offline",
                doctor_name=doctor,
                slot_booking=slot,
            )

            # Mark slot as booked
            slot.is_booked = True
            slot.save()

            return Response(
                {
                    "message": "Appointment booked successfully",
                    "appointment_code": appointment.code,
                },
                status=status.HTTP_201_CREATED,
            )

        except Exception as e:
            print("== Error in OfflineBookAppointmentAPIView ==", str(e))
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def logout_with_jwt(request):
    if request.method == "POST":
        try:
            # Clear session tokens
            request.session.flush()

            return JsonResponse(
                {"status": "success", "message": "Logged out successfully"}, status=200
            )

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=500)

    return JsonResponse(
        {"status": "error", "message": "Only POST method is allowed"}, status=405
    )


from .serializers import *
from rest_framework.decorators import (
    api_view,
    permission_classes,
    authentication_classes,
)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
@authentication_classes([JWTAuthentication])
def patient_get(request):
    try:
        print("hlooooooooooooooooooooooooooo")
        user = request.user
        # Retrieve patient record based on user ID and branch
        patient = PatientsRegistrationsAllInOneLive.objects.filter(
            patient_id=user.id, branch=user.branch
        ).first()
        print("patient===================", patient)
        if patient:
            serializer = PatientsRegistrationsAllInOneLiveViewSerializer(patient)
            return Response({"data": serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response({"data": None}, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# views.py
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.response import Response
from rest_framework import status
import json


class ChangePasswordAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data
        old_password = data.get("old_password")
        new_password = data.get("new_password")

        if not old_password or not new_password:
            return Response(
                {
                    "status": "error",
                    "message": "Both old and new passwords are required",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = request.user

        if not user.check_password(old_password):
            return Response(
                {"status": "error", "message": "Old password is incorrect"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user.set_password(new_password)
        user.save()

        return Response(
            {"status": "success", "message": "Password changed successfully"},
            status=status.HTTP_200_OK,
        )


import random

from rest_framework.permissions import AllowAny
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import get_user_model
from .models import PasswordResetOTP

User = get_user_model()


def generate_otp():
    return str(random.randint(100000, 999999))


# Step 1: Send OTP
class SendOTPAPIView(APIView):
    permission_classes = [AllowAny]
    print("hloo")

    def post(self, request):
        email = request.data.get("email")
        if not email:
            return Response({"error": "Email is required"}, status=400)

        try:
            user = User.objects.get(email=email)
            print("user---", user)
        except User.DoesNotExist:
            return Response({"error": "Email not registered"}, status=404)

        otp = generate_otp()
        PasswordResetOTP.objects.create(user=user, otp=otp)

        company_name = (
            user.branch.company.name
            if user.branch and user.branch.company
            else "Our Company"
        )
        user_name = user.first_name or user.email

        send_mail(
            subject="Your OTP for Password Reset",
            message=f"""Dear {user_name},

We received a request to reset your password.

Your One-Time Password (OTP) for password reset is: *{otp}*

Please enter this OTP on the password reset screen to proceed. This code is valid for the next 10 minutes. Do not share this OTP with anyone for security reasons.

If you did not request this, please ignore this message or contact support.

Thank you,  
{company_name}""",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False,
        )

        return Response({"message": "OTP sent to your email"}, status=200)


# Step 2: Verify OTP
class VerifyOTPAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get("email")
        otp = request.data.get("otp")

        if not email or not otp:
            return Response({"error": "Email and OTP required"}, status=400)

        try:
            user = User.objects.get(email=email)
            otp_entry = PasswordResetOTP.objects.filter(user=user, otp=otp).latest(
                "created_at"
            )
        except (User.DoesNotExist, PasswordResetOTP.DoesNotExist):
            return Response({"error": "Invalid OTP or Email"}, status=400)

        return Response({"message": "OTP verified successfully"}, status=200)


# Step 3: Reset Password
class ResetPasswordAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get("email")
        otp = request.data.get("otp")
        new_password = request.data.get("new_password")

        if not all([email, otp, new_password]):
            return Response(
                {"error": "Email, OTP and New Password are required"}, status=400
            )

        try:
            user = User.objects.get(email=email)
            otp_entry = PasswordResetOTP.objects.filter(user=user, otp=otp).latest(
                "created_at"
            )
        except (User.DoesNotExist, PasswordResetOTP.DoesNotExist):
            return Response({"error": "Invalid OTP or Email"}, status=400)

        user.set_password(new_password)
        user.save()

        # Optional: Clean up OTPs
        PasswordResetOTP.objects.filter(user=user).delete()

        return Response({"message": "Password updated successfully"}, status=200)


from rest_framework_simplejwt.authentication import JWTAuthentication

from .models import PatientFeedbackLive
from .serializers import (
    PatientFeedbackLiveSerializer,
    PatientFeedbackLiveSerializerView,
)


class PatientFeedbackListCreateAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        feedbacks = PatientFeedbackLive.objects.filter(is_deactivate=False)
        serializer = PatientFeedbackLiveSerializerView(feedbacks, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create feedback entries"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id  # PF = Patient Feedback
        data["feedback_id"] = generate_random_id("FB")
        data["created_by_id"] = request.user.id

        serializer = PatientFeedbackLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PatientFeedbackRetrieveUpdateDeleteAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PatientFeedbackLive.objects.get(code=code, is_deactivate=False)
        except PatientFeedbackLive.DoesNotExist:
            return None

    def get(self, request, code):
        feedback = self.get_object(code)
        if feedback:
            serializer = PatientFeedbackLiveSerializerView(feedback)
            return Response(serializer.data)
        return Response(
            {"error": "Feedback not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update feedback"},
                status=status.HTTP_403_FORBIDDEN,
            )

        feedback = self.get_object(code)
        if feedback:
            data = request.data.copy()
            data["updated_by_id"] = request.user.id
            serializer = PatientFeedbackLiveSerializer(
                feedback, data=request.data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"error": "Feedback not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete feedback"},
                status=status.HTTP_403_FORBIDDEN,
            )

        feedback = self.get_object(code)
        if feedback:
            feedback.is_deactivate = True
            feedback.save()
            return Response(
                {"message": "Feedback deactivated successfully"},
                status=status.HTTP_200_OK,
            )
        return Response(
            {"error": "Feedback not found"}, status=status.HTTP_404_NOT_FOUND
        )


from clinical_management.serializers import *
from clinical_management.models import *
from rest_framework.parsers import MultiPartParser, FormParser


class EmrInfoRecordLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get(self, request):
        records = EmrInfoRecordLive.objects.filter(
            branch=request.user.branch, is_deactivate=False
        )
        serializer = EmrInfoRecordLiveSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("EMR")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        if "medical_record_file" in request.FILES:
            data["medical_record_file"] = request.FILES["medical_record_file"]

        serializer = EmrInfoRecordLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmrInfoRecordLiveRetrieveUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_object(self, code, branch):
        return EmrInfoRecordLive.objects.filter(
            code=code, branch=branch, is_deactivate=False
        ).first()

    def get(self, request, code):
        record = self.get_object(code, request.user.branch)
        if record:
            serializer = EmrInfoRecordLiveSerializer(record)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(
            {"error": "EMR record not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, code):
        record = self.get_object(code, request.user.branch)
        if not record:
            return Response(
                {"error": "EMR record not found"}, status=status.HTTP_404_NOT_FOUND
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        if "medical_record_file" in request.FILES:
            data["medical_record_file"] = request.FILES["medical_record_file"]

        serializer = EmrInfoRecordLiveSerializer(record, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code, request.user.branch)
        if not record:
            return Response(
                {"error": "EMR record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        record.is_deactivate = True
        record.save()
        return Response(
            {"message": "EMR record deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


class PatientVisitMainsLiveList(ListAPIView):
    queryset = PatientVisitMainsLive.objects.all()
    serializer_class = PatientVisitMainsLiveSerializerView
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]


from rest_framework import status, permissions

from .serializers import DepartmentMasterLiveSerializer


class DepartmentMasterLiveListCreateAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]  # or use AllowAny if no auth

    def get(self, request):
        queryset = ClinicalDepartmentLive.objects.all()
        serializer = ClinicalDepartmentLiveSerializer(
            queryset, many=True, context={"request": request}
        )
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create departments"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["created_by_id"] = request.user.id
        print("datallll", data)
        data["code"] = generate_random_id("ABC")

        serializer = ClinicalDepartmentLiveSerializer(
            data=data, context={"request": request}
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class DepartmentRetrieveAPIView(RetrieveAPIView):
#     queryset = DepartmentMasterLive.objects.filter(is_deactivate=False)
#     serializer_class = DepartmentMasterLiveSerializer
#     lookup_field = 'code'


def department_payment_view(request):
    code = request.GET.get("code")
    print("code5555555", code)

    department = get_object_or_404(
        ClinicalDepartmentLive, code=code, is_deactivate=False
    )
    print("===department==", department)
    return render(request, "pay.html", {"clinical_department": department})


@api_view(["GET"])
def verify_department_with_token(request):
    code = request.GET.get("code")
    pk = request.GET.get("pk")

    if not code or not pk:
        return Response(
            {"error": "Department code and pk are required"},
            status=status.HTTP_400_BAD_REQUEST,
        )

    try:
        department = DepartmentMasterLive.objects.get(
            code=code, pk=pk, is_deactivate=False
        )

        # Generate JWT token with 5-minute expiry
        token = AccessToken()
        token.set_exp(from_time=timezone.now(), lifetime=timedelta(minutes=5))

        # Optional: add custom claims if needed
        token["department_code"] = department.code
        token["department_pk"] = department.pk

        return Response(
            {
                "status": "valid",
                "department": {
                    "code": department.code,
                    "pk": department.pk,
                    "name": department.department_name,
                    "description": department.description,
                    "branch": department.branch.name if department.branch else None,
                },
                "access_token": str(token),
                "expires_in": "5 minutes",
            },
            status=status.HTTP_200_OK,
        )

    except DepartmentMasterLive.DoesNotExist:
        return Response(
            {"status": "invalid", "error": "Department not found or deactivated"},
            status=status.HTTP_404_NOT_FOUND,
        )


@csrf_exempt
def scan_qr_department(request):
    token = request.GET.get("token")
    if not token:
        return JsonResponse({"error": "Token not provided"}, status=400)

    try:
        department = ClinicalDepartmentLive.objects.get(qr_token=token)
        request.session["clinical_department"] = (
            department.pk
        )  # Optional if needed later

        # You can pass department details to the template
        return render(
            request,
            "pay.html",
            {
                "clinical_department": department.clinical_department,
                "department_code": department.code,
                "description": department.description,
            },
        )
    except ClinicalDepartmentLive.DoesNotExist:
        return JsonResponse({"error": "Invalid Department QR Code"}, status=404)


class DepartmentListAPIView(APIView):
    # permission_classes = [IsAuthenticated]  # Optional if needed

    def get(self, request):
        departments = ClinicalDepartmentLive.objects.filter(is_deactivate=False)
        print("departmentskkkkkkk", departments)
        serializer = ClinicalDepartmentLiveSerializer(
            departments, many=True, context={"request": request}
        )
        return Response(serializer.data)


# tamilapi
class DepartmentGetAPIView(APIView):
    # permission_classes = [IsAuthenticated]  # Optional if needed

    def get(self, request, pk):
        print("===pk===", pk)
        departments = ClinicalDepartmentLive.objects.get(pk=pk, is_deactivate=False)
        print("=departments=", departments)
        visit_mains = PatientVisitMainsLive.objects.filter(
            clinical_department=departments, is_deactivate=False
        ).last()
        print("===visit_mains===", visit_mains)
        triage_details = Triage.objects.filter(visit_id=visit_mains).last()
        print("===triage_details===", triage_details)
        traige_serializer = TriageViewSerializer(triage_details)
        print("===traige_serializer===", traige_serializer.data)
        serializer = ClinicalDepartmentLiveSerializerView(departments)
        data = {"department": serializer.data, "triage": traige_serializer.data}
        return Response(data, status=status.HTTP_200_OK)


class WingListCreateAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        wings = WingMasterLive.objects.filter(is_deactivate=False)
        serializer = WingMasterLiveSerializer(wings, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create wings"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        serializer = WingMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WingRetrieveUpdateDeleteAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(WingMasterLive, code=code)

    def get(self, request, code):
        wing = self.get_object(code)
        serializer = WingMasterLiveSerializer(wing)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update wings"},
                status=status.HTTP_403_FORBIDDEN,
            )

        wing = self.get_object(code)
        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        serializer = WingMasterLiveSerializer(wing, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete wings"},
                status=status.HTTP_403_FORBIDDEN,
            )

        wing = self.get_object(code)
        wing.is_deactivate = True
        wing.save()
        return Response(
            {"message": "Wing deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


# class wingListAPIView(APIView):
#     # permission_classes = [IsAuthenticated]  # Optional if needed

#     def get(self, request):
#         wingss = WingMasterLive.objects.filter(is_deactivate=False)
#         serializer = WingMasterLiveSerializer(wingss, many=True, context={"request": request})
#         return Response(serializer.data)


class WingLiveAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Uncomment if authentication is needed

    def get(self, request):
        # Get all active wings (not deactivated)
        wings = WingMasterLive.objects.filter(is_deactivate=False)
        print("=== Retrieved wings ===", wings.count())  # Debug print

        # Serialize the data
        serializer = WingMasterLiveSerializerView(wings, many=True)

        return Response(serializer.data)


# floor
class FloorLiveAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Uncomment if authentication is needed

    def get(self, request):
        # Get all active wings (not deactivated)
        wings = FloorMasterLive.objects.filter(is_deactivate=False)
        print("=== Retrieved wings ===", wings.count())  # Debug print

        # Serialize the data
        serializer = FloorMasterLiveSerializerView(wings, many=True)

        return Response(serializer.data)


class FloorListCreateAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    print("-=-===-==-its comming-=-=-")

    def get(self, request):
        floors = FloorMasterLive.objects.filter(is_deactivate=False)
        serializer = FloorMasterLiveSerializer(floors, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create floors"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id
        print("=data====", data)
        serializer = FloorMasterLiveAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("==serializer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FloorRetrieveUpdateDeleteAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(FloorMasterLive, code=code)

    def get(self, request, code):
        floor = self.get_object(code)
        serializer = FloorMasterLiveSerializer(floor)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update floors"},
                status=status.HTTP_403_FORBIDDEN,
            )

        floor = self.get_object(code)
        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        serializer = FloorMasterLiveSerializer(floor, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete floors"},
                status=status.HTTP_403_FORBIDDEN,
            )

        floor = self.get_object(code)
        floor.is_deactivate = True
        floor.save()
        return Response(
            {"message": "Floor deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


# room api


class RoomnumbersiveAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Uncomment if authentication is needed

    # a=RoomMasterLive.objects.all()
    # print("=================kkk",a)
    def get(self, request):
        # Get all active wings (not deactivated)
        rooms = RoomMasterLive.objects.filter(is_deactivate=False)
        print("=== Retrieved wings ===", rooms.count())  # Debug print

        # Serialize the data
        serializer = RoomMasterLiveSerializerView(rooms, many=True)
        print("serializer----", serializer.data)
        return Response(serializer.data)


class RoomNumberListCreateAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        rooms = RoomNumberMasterLive.objects.filter(is_deactivate=False)
        serializer = RoomNumberMasterLiveSerializer(rooms, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create room numbers"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        serializer = RoomNumberMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RoomNumberRetrieveUpdateDeleteAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(RoomNumberMasterLive, code=code)

    def get(self, request, code):
        room = self.get_object(code)
        serializer = RoomNumberMasterLiveSerializer(room)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update room numbers"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        room = self.get_object(code)
        serializer = RoomNumberMasterLiveSerializer(
            room, data=request.data, partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete room numbers"},
                status=status.HTTP_403_FORBIDDEN,
            )

        room = self.get_object(code)
        room.is_deactivate = True
        room.save()
        return Response(
            {"message": "Room number deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


# 30/06 tamil


class WingListView(APIView):
    def get(self, request):
        queryset = WingMasterLive.objects.all()
        serializer = WingMasterLiveSerializer(queryset, many=True)
        return Response(serializer.data)


class FloorByWingView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        print("===code===")
        floors = FloorMasterLive.objects.filter(wing_name_id=code)
        print("floorsdddd", floors)
        serializer = FloorMasterLiveSerializer(floors, many=True)
        return Response(serializer.data)


class RoomByFloorView(APIView):
    def get(self, request, code):
        rooms = RoomMasterLive.objects.filter(floor_name_id=code)
        print("rooms======", rooms)
        serializer = RoomMasterLiveSerializer(rooms, many=True)
        return Response(serializer.data)


# class TriageListAPIView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         triages = Triage.objects.filter(uhid__patient_id=request.user).last()
#         print('=triages=',triages)
#         serializer = TriageViewSerializer(triages)
#         return Response(serializer.data)


class TriageListGetDrAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            doctor_obj = DoctorTableLive.objects.get(user=request.user)
        except DoctorTableLive.DoesNotExist:
            return Response(
                {"error": "Doctor not found"}, status=status.HTTP_404_NOT_FOUND
            )

        # 1. Booked Appointments Count
        triages = Triage.objects.filter(visit_id__doctor=doctor_obj)
        if not triages:
            return Response(
                {"message": "No triages found for this doctor"},
                status=status.HTTP_204_NO_CONTENT,
            )
        serializer = TriageViewSerializer(triages, many=True)

        booked_appointments_count = BookedAppointmentsLive.objects.filter(
            doctor_name=doctor_obj, is_deactivate=False
        ).count()

        # 2. Visits Assigned
        visits_qs = PatientVisitMainsLive.objects.filter(
            doctor=doctor_obj, is_deactivate=False
        )
        total_visits = visits_qs.count()

        # 3. Visit Status Count
        visit_status_count = visits_qs.values("visit_status").annotate(
            count=Count("code")
        )

        # 4. Doctor Fees Revenue (from PatientVisitMains)
        revenue = (
            visits_qs.aggregate(
                total_fee=Sum("doctor__doctor_fee") + Sum("doctor__doctor_online_fee")
            )["total_fee"]
            or 0
        )

        # 5. Consultations by Type (offline/online from BookedAppointments)
        consultation_type_count = (
            BookedAppointmentsLive.objects.filter(
                doctor_name=doctor_obj, is_deactivate=False
            )
            .values("payment_type")
            .annotate(count=Count("code"))
        )

        data = {
            "doctor": doctor_obj.doctor_name,
            "serializer": serializer.data,
            "booked_appointments_count": booked_appointments_count,
            "total_visits": total_visits,
            "visit_status_count": visit_status_count,
            "total_revenue": revenue,
            "consultations_by_type": consultation_type_count,
        }

        return Response(data, status=status.HTTP_200_OK)


class Patient_TriageGetAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        print("=code=", code)
        data = PatientsRegistrationsAllInOneLive.objects.get(uhid=code)
        visit = PatientVisitMainsLive.objects.filter(uhid=data).last()
        print("=visit==", visit)
        triages = Triage.objects.filter(visit_id=visit).last()
        print("=triages=", triages)
        serializer = TriageViewSerializer(triages)
        return Response(serializer.data)


class DepartmentDoctorRetrieveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ClinicalDepartmentLive.objects.get(code=code)
        except ClinicalDepartmentLive.DoesNotExist:
            return None

    def get(self, request, code):
        department = self.get_object(code)
        if department:
            doctors = DoctorTableLive.objects.filter(
                cleanical_department=department, is_deactivate=False
            )
            serializer = DoctorTableLiveSerializerView(doctors, many=True)
            # serializer = DoctorTableLiveSerializerView(doctor)
            return Response(serializer.data)
        return Response({"error": "Doctor not found"}, status=status.HTTP_404_NOT_FOUND)


class DepartmentWithDoctorAvailableAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        departments = ClinicalDepartmentLive.objects.filter(is_deactivate=False)

        if not departments.exists():
            return Response(
                {"error": "No departments found"}, status=status.HTTP_404_NOT_FOUND
            )

        # Map department id to list of doctors
        doctor_map = defaultdict(list)
        doctors = DoctorTableLive.objects.filter(is_deactivate=False)

        for doctor in doctors:
            if doctor.cleanical_department_id:
                doctor_map[doctor.cleanical_department_id].append(doctor)

        response_data = []

        for department in departments:
            department_doctors = doctor_map.get(department.code, [])
            department_serialized = ClinicalDepartmentLiveSerializer(department).data
            doctor_serialized = DoctorTableLiveSerializerView(
                department_doctors, many=True
            ).data

            response_data.append(
                {
                    "department": department_serialized,
                    "doctors": doctor_serialized,
                    "doctor_count": len(department_doctors),
                    "doctor_count_display": f"{len(department_doctors)} doctors available",
                }
            )

        return Response(response_data, status=status.HTTP_200_OK)


class DashboardView(APIView):
    def get(self, request):
        branch = request.user.branch
        today = timezone.now().date()

        # 1. Total Patients
        patient_count = PatientsRegistrationsAllInOneLive.objects.filter(
            is_deactivate=False, branch=branch
        ).count()
        # 2. Today patients
        patient_count_today = PatientsRegistrationsAllInOneLive.objects.filter(
            created_at__date=today, is_deactivate=False, branch=branch
        ).count()

        # 3. Last 5 patients
        last_five_patients = PatientsRegistrationsAllInOneLive.objects.filter(
            is_deactivate=False, branch=branch
        ).order_by("-created_at")[:5]

        last_five_patients_serialized = PatientsRegistrationsAllInOneLiveSerializer(
            last_five_patients, many=True
        ).data

        # 4. Today booked appointments
        today_appointments = BookedAppointmentsLive.objects.filter(
            patient_appointment_date=today, is_deactivate=False, branch=branch
        ).count()

        # 5. Active doctors
        active_doctors = DoctorTableLive.objects.filter(
            is_deactivate=False, branch=branch
        ).count()

        # 6. Pending triage approvals
        pending_triage = Triage.objects.filter(
            approval_status="pending", is_deactivate=False, branch=branch
        ).count()

        data = {
            "patient_count": patient_count,
            "patient_count_today": patient_count_today,
            "last_five_patients": last_five_patients_serialized,
            "today_appointments": today_appointments,
            "active_doctors": active_doctors,
            "pending_triage": pending_triage,
        }
        return Response(data)


# checkkkkkkkkkkkkkkkkkkkkkkkkbocood

# class LabTestOrderLiveListCreateView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         orders = LabTestOrderLive.objects.filter(is_deactivate=False)
#         print('orderspppppppp',orders)
#         serializer = LabTestOrderLiveSerializer(orders, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data = request.data.copy()

#         data['code'] = generate_random_id('ABC')
#         data['branch'] = request.user.branch.id
#         data['created_by_id'] = request.user.id

#         patient_id = request.data.get('patient_id')
#         patient = PatientsRegistrationsAllInOneLive.objects.filter(patient_id=patient_id).last()
#         print("patientoooooo",patient)
#         if patient is None:
#             return Response({"error": "Patient not found"}, status=status.HTTP_400_BAD_REQUEST)
#         data['uhid'] = patient.pk

#         doctor_name = request.data.get('doctor_name')

#         doctor_obj = None
#         if doctor_name:
#             doctor_obj = DoctorTableLive.objects.filter(doctor_name=doctor_name).first()
#             print("doctor_namekkkkkkkkk",doctor_obj)
#             if doctor_obj is None:
#                 # Create new doctor if not exists
#                 doctor_data = {
#                     'code': generate_random_id('DOC'),
#                     'branch': request.user.branch.id,
#                     'doctor_name': doctor_name,
#                     'created_by_id': request.user.id
#                 }
#                 doctor_serializer = DoctorTableLiveSerializer(data=doctor_data)
#                 if doctor_serializer.is_valid():
#                     doctor_obj = doctor_serializer.save()
#                     data['doctor_name'] = doctor_obj.pk
#                 else:
#                     return Response(doctor_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#             else:
#                 data['doctor_name'] = doctor_obj.pk


#         serializer = LabTestOrderLiveSerializer(data=data)
#         print('serializerppppppp',serializer)
#         if serializer.is_valid():
#             lab_test_order=serializer.save()

#             # Now create LabPendingInvestigationLive record
#             pending_data = {
#                 'code': generate_random_id('ABC'),
#                 'branch': request.user.branch.id,
#                 'ptid': patient.uhid,  # Using patient's UHID as ptid
#                 'uhid': patient.pk,
#                 'select_test': lab_test_order.pk,
#                 'doctor_name': doctor_obj.pk if doctor_obj else None,
#                 'outsource': data.get('outsource', False),
#                 'investigation_status': 'waiting',
#                 'created_by_id': request.user.id
#             }

#             pending_serializer = LabPendingInvestigationLiveSerializer(data=pending_data)
#             if pending_serializer.is_valid():
#                 pending_serializer.save()
#                 return Response({
#                     'lab_test_order': serializer.data,
#                     'pending_investigation': pending_serializer.data
#                 }, status=status.HTTP_201_CREATED)
#             else:
#                 # If pending investigation fails, delete the created lab test order
#                 lab_test_order.delete()
#                 return Response(pending_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NewPatientsTodayView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()

        all_patients = PatientsRegistrationsAllInOneLive.objects.all()

        triaged_patients = Triage.objects.filter(triage_date=today).values_list(
            "uhid_id", flat=True
        )

        visited_patients = PatientVisitMainsLive.objects.filter(
            visit_date_time__date=today
        ).values_list("uhid_id", flat=True)

        # FIX: use code instead of id
        new_patients = all_patients.exclude(code__in=triaged_patients).exclude(
            code__in=visited_patients
        )

        serializer = PatientsLiveSerializer2(new_patients, many=True)

        return Response(serializer.data)


class PaymentBillsAPIView(APIView):
    permission_classes = [IsAuthenticated]  # optional, only for logged-in users

    def get(self, request):
        # Filter bills with payment_status = 'pending'
        pending_bills = OpdBillingMainLive.objects.all()
        print("hhhhhhhhrrrrrrrhhhhhhh", pending_bills)
        # Serialize the queryset
        serializer = OpdBillingMainLiveViewSerializer1(pending_bills, many=True)

        return Response(
            {
                "status": "success",
                "count": pending_bills.count(),
                "data": serializer.data,
            }
        )


class PendingPaymentBillsAPIView(APIView):
    permission_classes = [IsAuthenticated]  # optional, only for logged-in users

    def get(self, request):
        print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
        branch = request.user.branch
        print("###########################################################", branch)
        # Filter bills with payment_status = 'pending'
        pending_bills = OpdBillingMainLive.objects.filter(
            payment_status="pending", is_deactivate=False, branch=branch
        )
        print("hhhhhhhhhhhhhhh", pending_bills)
        # Serialize the queryset
        serializer = OpdBillingMainLiveViewSerializer(pending_bills, many=True)

        return Response(
            {
                "status": "success",
                "count": pending_bills.count(),
                "data": serializer.data,
            }
        )


class PendingPaymentBillSingleAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        bill = OpdBillingMainLive.objects.filter(code=code).last()
        if not bill:
            return Response(
                {"status": "error", "message": "Bill not found"}, status=404
            )

        # Sub bills
        sub_bills = OpdBillingSubLive.objects.filter(bill_no=bill).values(
            "service_name__service_service__service_name",
            "service_charge",
            "quantity",
            "discount",
            "payable_amount",
            "net_amount",
        )

        # Patient Info
        patient = {
            "first_name": bill.uhid.first_name if bill.uhid else "",
            "last_name": bill.uhid.last_name if bill.uhid else "",
            "uhid": bill.uhid.uhid if bill.uhid else "",
            "gender": (
                str(bill.uhid.gender) if getattr(bill.uhid, "gender", None) else ""
            ),
            "patient_phone": bill.uhid.patient_phone if bill.uhid else "",
            "address": bill.uhid.address if bill.uhid else "",
            "city": str(bill.uhid.city) if getattr(bill.uhid, "city", None) else "",
            "state": str(bill.uhid.state) if getattr(bill.uhid, "state", None) else "",
            "pin_code": bill.uhid.pin_code if bill.uhid else "",
        }

        # Insurance Scheme Details (Derived from first service line tariff)
        insurance_company = ""
        scheme_name = ""
        copay_type = ""
        copay_value = 0

        # take first sub service to detect corporate scheme
        first_service = (
            OpdBillingSubLive.objects.filter(bill_no=bill)
            .select_related(
                "service_name__tariff_name__InsuranceSchemeMaster__insurance_name"
            )
            .first()
        )

        if first_service:
            tariff = first_service.service_name.tariff_name
            scheme = tariff.InsuranceSchemeMaster if tariff else None

            if scheme:
                insurance_company = scheme.insurance_name.corporate_name
                scheme_name = scheme.scheme_name
                copay_type = scheme.copay_type
                copay_value = scheme.copay_value
        print("====insurance_company===", copay_type, copay_value)
        # Visit Info
        visit = {
            "visit_date_time": bill.visit_no.visit_date_time if bill.visit_no else "",
            "doctor": (
                str(bill.visit_no.doctor)
                if getattr(bill.visit_no, "doctor", None)
                else ""
            ),
            "visit_id": (
                str(bill.visit_no.visit_id)
                if getattr(bill.visit_no, "visit_id", None)
                else ""
            ),
        }

        # Insurance Section
        insurance = {
            "company_name": insurance_company,
            "scheme_name": scheme_name,
            "copay_type": copay_type,
            "copay_value": copay_value,
            "claim_status": bill.claim_status or "Not submitted",
            "insurance_payable": float(bill.insurance_amt or 0.0),
            "patient_payable": float(bill.paid_amount or 0.0),
            "patient_due": float(bill.outstanding_amount or 0.0),
        }

        bill_data = {
            "bill_no": bill.bill_no,
            "bill_date_time": bill.bill_date_time,
            "bill_status": bill.bill_status,
            "payment_status": bill.payment_status,
            "net_amount": bill.net_amount,
            "paid_amount": bill.paid_amount,
            "outstanding_amount": bill.outstanding_amount,
            "uhid": patient,
            "visit_no": visit,
            "insurance": insurance,
            "sub_bills": list(sub_bills),
        }

        return Response({"status": "success", "data": bill_data})


class GetAllPaymentBillsAPIView(APIView):
    permission_classes = [IsAuthenticated]  # optional, only for logged-in users

    def get(self, request):
        # Filter bills with payment_status = 'pending'
        pending_bills = OpdBillingMainLive.objects.filter(payment_status="pending")
        print("hhhhhhhhhhhhhhh", pending_bills)
        # Serialize the queryset
        serializer = OpdBillingMainLiveViewSerializer(pending_bills, many=True)

        partial = OpdBillingMainLive.objects.filter(payment_status="partial")
        print("hhhhhhhhhhhhhhh", pending_bills)
        # Serialize the queryset
        partial = OpdBillingMainLiveViewSerializer(partial, many=True)

        complete = OpdBillingMainLive.objects.filter(payment_status="complete")
        print("hhhhhhhhhhhhhhh", pending_bills)
        # Serialize the queryset
        complete = OpdBillingMainLiveViewSerializer(complete, many=True)
        data = {
            "pending": serializer.data,
            "partial": partial.data,
            "complete": complete.data,
        }
        return Response(
            {
                "status": "success",
                "count": pending_bills.count(),
                "partial_count": partial.count(),
                "complete_count": complete.count(),
                "data": data,
            }
        )


from django.db import transaction
import traceback

# class OpdPaymentCreateView(APIView):
#     def post(self, request, code):
#         try:
#             with transaction.atomic():
#                 payment_amount = float(request.data.get("payment_amount", 0))
#                 mode_type_id = request.data.get("mode_type")
#                 print("mooooooooooo",mode_type_id)
#                 # Get Bill
#                 bill = OpdBillingMainLive.objects.select_for_update().get(code=code)

#                 # Update bill amounts
#                 bill.paid_amount += payment_amount
#                 bill.outstanding_amount = bill.net_amount - bill.paid_amount

#                 # Set payment status
#                 if bill.outstanding_amount <= 0:
#                     bill.payment_status = "paid"
#                 elif bill.paid_amount > 0:
#                     bill.payment_status = "partially_paid"
#                 else:
#                     bill.payment_status = "pending"

#                 bill.save()

#                 # Get mode object
#                 mode_type_obj = PaymentModeLive.objects.get(code=mode_type_id)

#                 # Prepare extra fields
#                 bank_no = request.data.get("bank_no")
#                 card_no = request.data.get("card_no")
#                 card_holder_name = request.data.get("card_holder_name")
#                 ref_number = request.data.get("ref_number")
#                 receiving_bank_name = request.data.get("receiving_bank_name")
#                 paid_by = request.data.get("paid_by")

#                 # Create Payment
#                 payment = OpdPaymentLive.objects.create(
#                     code=generate_random_id('PAY'),
#                     branch=bill.branch,
#                     uhid=bill.uhid,
#                     visit_no=bill.visit_no,
#                     bill_no=bill,
#                     mode_type=mode_type_obj,
#                     net_amount=bill.net_amount,
#                     paid_amount=payment_amount,
#                     outstanding_amount=bill.outstanding_amount,
#                     bank_no=bank_no if mode_type_obj.payment_mode  == "BANK" else None,
#                     receiving_bank_name=receiving_bank_name if mode_type_obj.payment_mode == "BANK" else None,
#                     card_no=card_no if mode_type_obj.payment_mode == "CARD" else None,
#                     card_holder_name=card_holder_name if mode_type_obj.payment_mode == "CARD" else None,
#                     ref_number=ref_number if mode_type_obj.payment_mode in ["UPI", "CARD"] else None,
#                     paid_by=paid_by,
#                     receipt_no=generate_random_id('REC'),
#                     payment_type=mode_type_obj.payment_mode,
#                 )

#                 # Update visit payment status also
#                 visit = PatientVisitMainsLive.objects.get(code=bill.visit_no.code)
#                 visit.payment_status = bill.payment_status
#                 visit.save()

#                 return Response({
#                     "message": "Payment successful",
#                     "payment_id": payment.code,
#                     "mode_type": mode_type_obj.payment_mode,
#                     "bill_status": bill.payment_status,
#                     "paid_amount": bill.paid_amount,
#                     "outstanding_amount": bill.outstanding_amount
#                 }, status=status.HTTP_201_CREATED)

#         except OpdBillingMainLive.DoesNotExist:
#             return Response({"error": "Bill not found"}, status=status.HTTP_404_NOT_FOUND)
#         except Exception as e:
#             print("Payment API Error:", e)   # <-- add this
#             return Response({
#                 "error": str(e),
#                 "traceback": traceback.format_exc()
#             }, status=status.HTTP_400_BAD_REQUEST)


class OpdPaymentCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, code):
        try:
            with transaction.atomic():
                payment_amount = float(request.data.get("payment_amount", 0))
                mode_type_id = request.data.get("mode_type")

                bill = OpdBillingMainLive.objects.select_for_update().get(code=code)

                # reduce only patient outstanding (co-pay)
                bill.paid_amount = bill.paid_amount + payment_amount
                bill.outstanding_amount = max(
                    bill.outstanding_amount - payment_amount, 0
                )

                # patient fully paid?
                patient_done = bill.outstanding_amount <= 0

                # insurance completed?
                insurance_done = bill.claim_status in ["approved", "paid"]

                # Set payment status
                if patient_done and insurance_done:
                    bill.payment_status = "paid"
                elif patient_done:
                    bill.payment_status = "insurance_pending"
                elif bill.paid_amount > 0:
                    bill.payment_status = "partially_paid"
                else:
                    bill.payment_status = "pending"

                bill.save()

                mode_type_obj = PaymentModeLive.objects.get(code=mode_type_id)

                payment = OpdPaymentLive.objects.create(
                    code=generate_random_id("PAY"),
                    branch=bill.branch,
                    uhid=bill.uhid,
                    visit_no=bill.visit_no,
                    bill_no=bill,
                    mode_type=mode_type_obj,
                    net_amount=bill.net_amount,
                    paid_amount=payment_amount,
                    outstanding_amount=bill.outstanding_amount,
                    bank_no=(
                        request.data.get("bank_no")
                        if mode_type_obj.payment_mode == "BANK"
                        else None
                    ),
                    receiving_bank_name=(
                        request.data.get("receiving_bank_name")
                        if mode_type_obj.payment_mode == "BANK"
                        else None
                    ),
                    card_no=(
                        request.data.get("card_no")
                        if mode_type_obj.payment_mode == "CARD"
                        else None
                    ),
                    card_holder_name=(
                        request.data.get("card_holder_name")
                        if mode_type_obj.payment_mode == "CARD"
                        else None
                    ),
                    ref_number=(
                        request.data.get("ref_number")
                        if mode_type_obj.payment_mode in ["UPI", "CARD"]
                        else None
                    ),
                    paid_by=request.data.get("paid_by"),
                    receipt_no=generate_random_id("REC"),
                    payment_type=mode_type_obj.payment_mode,
                )

                visit = PatientVisitMainsLive.objects.get(code=bill.visit_no.code)
                visit.payment_status = bill.payment_status
                visit.save()

                return Response(
                    {
                        "message": "Payment successful",
                        "payment_id": payment.code,
                        "bill_status": bill.payment_status,
                        "paid_amount": bill.paid_amount,
                        "outstanding_amount": bill.outstanding_amount,
                    },
                    status=201,
                )

        except OpdBillingMainLive.DoesNotExist:
            return Response({"error": "Bill not found"}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=400)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum, Count


class BillingDashboardAPIView(APIView):
    def get(self, request):
        branch = request.user.branch
        try:
            stats = OpdBillingMainLive.objects.filter(
                is_deactivate=False, branch=branch
            ).aggregate(
                total_billing=Sum("net_amount"),
                paid_amount=Sum("paid_amount"),
                pending_amount=Sum("outstanding_amount"),
                total_bills=Count("code"),  # or Count('code')
            )

            # Handle None values (when no bills exist)
            stats = {k: v if v is not None else 0 for k, v in stats.items()}

            return Response(
                {
                    "total_billing": stats["total_billing"],
                    "paid_amount": stats["paid_amount"],
                    "pending_amount": stats["pending_amount"],
                    "total_bills": stats["total_bills"],
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# Create + List
class PaymentModeLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PaymentModeLive.objects.filter(
            is_deactivate=False, branch=request.user.branch
        )
        print("recordskkkkkkkkk", len(records), request.user.branch)
        serializer = PaymentModeLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PaymentModeLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Retrieve + Update + Delete
class PaymentModeLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return PaymentModeLive.objects.get(pk=pk)
        except PaymentModeLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PaymentModeLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PaymentModeLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


def create_default_payment_modes(request):
    modes = [
        ("CASH", "Cash payment at counter"),
        ("CARD", "Credit/Debit card payment"),
        ("UPI", "Google Pay / PhonePe / PayTM / BHIM UPI"),
        ("BANK", "Direct bank transfer / cheque"),
    ]

    created, already = [], []

    for mode, desc in modes:
        obj, is_created = PaymentModeLive.objects.get_or_create(
            branch_id=1,
            code=generate_random_id("PMT"),
            payment_mode=mode,
            defaults={"description": desc},
        )
        if is_created:
            created.append(mode)
        else:
            already.append(mode)

    return JsonResponse(
        {
            "status": "success",
            "created": created,
            "already_exists": already,
        }
    )


# views.py
from django.http import JsonResponse
from django.shortcuts import get_object_or_404


def get_bill_details(request, bill_id):
    try:
        # Fetch the billing main record
        billing_main = get_object_or_404(OpdBillingMainLive, code=bill_id)

        # Patient details
        patient = billing_main.uhid
        patient_data = {
            "uhid": patient.uhid,
            "first_name": patient.first_name,
            "middle_name": patient.middle_name,
            "last_name": patient.last_name,
            "phone": patient.patient_phone,
            "email": patient.email,
        }

        # Visit details
        visit = billing_main.visit_no
        visit_data = {
            "visit_id": visit.visit_id if visit else None,
            "visit_date_time": visit.visit_date_time if visit else None,
        }

        # Billing main data
        billing_data = {
            "bill_no": billing_main.bill_no,
            "bill_date_time": billing_main.bill_date_time,
            "service_charge": billing_main.service_charge,
            "quantity": billing_main.quantity,
            "discount": billing_main.discount,
            "payable_amount": billing_main.payable_amount,
            "net_amount": billing_main.net_amount,
            "paid_amount": billing_main.paid_amount,
            "outstanding_amount": billing_main.outstanding_amount,
            "payment_status": billing_main.payment_status,
            # Insurance fields
            "insurance_amt": billing_main.insurance_amt,
            "claim_status": billing_main.claim_status,
            "claim_amt": billing_main.claim_amt,
            "paid_claim_amt": billing_main.paid_claim_amt,
            "lou_no": billing_main.lou_no,
            "claim_no": billing_main.claim_no,
            "batch_no": billing_main.batch_no,
        }

        # Billing sub-details
        billing_subs = OpdBillingSubLive.objects.filter(bill_no=billing_main)
        sub_data = []
        for sub in billing_subs:
            sub_data.append(
                {
                    "service_name": (
                        sub.service_name.service_service.service_name
                        if sub.service_name
                        else None
                    ),
                    "quantity": sub.quantity,
                    "service_charge": sub.service_charge,
                    "payable_amount": sub.payable_amount,
                    "net_amount": sub.net_amount,
                    "paid_amount": sub.paid_amount,
                    "outstanding_amount": sub.outstanding_amount,
                }
            )

        # Payment details
        payments = OpdPaymentLive.objects.filter(bill_no=billing_main)
        payment_data = []
        for pay in payments:
            payment_data.append(
                {
                    "payment_mode": (
                        pay.mode_type.payment_mode if pay.mode_type else None
                    ),
                    "paid_amount": pay.paid_amount,
                    "net_amount": pay.net_amount,
                    "outstanding_amount": pay.outstanding_amount,
                    "bank_no": pay.bank_no,
                    "card_no": pay.card_no,
                    "paid_by": pay.paid_by,
                    "ref_number": pay.ref_number,
                    "receipt_no": pay.receipt_no,
                }
            )

        # Combine everything
        data = {
            "patient": patient_data,
            "visit": visit_data,
            "billing_main": billing_data,
            "billing_subs": sub_data,
            "payments": payment_data,
        }
        print("dataaaaaaaa", data)
        return JsonResponse(data, safe=False)

    except Exception as e:
        print("Error fetching bill:", e)
        traceback.print_exc()
        return JsonResponse({"error": str(e)}, status=400)


# @api_view(['GET'])
# def get_bill_details(request, bill_id):
#     try:
#         billing_main = get_object_or_404(OpdBillingMainLive, code=bill_id)

#         # Patient
#         patient = billing_main.uhid
#         patient_data = {
#             "uhid": patient.uhid if patient else "",
#             "first_name": patient.first_name if patient else "",
#             "middle_name": patient.middle_name if patient else "",
#             "last_name": patient.last_name if patient else "",
#             "phone": patient.patient_phone if patient else "",
#             "email": patient.email if patient else "",

#         }

#         # Visit
#         visit = billing_main.visit_no
#         visit_data = {
#             "visit_id": visit.visit_id if visit else "",
#             "visit_date_time": visit.visit_date_time if visit else "",
#         }

#         # Billing Main (INSURANCE ADDED HERE)
#         billing_data = {
#             "bill_no": billing_main.bill_no,
#             "bill_date_time": billing_main.bill_date_time,
#             "service_charge": billing_main.service_charge,
#             "quantity": billing_main.quantity,
#             "discount": billing_main.discount,
#             "payable_amount": billing_main.payable_amount,
#             "net_amount": billing_main.net_amount,
#             "paid_amount": billing_main.paid_amount,
#             "outstanding_amount": billing_main.outstanding_amount,
#             "payment_status": billing_main.payment_status,

#             # Insurance fields
#             "insurance_amt": billing_main.insurance_amt,
#             "claim_status": billing_main.claim_status,
#             "claim_amt": billing_main.claim_amt,
#             "paid_claim_amt": billing_main.paid_claim_amt,
#             "lou_no": billing_main.lou_no,
#             "claim_no": billing_main.claim_no,
#             "batch_no": billing_main.batch_no,
#         }

#         # Billing Sub
#         subs = OpdBillingSubLive.objects.filter(bill_no=billing_main)
#         sub_data = []
#         for s in subs:
#             sub_data.append({
#                 "service_name": s.service_name.service_service.service_name if s.service_name else "",
#                 "quantity": s.quantity,
#                 "service_charge": s.service_charge,
#                 "payable_amount": s.payable_amount,
#                 "net_amount": s.net_amount,
#                 "paid_amount": s.paid_amount,
#                 "outstanding_amount": s.outstanding_amount,
#             })

#         # Payments
#         payments = OpdPaymentLive.objects.filter(bill_no=billing_main)
#         pay_data = []
#         for p in payments:
#             pay_data.append({
#                 "payment_mode": p.mode_type.payment_mode if p.mode_type else "",
#                 "paid_amount": p.paid_amount,
#                 "net_amount": p.net_amount,
#                 "outstanding_amount": p.outstanding_amount,
#                 "bank_no": p.bank_no,
#                 "card_no": p.card_no,
#                 "paid_by": p.paid_by,
#                 "ref_number": p.ref_number,
#                 "receipt_no": p.receipt_no,
#             })

#         return JsonResponse({
#             "patient": patient_data,
#             "visit": visit_data,
#             "billing_main": billing_data,
#             "billing_subs": sub_data,
#             "payments": pay_data,
#         }, safe=False)

#     except Exception as e:
#         print("Error fetching bill:", e)
#         return JsonResponse({"error": str(e)}, status=400)


class PatientsListReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("--------kkkk------")
        records = PatientVisitMainsLive.objects.all()
        print("recordsllllll", records)
        serializer = PatientVisitMainsLiveViewSerializer(records, many=True)
        return Response(serializer.data)


class PatientsListReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("--------kkkk------")
        records = PatientVisitMainsLive.objects.all()
        print("recordsllllll", records)
        serializer = PatientVisitMainsLiveViewSerializer(records, many=True)
        return Response(serializer.data)


from django.utils.dateparse import parse_date


class ExaminationReportAPIView(APIView):
    """
    GET params:
      - from_date (YYYY-MM-DD)
      - to_date   (YYYY-MM-DD)
      - uhid (optional)
      - visit_id (optional)
      - bill_no (optional)
    Response:
      {
        filters: {...},
        visits: [ { visit_header, triage, diagnoses, billing_summary, billing_items, tests } ],
        totals: {...}
      }
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            from_date = request.GET.get("from_date")
            to_date = request.GET.get("to_date")
            uhid = request.GET.get("uhid")
            visit_id = request.GET.get("visit_id") or request.GET.get("visit")
            bill_no = request.GET.get("bill_no")

            # 👈 ADDED: Branch of logged-in user
            branch = request.user.branch

            # Base queryset of visits
            visits_qs = (
                PatientVisitMainsLive.objects.select_related(
                    "uhid", "doctor", "clinical_department"
                )
                # 👈 ADDED: Branch restriction + active records
                .filter(is_deactivate=False, branch=branch).order_by("-visit_date_time")
            )

            # Filters
            if visit_id:
                visits_qs = visits_qs.filter(visit_id=visit_id)
            else:
                if from_date:
                    d1 = parse_date(from_date)
                    if d1:
                        visits_qs = visits_qs.filter(visit_date_time__date__gte=d1)
                if to_date:
                    d2 = parse_date(to_date)
                    if d2:
                        visits_qs = visits_qs.filter(visit_date_time__date__lte=d2)
                if uhid:
                    visits_qs = visits_qs.filter(uhid__code=uhid)

            # If bill_no filter applied → match only that bill
            if bill_no:
                bill_related_visits = OpdBillingMainLive.objects.filter(
                    bill_no=bill_no,
                    # 👈 ADDED
                    is_deactivate=False,
                    branch=branch,
                ).values_list("visit_no__visit_id", flat=True)

                visits_qs = visits_qs.filter(visit_id__in=list(bill_related_visits))

            # Prepare IDs
            visit_ids = list(visits_qs.values_list("visit_id", flat=True))

            # Triage
            triages_qs = Triage.objects.filter(
                visit_id__visit_id__in=visit_ids,
                # 👈 ADDED
                is_deactivate=False,
                branch=branch,
            ).select_related("uhid", "visit_id")

            # Diagnoses
            diag_qs = VisitDiagnosis.objects.filter(
                visit__visit_id__in=visit_ids,
                # 👈 ADDED
                is_deactivate=False,
                branch=branch,
            ).select_related("icd_code", "diagnosed_by")

            # Billing mains
            bills_qs = (
                OpdBillingMainLive.objects.filter(
                    visit_no__visit_id__in=visit_ids,
                    # 👈 ADDED
                    is_deactivate=False,
                    branch=branch,
                )
                .select_related("uhid", "visit_no")
                .order_by("-bill_date_time")
            )

            # Billing subs
            bill_nos = list(bills_qs.values_list("bill_no", flat=True))
            subs_qs = OpdBillingSubLive.objects.filter(
                bill_no__bill_no__in=bill_nos,
                # 👈 ADDED
                is_deactivate=False,
                branch=branch,
            ).select_related("service_name", "service_name__service_service", "bill_no")

            # ---------- your older mapping logic continues unchanged ----------

            triage_map = {}
            for t in triages_qs:
                key = t.visit_id.visit_id if t.visit_id else None
                if key:
                    prev = triage_map.get(key)
                    if not prev or (
                        t.triage_date
                        and prev["triage_date"]
                        and t.triage_date >= parse_date(prev["triage_date"])
                    ):
                        triage_map[key] = {
                            "triage_id": t.triage_id,
                            "triage_date": (
                                t.triage_date.isoformat() if t.triage_date else None
                            ),
                            "screening_time": (
                                getattr(t, "screening_time", None).isoformat()
                                if getattr(t, "screening_time", None)
                                else None
                            ),
                            "vitals": {
                                "systolic_bp": t.systolic_bp,
                                "diastolic_bp": t.diastolic_bp,
                                "heart_rate": t.heart_rate,
                                "respiratory_rate": t.respiratory_rate,
                                "temperature": t.temperature,
                                "spo2": t.spo2,
                                "weight": t.weight,
                                "height": t.height,
                                "bmi": t.bmi,
                                "blood_sugar": t.blood_sugar,
                            },
                            "symptoms": t.symptoms,
                            "comments": t.comments,
                            "payment_status": t.payment_status,
                        }

            diag_map = {}
            for d in diag_qs.order_by("sequence_no", "diagnosed_on"):
                visit_key = d.visit.visit_id if d.visit else None
                if visit_key:
                    diag_map.setdefault(visit_key, []).append(
                        {
                            "icd_code": getattr(d.icd_code, "code", None),
                            "diagnosis_name": d.diagnosis_name,
                            "diagnosis_type": d.diagnosis_type,
                            "notes": d.notes,
                            "diagnosed_by": getattr(d.diagnosed_by, "username", None),
                            "diagnosed_on": (
                                d.diagnosed_on.isoformat() if d.diagnosed_on else None
                            ),
                            "priority": d.priority,
                            "confirmed_on": (
                                d.confirmed_on.isoformat() if d.confirmed_on else None
                            ),
                            "lab_based": d.lab_based,
                            "insurance_flag": d.insurance_flag,
                            "sequence_no": d.sequence_no,
                            "is_active": d.is_active,
                        }
                    )

            subs_map = {}
            for s in subs_qs:
                key = s.bill_no.bill_no if s.bill_no else None
                scm = getattr(s, "service_name", None)

                service_label = None
                insurance_pct = None
                service_test_info = None

                if scm:
                    svc = getattr(scm, "service_service", None)
                    if svc:
                        service_label = (
                            svc.service_name
                            or svc.service_title
                            or getattr(svc, "code", None)
                        )

                    if not service_label:
                        service_label = scm.desc or getattr(scm, "code", None)

                    insurance_pct = getattr(scm, "insurance_claimable_percent", None)

                subs_map.setdefault(key, []).append(
                    {
                        "service_name": service_label,
                        "service_charge": float(s.service_charge or 0.0),
                        "quantity": int(s.quantity or 0),
                        "discount": float(s.discount or 0.0),
                        "net_amount": float(s.net_amount or 0.0),
                        "paid_amount": float(s.paid_amount or 0.0),
                        "outstanding_amount": float(s.outstanding_amount or 0.0),
                        "insurance_claimable_percent": insurance_pct,
                    }
                )

            bills_by_visit = {}
            for b in bills_qs:
                key = b.visit_no.visit_id if b.visit_no else None
                bills_by_visit.setdefault(key, []).append(b)

            visits_serialized = []
            total_insurance_claimed = 0.0
            total_claim_pending = 0.0
            total_bills = 0

            for visit in visits_qs:
                visit_key = visit.visit_id

                header = {
                    "visit_id": visit.visit_id,
                    "visit_datetime": (
                        visit.visit_date_time.strftime("%Y-%m-%d %H:%M:%S")
                        if visit.visit_date_time
                        else None
                    ),
                    "uhid": getattr(visit.uhid, "code", None),
                    "patient_name": getattr(visit.uhid, "first_name", None),
                }

                triage = triage_map.get(visit_key)
                diagnoses = diag_map.get(visit_key, [])

                bills_serialized = []
                bills_for_visit = bills_by_visit.get(visit_key, [])

                for b in bills_for_visit:
                    b_bill_no = b.bill_no
                    subs = subs_map.get(b_bill_no, [])

                    bill_net = float(b.net_amount or 0.0)
                    bill_paid = float(b.paid_amount or 0.0)
                    bill_claimed = float(b.paid_claim_amt or 0.0)
                    claim_pending = round(
                        max(0.0, bill_net - bill_paid - bill_claimed), 2
                    )

                    bills_serialized.append(
                        {
                            "bill_no": b.bill_no,
                            "bill_date_time": (
                                b.bill_date_time.strftime("%Y-%m-%d %H:%M:%S")
                                if b.bill_date_time
                                else None
                            ),
                            "net_amount": bill_net,
                            "paid_amount": bill_paid,
                            "paid_claim_amt": bill_claimed,
                            "claim_pending": claim_pending,
                            "items": subs,
                        }
                    )

                    total_insurance_claimed += bill_claimed
                    total_claim_pending += claim_pending
                    total_bills += 1

                visits_serialized.append(
                    {
                        "header": header,
                        "triage": triage,
                        "diagnoses": diagnoses,
                        "bills": bills_serialized,
                    }
                )

            totals_resp = {
                "total_visits": len(visits_serialized),
                "total_bills": total_bills,
                "total_insurance_claimed": round(total_insurance_claimed, 2),
                "total_claim_pending": round(total_claim_pending, 2),
            }

            return Response(
                {
                    "filters": {
                        "from_date": from_date,
                        "to_date": to_date,
                        "uhid": uhid,
                        "visit_id": visit_id,
                        "bill_no": bill_no,
                    },
                    "visits": visits_serialized,
                    "totals": totals_resp,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            print("❌ Error in ExaminationReportAPIView:", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    # def get(self, request):

    #     try:
    #         from_date = request.GET.get("from_date")
    #         to_date = request.GET.get("to_date")
    #         uhid = request.GET.get("uhid")
    #         visit_id = request.GET.get("visit_id") or request.GET.get("visit")
    #         bill_no = request.GET.get("bill_no")

    #         # Base queryset of visits
    #         visits_qs = PatientVisitMainsLive.objects.select_related(
    #             "uhid", "doctor", "clinical_department"
    #         ).order_by("-visit_date_time")

    #         # Filters
    #         if visit_id:
    #             visits_qs = visits_qs.filter(visit_id=visit_id)
    #         else:
    #             if from_date:
    #                 d1 = parse_date(from_date)
    #                 if d1:
    #                     visits_qs = visits_qs.filter(visit_date_time__date__gte=d1)
    #             if to_date:
    #                 d2 = parse_date(to_date)
    #                 if d2:
    #                     visits_qs = visits_qs.filter(visit_date_time__date__lte=d2)
    #             if uhid:
    #                 # allow either UHID code or patient PK if needed
    #                 visits_qs = visits_qs.filter(uhid__code=uhid)

    #         # If a bill_no is provided, restrict visits to those with that bill (via OpdBillingMainLive)
    #         if bill_no:
    #             bill_related_visits = OpdBillingMainLive.objects.filter(
    #                 bill_no=bill_no
    #             ).values_list("visit_no__visit_id", flat=True)
    #             visits_qs = visits_qs.filter(visit_id__in=list(bill_related_visits))

    #         # Preload triage & diagnoses & billing
    #         # We'll fetch triage and billing separately grouped by visit to keep code readable
    #         visit_ids = list(visits_qs.values_list("visit_id", flat=True))

    #         # Triage records for these visits (latest per visit if multiples)
    #         triages_qs = Triage.objects.filter(
    #             visit_id__visit_id__in=visit_ids
    #         ).select_related("uhid", "visit_id")

    #         # Diagnoses
    #         diag_qs = VisitDiagnosis.objects.filter(
    #             visit__visit_id__in=visit_ids
    #         ).select_related("icd_code", "diagnosed_by")

    #         # Billing mains for these visits
    #         bills_qs = (
    #             OpdBillingMainLive.objects.filter(visit_no__visit_id__in=visit_ids)
    #             .select_related("uhid", "visit_no")
    #             .order_by("-bill_date_time")
    #         )

    #         # Billing subs for these bills
    #         bill_nos = list(bills_qs.values_list("bill_no", flat=True))
    #         subs_qs = OpdBillingSubLive.objects.filter(
    #             bill_no__bill_no__in=bill_nos
    #         ).select_related("service_name", "service_name__service_service", "bill_no")

    #         # Map triages by visit_id
    #         triage_map = {}
    #         for t in triages_qs:
    #             key = t.visit_id.visit_id if t.visit_id else None
    #             # keep the latest triage per visit (by triage_date/time) — replace if newer found
    #             if key:
    #                 prev = triage_map.get(key)
    #                 # If previous missing or this triage_date is later, set/replace
    #                 if not prev or (
    #                     t.triage_date
    #                     and prev.triage_date
    #                     and t.triage_date >= prev.triage_date
    #                 ):
    #                     triage_map[key] = {
    #                         "triage_id": t.triage_id,
    #                         "triage_date": (
    #                             t.triage_date.isoformat() if t.triage_date else None
    #                         ),
    #                         "screening_time": (
    #                             getattr(t, "screening_time", None).isoformat()
    #                             if getattr(t, "screening_time", None)
    #                             else None
    #                         ),
    #                         "vitals": {
    #                             "systolic_bp": t.systolic_bp,
    #                             "diastolic_bp": t.diastolic_bp,
    #                             "heart_rate": t.heart_rate,
    #                             "respiratory_rate": t.respiratory_rate,
    #                             "temperature": t.temperature,
    #                             "spo2": t.spo2,
    #                             "weight": t.weight,
    #                             "height": t.height,
    #                             "bmi": t.bmi,
    #                             "blood_sugar": t.blood_sugar,
    #                         },
    #                         "symptoms": t.symptoms,
    #                         "comments": t.comments,
    #                         "payment_status": t.payment_status,
    #                     }

    #         # Map diagnoses by visit_id (ordered by sequence_no)
    #         diag_map = {}
    #         for d in diag_qs.order_by("sequence_no", "diagnosed_on"):
    #             visit_key = d.visit.visit_id if d.visit else None
    #             if visit_key:
    #                 diag_map.setdefault(visit_key, []).append(
    #                     {
    #                         "icd_code": (
    #                             getattr(d.icd_code, "code", None)
    #                             if getattr(d, "icd_code", None)
    #                             else None
    #                         ),
    #                         "diagnosis_name": d.diagnosis_name,
    #                         "diagnosis_type": d.diagnosis_type,
    #                         "notes": d.notes,
    #                         "diagnosed_by": getattr(d.diagnosed_by, "username", None),
    #                         "diagnosed_on": (
    #                             d.diagnosed_on.isoformat() if d.diagnosed_on else None
    #                         ),
    #                         "priority": d.priority,
    #                         "confirmed_on": (
    #                             d.confirmed_on.isoformat() if d.confirmed_on else None
    #                         ),
    #                         "lab_based": d.lab_based,
    #                         "insurance_flag": d.insurance_flag,
    #                         "sequence_no": d.sequence_no,
    #                         "is_active": d.is_active,
    #                     }
    #                 )

    #         # Map billing subs by bill_no
    #         subs_map = {}
    #         for s in subs_qs:
    #             key = s.bill_no.bill_no if s.bill_no else None

    #             # resolve service label & potential linked test info
    #             service_label = None
    #             insurance_pct = None
    #             service_test_info = None
    #             scm = getattr(s, "service_name", None)
    #             if scm:
    #                 svc = getattr(scm, "service_service", None)
    #                 if svc:
    #                     service_label = (
    #                         svc.service_name
    #                         or svc.service_title
    #                         or getattr(svc, "code", None)
    #                     )
    #                 if not service_label:
    #                     service_label = scm.desc or getattr(scm, "code", None)

    #                 insurance_pct = getattr(scm, "insurance_claimable_percent", None)

    #                 # Try find test metadata if exists (ServiceTestLive test_name links to ServiceMasterLive)
    #                 # We look up ServiceTestLive where test_name == service_service (if available)
    #                 if getattr(scm, "service_service", None):
    #                     try:
    #                         st = ServiceTestLive.objects.filter(
    #                             test_name=scm.service_service
    #                         ).first()
    #                         if st:
    #                             service_test_info = {
    #                                 "code": st.code,
    #                                 "infant_range": st.infant_range,
    #                                 "child_range": (
    #                                     st.chield_range
    #                                     if hasattr(st, "chield_range")
    #                                     else st.chield_range
    #                                 ),
    #                                 "male_range": st.male_range,
    #                                 "female_range": st.female_range,
    #                                 "units": st.units,
    #                                 "methodology": st.methodology,
    #                             }
    #                     except Exception:
    #                         service_test_info = None

    #             item_net = float(s.net_amount or 0.0)
    #             item_charge = float(s.service_charge or 0.0)
    #             item_discount = float(s.discount or 0.0)
    #             item_qty = int(s.quantity or 0)
    #             item_paid = float(s.paid_amount or 0.0)

    #             subs_map.setdefault(key, []).append(
    #                 {
    #                     "service_name": service_label,
    #                     "service_charge": round(item_charge, 2),
    #                     "quantity": item_qty,
    #                     "discount": round(item_discount, 2),
    #                     "net_amount": round(item_net, 2),
    #                     "paid_amount": round(item_paid, 2),
    #                     "outstanding_amount": round(
    #                         float(s.outstanding_amount or 0.0), 2
    #                     ),
    #                     "insurance_claimable_percent": insurance_pct,
    #                     "service_test_info": service_test_info,
    #                 }
    #             )

    #         # Build visit-level response objects
    #         visits_serialized = []
    #         total_insurance_claimed = 0.0
    #         total_claim_pending = 0.0
    #         total_bills = 0

    #         # To allow bill-level search as well, create a map of bills by visit
    #         bills_by_visit = {}
    #         for b in bills_qs:
    #             key = b.visit_no.visit_id if b.visit_no else None
    #             bills_by_visit.setdefault(key, []).append(b)

    #         for visit in visits_qs:
    #             visit_key = visit.visit_id
    #             # visit header
    #             header = {
    #                 "visit_id": visit.visit_id,
    #                 "visit_datetime": (
    #                     visit.visit_date_time.strftime("%Y-%m-%d %H:%M:%S")
    #                     if visit.visit_date_time
    #                     else None
    #                 ),
    #                 "visit_type": (
    #                     getattr(visit.visit_type, "id", None)
    #                     if getattr(visit, "visit_type", None)
    #                     else None
    #                 ),
    #                 "description": visit.description,
    #                 "billing_group": (
    #                     getattr(visit.billing_group, "code", None)
    #                     if getattr(visit, "billing_group", None)
    #                     else None
    #                 ),
    #                 "insurance_name": (
    #                     getattr(visit.insurance_name, "code", None)
    #                     if getattr(visit, "insurance_name", None)
    #                     else None
    #                 ),
    #                 "doctor": (
    #                     getattr(visit.doctor, "code", None)
    #                     if getattr(visit, "doctor", None)
    #                     else None
    #                 ),
    #                 "doctor_name": (
    #                     getattr(visit.doctor, "service_name", None)
    #                     or getattr(visit.doctor, "code", None)
    #                     if getattr(visit, "doctor", None)
    #                     else None
    #                 ),
    #                 "clinical_department": (
    #                     getattr(visit.clinical_department, "code", None)
    #                     if getattr(visit, "clinical_department", None)
    #                     else None
    #                 ),
    #                 "visit_status": visit.visit_status,
    #                 "payment_status": visit.payment_status,
    #                 "batch_no": visit.batch_no,
    #                 "uv_id": visit.uv_id,
    #                 "uhid": (
    #                     getattr(visit.uhid, "code", None)
    #                     if getattr(visit, "uhid", None)
    #                     else None
    #                 ),
    #                 "patient_name": (
    #                     getattr(visit.uhid, "first_name", None)
    #                     if getattr(visit, "uhid", None)
    #                     else None
    #                 ),
    #             }

    #             # triage
    #             triage = triage_map.get(visit_key)

    #             # diagnoses
    #             diagnoses = diag_map.get(visit_key, [])

    #             # bills for this visit
    #             bills_for_visit = bills_by_visit.get(visit_key, [])

    #             bills_serialized = []
    #             for b in bills_for_visit:
    #                 b_bill_no = b.bill_no
    #                 subs = subs_map.get(b_bill_no, [])

    #                 bill_net = float(b.net_amount or 0.0)
    #                 bill_paid = float(b.paid_amount or 0.0)
    #                 bill_claimed = float(b.paid_claim_amt or 0.0)
    #                 claim_pending = round(
    #                     max(0.0, bill_net - bill_paid - bill_claimed), 2
    #                 )

    #                 bills_serialized.append(
    #                     {
    #                         "bill_no": b.bill_no,
    #                         "bill_date_time": (
    #                             b.bill_date_time.strftime("%Y-%m-%d %H:%M:%S")
    #                             if b.bill_date_time
    #                             else None
    #                         ),
    #                         "service_charge": round(float(b.service_charge or 0.0), 2),
    #                         "quantity": int(b.quantity or 0),
    #                         "discount": round(float(b.discount or 0.0), 2),
    #                         "payable_amount": round(float(b.payable_amount or 0.0), 2),
    #                         "net_amount": round(bill_net, 2),
    #                         "paid_amount": round(bill_paid, 2),
    #                         "paid_claim_amt": round(bill_claimed, 2),
    #                         "claim_pending": claim_pending,
    #                         "payment_mode": b.payment_mode,
    #                         "items": subs,
    #                     }
    #                 )

    #                 total_insurance_claimed += bill_claimed
    #                 total_claim_pending += claim_pending
    #                 total_bills += 1

    #             visits_serialized.append(
    #                 {
    #                     "header": header,
    #                     "triage": triage,
    #                     "diagnoses": diagnoses,
    #                     "bills": bills_serialized,
    #                 }
    #             )

    #         # totals
    #         totals_resp = {
    #             "total_visits": len(visits_serialized),
    #             "total_bills": total_bills,
    #             "total_insurance_claimed": round(total_insurance_claimed, 2),
    #             "total_claim_pending": round(total_claim_pending, 2),
    #         }

    #         return Response(
    #             {
    #                 "filters": {
    #                     "from_date": from_date,
    #                     "to_date": to_date,
    #                     "uhid": uhid,
    #                     "visit_id": visit_id,
    #                     "bill_no": bill_no,
    #                 },
    #                 "visits": visits_serialized,
    #                 "totals": totals_resp,
    #             },
    #             status=status.HTTP_200_OK,
    #         )

    #     except Exception as e:
    #         # keep errors visible in logs and return 500
    #         print("❌ Error in ExaminationReportAPIView:", str(e))
    #         return Response(
    #             {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
    #         )


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

# from models import PatientVisitMainsLive
# from prescription.models import PrescriptionMedication
from laboratory.models import LabTestResultMain

# from triage.serializers import PatientVisitMainsLiveViewSerializer
# from prescription.serializers import PrescriptionMedicationSerializer
from laboratory.serializers import LabTestResultMainSerializerGET


class PatientVisitFullDetailAPIView(APIView):
    """
    Returns all details (Triage + Prescription + Lab Results)
    for a given visit_id.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        try:
            # Fetch triage data
            print("visit_idddddddooo", visit_id)
            triage_record = Triage.objects.filter(visit_id__visit_id=visit_id).last()
            print("triage_recordkkkkk", triage_record)
            triage_data = (
                TriageViewSerializer(triage_record).data if triage_record else None
            )

            # Fetch prescription data
            uhid = triage_record.uhid if triage_record else None
            print("ggggggggg", uhid)
            prescription_record = PrescriptionMedication.objects.filter(uhid__uhid=uhid)
            print("prescription_recordlllllllll", prescription_record)
            prescription_data = (
                PrescriptionMedicationSerializer(prescription_record, many=True).data
                if prescription_record
                else []
            )

            # Fetch lab test data
            labtest_records = LabTestResultMain.objects.filter(uhid__uhid=uhid)
            print("labtest_recordsmmmmm", labtest_records)
            labtest_data = (
                LabTestResultMainSerializerGET(labtest_records, many=True).data
                if labtest_records
                else []
            )

            combined_data = {
                "visit_id": visit_id,
                # "uhid": triage_record.uhid if triage_record else None,
                "uhid": uhid.uhid if uhid else None,
                # "patient_name": triage_record if triage_record else None,
                "triage": triage_data,
                "prescription": prescription_data,
                "lab_results": labtest_data,
            }
            print("combined_dataaaaaaasssss", combined_data)

            return Response(combined_data, status=status.HTTP_200_OK)

        except Exception as e:
            print("Error in PatientVisitFullDetailAPIView:", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


# MANIIIIIIIIIIII


# -------------------- CREATE & LIST --------------------
class VisitDiagnosisListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        visit_id = request.GET.get("visit_id")
        if visit_id:
            records = VisitDiagnosis.objects.filter(
                visit__visit_id=visit_id, is_active=True, is_deactivate=False
            )
        else:
            records = VisitDiagnosis.objects.filter(is_active=True, is_deactivate=False)
        serializer = VisitDiagnosisSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = VisitDiagnosisSerializer(
            data=request.data, context={"request": request}
        )
        if serializer.is_valid():
            serializer.save(
                created_by=request.user,
                code=generate_random_id("VDIAG"),
                branch=request.user.branch if hasattr(request.user, "branch") else None,
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# -------------------- RETRIEVE, UPDATE, DELETE --------------------
class VisitDiagnosisRetrieveUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return VisitDiagnosis.objects.get(pk=pk, is_deactivate=False)
        except VisitDiagnosis.DoesNotExist:
            return None

    def get(self, request, pk):
        """Retrieve a single VisitDiagnosis"""
        record = self.get_object(pk)
        if not record:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = VisitDiagnosisSerializer(record)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        """Update a VisitDiagnosis"""
        record = self.get_object(pk)
        if not record:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )

        data = request.data.copy()
        data["updated_by"] = request.user.id
        serializer = VisitDiagnosisSerializer(
            record, data=data, partial=True, context={"request": request}
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """Soft delete a VisitDiagnosis"""
        record = self.get_object(pk)
        if not record:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        record.is_deactivate = True
        record.save()
        return Response(
            {"message": "Record deactivated successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )
