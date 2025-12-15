from .models import *
from registration.models import *
from appointment.models import *
from appointment.serializers import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from laboratory.serializers import *
from appointment.models import *
from appointment.serializers import *
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

import traceback
from datetime import datetime


@csrf_exempt
def service_by_subdept(request):
    if request.method == "GET":
        code_name = request.GET.get("code_name")
        type_name = request.GET.get("type")
        tariff_code = request.GET.get("tariff")

        print(
            f"🔍 API Called - code_name: {code_name}, type: {type_name}, tariff: {tariff_code}"
        )

        try:
            # First, let's verify the tariff exists
            if tariff_code:
                tariff_exists = TariffMasterLive.objects.filter(
                    code=tariff_code, is_deactivate=False
                ).exists()
                print(f"💰 Tariff exists: {tariff_exists}")
                if not tariff_exists:
                    print(f"❌ Tariff {tariff_code} not found or deactivated!")

            # Get services based on type
            if type_name == "department":
                services = ServiceMasterLive.objects.filter(
                    service_department=code_name, is_deactivate=False
                )
                print(
                    f"department:1 {services}",
                )
            else:
                services = ServiceMasterLive.objects.filter(
                    service_sub_department=code_name, is_deactivate=False
                )
                print(
                    f"subdepartment:1 {services}",
                )
                print(
                    f"🏥 Found {services.count()} services for sub-department: {code_name}"
                )

            service_list = []
            existing_count = 0

            for service in services:
                print(
                    f"🔍 Processing service: {service.service_name} (Code: {service.code})"
                )

                # Default service data
                service_data = {
                    "code": service.code,
                    "service_name": service.service_name,
                    "charges": float(service.charges) if service.charges else 0.0,
                    "unit": service.unit,
                    "service_category": {
                        "service_category": (
                            service.service_category.service_category
                            if service.service_category
                            else ""
                        )
                    },
                    "service_sub_category": {
                        "service_sub_category": (
                            service.service_sub_category.service_sub_category
                            if service.service_sub_category
                            else ""
                        )
                    },
                    "inactive": service.inactive,
                    "existing_charge": None,
                    "existing_insurance_percent": None,
                    "is_existing": False,
                }

                # Check if service charge already exists for this tariff
                if tariff_code:
                    try:
                        print(
                            f"  🔎 Checking existing charges for tariff: {tariff_code}"
                        )

                        # More detailed query
                        existing_charges = ServiceChargeMasterLive.objects.filter(
                            service_service=service, tariff_name__code=tariff_code
                        )

                        print(f"  📊 Found {existing_charges.count()} existing charges")

                        if existing_charges.exists():
                            existing_charge = existing_charges.first()
                            service_data["existing_charge"] = (
                                float(existing_charge.service_charge)
                                if existing_charge.service_charge
                                else 0.0
                            )
                            service_data["existing_insurance_percent"] = (
                                float(existing_charge.insurance_claimable_percent)
                                if existing_charge.insurance_claimable_percent
                                else 0.0
                            )
                            service_data["is_existing"] = True
                            existing_count += 1
                            print(
                                f"  ✅ EXISTING CHARGE: {service.service_name} - Amount: {service_data['existing_charge']}, Insurance: {service_data['existing_insurance_percent']}%"
                            )
                        else:
                            print(
                                f"  ➕ NEW CHARGE: {service.service_name} - Will use default: {service_data['charges']}"
                            )

                    except Exception as e:
                        print(f"  ❌ ERROR checking existing charge: {str(e)}")
                        import traceback

                        traceback.print_exc()

                service_list.append(service_data)

            # Print final summary
            print(
                f"📈 FINAL SUMMARY - Total Services: {len(service_list)}, Existing Charges: {existing_count}, New Charges: {len(service_list) - existing_count}"
            )

            return JsonResponse(service_list, safe=False)

        except Exception as e:
            print(f"💥 MAJOR ERROR in service_by_subdept: {str(e)}")
            import traceback

            traceback.print_exc()
            return JsonResponse({"error": str(e)}, status=400)


@csrf_exempt
def service_charge_bulk_create(request):
    """
    Bulk create service charges for a tariff with apply date and IPD/OPD
    Only creates new charges, doesn't update existing ones
    """
    if request.method == "POST":
        try:
            print(f"Raw request body: {request.body}")

            # Parse JSON data
            try:
                if isinstance(request.body, bytes):
                    body_str = request.body.decode("utf-8")
                else:
                    body_str = str(request.body)

                print(f"Body string: {body_str}")

                # Remove extra quotes if it's double encoded
                if body_str.startswith('"') and body_str.endswith('"'):
                    body_str = body_str[1:-1]  # Remove surrounding quotes
                    print(f"Fixed body string: {body_str}")

                data = json.loads(body_str)
                print(f"Parsed data: {data}")

            except json.JSONDecodeError as e:
                print(f"JSON decode error: {e}")
                return JsonResponse(
                    {"error": f"Invalid JSON data: {str(e)}"}, status=400
                )

            services_data = data.get("services", [])
            tariff_code = data.get("tariff_code")
            apply_date = data.get("apply_date", datetime.now().date().isoformat())
            ipd_opd = data.get("ipd_opd", "BOTH")

            print(
                f"Bulk create request - Tariff: {tariff_code}, Services: {len(services_data)}"
            )

            if not services_data or not tariff_code:
                return JsonResponse(
                    {"error": "Missing services data or tariff code"}, status=400
                )

            # Get tariff
            try:
                tariff = TariffMasterLive.objects.get(
                    code=tariff_code, is_deactivate=False
                )
                print(f"Found tariff: {tariff.tariff_name}")
            except TariffMasterLive.DoesNotExist:
                return JsonResponse(
                    {"error": f"Tariff not found: {tariff_code}"}, status=404
                )

            created_count = 0
            errors = []

            for service_item in services_data:
                try:
                    service_code = service_item.get("service_code")
                    charges = service_item.get("charges", 0)
                    # insurance_percent = service_item.get('insurance_claimable_percent', )

                    print(f"Processing service: {service_code}, charges: {charges}")

                    if not service_code:
                        errors.append(f"Missing service code")
                        continue

                    # Validate charges
                    try:
                        charges_float = float(charges)
                    except (TypeError, ValueError):
                        errors.append(
                            f"Invalid charges value for service {service_code}: {charges}"
                        )
                        continue

                    # Validate insurance percentage
                    # try:
                    #     insurance_float = float(insurance_percent)
                    # except (TypeError, ValueError):
                    #     insurance_float = tariff.default_claim_percent

                    # Get service
                    try:
                        service = ServiceMasterLive.objects.get(
                            code=service_code, is_deactivate=False
                        )
                    except ServiceMasterLive.DoesNotExist:
                        errors.append(f"Service not found: {service_code}")
                        continue

                    # Check if record already exists
                    existing_charge = ServiceChargeMasterLive.objects.filter(
                        service_service=service, tariff_name=tariff
                    ).first()

                    if existing_charge:
                        # Skip if already exists (maintain readonly behavior)
                        print(f"Charge already exists for {service_code}, skipping")
                        continue
                    else:
                        # Create new only if charges are provided
                        if charges_float > 0:
                            new_charge = ServiceChargeMasterLive(
                                code=generate_random_id("SRVCH"),
                                service_service=service,
                                tariff_name=tariff,
                                service_charge=charges_float,
                                insurance_claimable_percent=None,
                                applicable_date=apply_date,
                                ipd_opd=ipd_opd,
                            )
                            new_charge.save()
                            created_count += 1
                            print(
                                f"✅ Created new service charge: {service_code} for tariff: {tariff_code}"
                            )
                        else:
                            print(
                                f"ℹ️ Skipping service {service_code} - no charges provided"
                            )

                except Exception as e:
                    error_msg = f"Error processing service {service_code}: {str(e)}"
                    errors.append(error_msg)
                    print(f"❌ Error: {error_msg}")

            response_data = {
                "message": f"Successfully created {created_count} service charges",
                "created_count": created_count,
            }

            if errors:
                response_data["errors"] = errors

            print(f"✅ Bulk create completed: {response_data}")
            return JsonResponse(response_data)

        except Exception as e:
            print(f"❌ Unexpected error in bulk create: {str(e)}")
            return JsonResponse(
                {"error": f"Internal server error: {str(e)}"}, status=500
            )

    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def tariff_list(request):
    if request.method == "GET":
        try:
            tariffs = TariffMasterLive.objects.filter(is_deactivate=False)
            tariff_data = [
                {
                    "code": tariff.code,
                    "tariff_name": tariff.tariff_name,
                    # 'default_claim_percent': tariff.default_claim_percent
                }
                for tariff in tariffs
            ]
            return JsonResponse(tariff_data, safe=False)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)


@csrf_exempt
def service_charge_create(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            access_token = request.headers.get("Authorization", "").replace(
                "Bearer ", ""
            )

            # Validate required fields
            required_fields = ["service_code", "tariff_code", "charges"]
            for field in required_fields:
                if field not in data:
                    return JsonResponse(
                        {"error": f"Missing required field: {field}"}, status=400
                    )

            # Check if record already exists
            existing_record = ServiceChargeMasterLive.objects.filter(
                service_service__code=data["service_code"],
                tariff_name__code=data["tariff_code"],
            ).first()

            if existing_record:
                # Update existing record
                existing_record.service_charge = data["charges"]
                existing_record.insurance_claimable_percent = data.get(
                    "insurance_claimable_percent", 0
                )
                existing_record.applicable_date = data.get(
                    "applicable_date", datetime.now().date()
                )
                existing_record.save()

                return JsonResponse(
                    {
                        "message": "Service charge updated successfully",
                        "data": {
                            "code": existing_record.code,
                            "service_charge": existing_record.service_charge,
                        },
                    }
                )
            else:
                # Create new record
                service = ServiceMasterLive.objects.get(code=data["service_code"])
                tariff = TariffMasterLive.objects.get(code=data["tariff_code"])

                new_charge = ServiceChargeMasterLive(
                    code=generate_random_id("SRVCH"),
                    service_service=service,
                    tariff_name=tariff,
                    service_charge=data["charges"],
                    insurance_claimable_percent=data.get("insurance_claimable_percent"),
                    applicable_date=data.get("applicable_date", datetime.now().date()),
                    branch=request.user.branch if hasattr(request, "user") else None,
                )
                new_charge.save()

                return JsonResponse(
                    {
                        "message": "Service charge created successfully",
                        "data": {
                            "code": new_charge.code,
                            "service_charge": new_charge.service_charge,
                        },
                    }
                )

        except ServiceMasterLive.DoesNotExist:
            return JsonResponse({"error": "Service not found"}, status=404)
        except TariffMasterLive.DoesNotExist:
            return JsonResponse({"error": "Tariff not found"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)


# class PatientVisitListAPIView(APIView):
#     def get(self, request):
#         visits = PatientVisitMainsLive.objects.all().order_by('-created_at')
#         serializer = PatientVisitMainsLiveSerializer(visits, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)


class PatientVisitListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        print("branchbranchbranchbranch", branch)
        patients = PatientsRegistrationsAllInOneLive.objects.filter(
            is_deactivate=False, branch=branch
        ).order_by("-created_at")

        response_data = []

        for patient in patients:
            last_visit = (
                PatientVisitMainsLive.objects.filter(
                    uhid=patient, is_deactivate=False, branch=branch
                )
                .order_by("-created_at")
                .first()
            )

            response_data.append(
                {
                    "patient": PatientsRegistrationsAllInOneLiveSerializer(
                        patient
                    ).data,
                    "last_visit": (
                        PatientVisitMainsLiveSerializer(last_visit).data
                        if last_visit
                        else None
                    ),
                    "sort_date": (
                        last_visit.created_at if last_visit else None
                    ),  # Sorting helper
                }
            )

        # Sort: 1) patients with visit first, newest visit top 2) no visit last
        response_data.sort(
            key=lambda x: (x["sort_date"] is None, x["sort_date"]), reverse=True
        )
        print("ppppppppppppppp", response_data)

        return Response(response_data, status=status.HTTP_200_OK)


from django.shortcuts import render, get_object_or_404


class VisitPatientDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        try:
            visit = PatientVisitMainsLive.objects.get(
                visit_id=visit_id, is_deactivate=False
            )
        except PatientVisitMainsLive.DoesNotExist:
            return Response({"error": "Visit not found"}, status=404)

        serializer = VisitPatientSerializer(visit)
        return Response(serializer.data)


class VisitBillingGroupServicesView(APIView):
    def get(self, request):
        visit_id = request.GET.get("visit_id")
        print(f"Fetching services for visit_id: {visit_id}")
        if not visit_id:
            return Response(
                {"error": "visit_id parameter is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            # 1. Get Visit Details
            visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)

            # 2. Get Billing Group from Visit
            billing_group = visit.billing_group
            print(f"Billing Group: {billing_group}")

            if not billing_group:
                return Response(
                    {"error": "No billing group found for this visit"},
                    status=status.HTTP_404_NOT_FOUND,
                )
            print("ppppppppppppppppp", billing_group)
            # 3. Get Tariff IDs from Billing Group
            tariff_links = BillingGroupTariffLinkLive.objects.filter(
                billing_group_name=billing_group, is_deactivate=False
            )
            tariff_ids = [link.tariff_id for link in tariff_links]
            print(f"Tariff IDs: {tariff_ids}")

            if not tariff_ids:
                return Response(
                    {"error": "No tariffs linked to this billing group"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            # 4. Get Services from ServiceChargeMaster
            services = ServiceChargeMasterLive.objects.filter(
                tariff_name__in=tariff_ids,
                is_deactivate=False,  # For OPD billing
            ).select_related(
                "service_service", "tariff_name", "ward_type", "ward_category"
            )

            print(f"Services Found: {services.count()}")

            # 5. Serialize Data
            service_data = []
            for service in services:
                insurance_scheme = None
                copay_type = None
                copay_value = None

                # Fetch the insurance scheme from TariffMasterLive
                if service.tariff_name and service.tariff_name.InsuranceSchemeMaster:
                    insurance_scheme = service.tariff_name.InsuranceSchemeMaster
                    copay_type = insurance_scheme.copay_type
                    copay_value = insurance_scheme.copay_value

                # Display formatted value (e.g., 10% or ₹500)
                if copay_type == "percentage":
                    insurance_claim_display = f"{copay_value}%"
                elif copay_type == "amount":
                    insurance_claim_display = f"₹{copay_value}"
                else:
                    insurance_claim_display = "N/A"

                service_data.append(
                    {
                        "service_id": (
                            service.service_service.code
                            if service.service_service
                            else None
                        ),
                        "service_name": (
                            service.service_service.service_name
                            if service.service_service
                            else "N/A"
                        ),
                        "service_code": (
                            service.service_service.code
                            if service.service_service
                            else "N/A"
                        ),
                        "charge": service.service_charge,
                        "tariff_name": (
                            service.tariff_name.tariff_name
                            if service.tariff_name
                            else "N/A"
                        ),
                        "tariff_id": (
                            service.tariff_name.code if service.tariff_name else None
                        ),
                        "ipd_opd": service.ipd_opd,
                        "insurance_claim_type": copay_type or "N/A",
                        "insurance_claim_value": copay_value or 0,
                        "insurance_claim_display": insurance_claim_display,
                    }
                )
            response_data = {
                "visit_id": visit_id,
                "billing_group": {
                    "name": billing_group.billing_group,
                    "code": billing_group.code,
                },
                "tariffs_found": len(tariff_ids),
                "services_found": len(service_data),
                "services": service_data,
            }
            # print("response_data",response_data)
            return Response(response_data)

        except PatientVisitMainsLive.DoesNotExist:
            return Response(
                {"error": "Visit not found"}, status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            import traceback

            print("❌ ERROR TRACEBACK ❌")
            traceback.print_exc()
            print("❌ ERROR MESSAGE:", e)
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


# class VisitDiagnosisListCreateView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         visit_id = request.GET.get("visit_id")
#         if visit_id:
#             records = VisitDiagnosis.objects.filter(visit__visit_id=visit_id, is_active=True, is_deactivate=False)
#         else:
#             records = VisitDiagnosis.objects.filter(is_active=True, is_deactivate=False)
#         serializer = VisitDiagnosisSerializer3(records, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)

#     def post(self, request):
#         data = request.data.copy()
#         visit_id = data.get('visit')
#         visit = PatientVisitMainsLive.objects.get(visit_id=visit_id)
#         # 1️⃣ Auto-generate sequence number for this visit
#         last_diagnosis = VisitDiagnosis.objects.filter(visit=visit_id).order_by('-sequence_no').first()
#         next_sequence = (last_diagnosis.sequence_no + 1) if last_diagnosis else 1
#         data['sequence_no'] = next_sequence
#         data['visit'] = visit.code
#         print("dataaa",data)

#         serializer = VisitDiagnosisSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save(
#                 diagnosed_by_id=request.user.id,
#                 created_by_id=request.user.id,
#                 branch=getattr(request.user, 'branch', None)
#             )
#             print("serializer",serializer.errors)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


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
        serializer = VisitDiagnosisSerializer3(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()

        # frontend / Django-bridge side sending: visit = visit_id (e.g. VIDxxxxx)
        visit_public_id = data.get("visit")
        if not visit_public_id:
            return Response(
                {"detail": "visit is required"}, status=status.HTTP_400_BAD_REQUEST
            )

        # find visit object using visit_id (not PK)
        try:
            visit = PatientVisitMainsLive.objects.get(visit_id=visit_public_id)
        except PatientVisitMainsLive.DoesNotExist:
            return Response(
                {"detail": "Invalid visit_id"}, status=status.HTTP_400_BAD_REQUEST
            )

        # 1️⃣ Auto-generate sequence number for this visit
        last_diagnosis = (
            VisitDiagnosis.objects.filter(visit=visit).order_by("-sequence_no").first()
        )
        next_sequence = (last_diagnosis.sequence_no + 1) if last_diagnosis else 1

        # 2️⃣ Adjust data for serializer
        # Visit FK generally expects PK (here visit.pk or visit.code – adjust if needed)
        data["visit"] = visit.pk
        data["sequence_no"] = next_sequence

        serializer = VisitDiagnosisSerializer(data=data)
        if serializer.is_valid():
            obj = serializer.save(
                diagnosed_by_id=request.user.id,
                created_by_id=request.user.id,
                branch=getattr(request.user, "branch", None),
            )
            out = VisitDiagnosisSerializer3(obj).data  # nicer list serializer format
            return Response(out, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VisitDiagnosisDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        return get_object_or_404(
            VisitDiagnosis, pk=pk, is_active=True, is_deactivate=False
        )

    def get(self, request, pk):
        record = self.get_object(pk)
        serializer = VisitDiagnosisSerializer(record)
        return Response(serializer.data)

    def put(self, request, pk):
        record = self.get_object(pk)
        serializer = VisitDiagnosisSerializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updated_by=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        record = self.get_object(pk)
        record.is_active = False
        record.is_deactivate = True
        record.save()
        return Response(
            {"message": "Diagnosis deactivated successfully."},
            status=status.HTTP_204_NO_CONTENT,
        )


class VisitPatientInfoView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        visit_id = request.GET.get("visit_id")

        if not visit_id:
            return Response(
                {"error": "visit_id parameter is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Get visit record
        visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)

        # Extract related patient info
        patient = visit.uhid  # FK to PatientsRegistrationsAllInOneLive
        insurance = (
            visit.insurance_name.corporate_name if visit.insurance_name else None
        )  # if CorporateMasterLive has 'name'

        data = {
            "visit_id": visit.visit_id,
            "uhid": patient.uhid if patient else None,
            "first_name": patient.first_name if patient else None,
            "last_name": patient.last_name if patient else None,
            "patient_phone": patient.patient_phone if patient else None,
            "insurance_name": insurance,
        }

        return Response(data, status=status.HTTP_200_OK)


from rest_framework import status
from django.db import transaction
from decimal import Decimal


class CalculateInsuranceView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        services = request.data.get("services", [])

        total_amount = 0
        total_discount = 0
        insurance_claimable = 0
        patient_payable = 0

        for service in services:
            charge = Decimal(str(service.get("charge", 0)))
            quantity = service.get("quantity", 1)
            discount = Decimal(str(service.get("discount", 0)))
            claim_percent = Decimal(str(service.get("insurance_claimable_percent", 0)))

            service_total = charge * quantity
            service_discount = discount
            service_net = service_total - service_discount

            service_insurance = (service_net * claim_percent) / 100
            service_patient = service_net - service_insurance

            total_amount += service_total
            total_discount += service_discount
            insurance_claimable += service_insurance
            patient_payable += service_patient

            # Add calculated fields to service
            service["service_total"] = float(service_total)
            service["service_net"] = float(service_net)
            service["service_insurance"] = float(service_insurance)
            service["service_patient"] = float(service_patient)

        response_data = {
            "services": services,
            "summary": {
                "total_amount": float(total_amount),
                "total_discount": float(total_discount),
                "net_amount": float(total_amount - total_discount),
                "insurance_claimable": float(insurance_claimable),
                "patient_payable": float(patient_payable),
            },
        }

        return Response(response_data, status=status.HTTP_200_OK)


class CreateBillingView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        serializer = BillingCreateSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        visit_id = data["visit_id"]
        services = data["services"]
        payment_mode = data["payment_mode"]
        diagnosis_codes = data.get("diagnosis_codes", [])

        try:
            # 1️⃣ Get visit details
            visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)
            uhid = visit.uhid

            # Detect if insurance applies
            insurance_company = getattr(visit, "insurance_company", None)
            is_insurance = insurance_company is not None
            claim_percentage = getattr(insurance_company, "claim_percentage", 0)

            # 2️⃣ Create main billing record in temp
            billing_main = OpdBillingMainTemp(
                code=generate_random_id("BILL"),
                branch=request.user.branch,
                uhid=uhid,
                visit_no=visit,
                bill_no=generate_random_id("BL"),
                temp_bill_no=generate_random_id("TBL"),
                payment_mode=payment_mode,
                bill_status="pending",
                payment_status="pending",
                temp_record_type="create",
                temp_status="unauthorized",
            )

            # 3️⃣ Calculate totals using existing logic
            calculation_response = self.calculate_totals(services)
            summary = calculation_response["summary"]

            total_amount = summary["total_amount"]
            total_discount = summary["total_discount"]
            net_amount = summary["net_amount"]
            insurance_claimable = summary.get("insurance_claimable", 0)
            patient_payable = summary.get("patient_payable", 0)

            # If not included in summary, compute manually based on insurance %
            if is_insurance and insurance_claimable == 0:
                insurance_claimable = (net_amount * claim_percentage) / 100
                patient_payable = net_amount - insurance_claimable

            # 4️⃣ Assign billing values
            billing_main.service_charge = total_amount
            billing_main.discount = total_discount
            billing_main.net_amount = net_amount
            billing_main.payable_amount = net_amount
            billing_main.insurance_amt = insurance_claimable
            billing_main.paid_amount = 0
            billing_main.outstanding_amount = patient_payable

            # 5️⃣ Update statuses
            if is_insurance:
                billing_main.bill_status = "insurance_pending"
                billing_main.claim_status = "pending"
                billing_main.payment_status = "partially_paid"
            else:
                billing_main.bill_status = "completed"
                billing_main.claim_status = "not_applicable"
                billing_main.payment_status = "paid"

            billing_main.save()

            # 6️⃣ Create sub-billing records in temp
            for service_data in calculation_response["services"]:
                service = get_object_or_404(
                    ServiceChargeMasterLive, code=service_data["service_id"]
                )

                # Calculate insurance split per service
                service_net = service_data["service_net"]
                if is_insurance:
                    insurance_part = (service_net * claim_percentage) / 100
                    patient_part = service_net - insurance_part
                else:
                    insurance_part = 0
                    patient_part = service_net

                billing_sub = OpdBillingSubTemp(
                    code=generate_random_id("BSUB"),
                    branch=request.user.branch,
                    bill_no=billing_main,
                    service_name=service,
                    service_charge=service_data["charge"],
                    quantity=service_data["quantity"],
                    discount=service_data["discount"],
                    payable_amount=service_net,
                    net_amount=service_net,
                    paid_amount=0,
                    outstanding_amount=patient_part,
                    temp_record_type="create",
                    temp_status="unauthorized",
                )
                billing_sub.save()

            # 7️⃣ Return response
            return Response(
                {
                    "message": (
                        "Insurance billing created successfully"
                        if is_insurance
                        else "Billing created successfully"
                    ),
                    "billing_code": billing_main.code,
                    "temp_bill_no": billing_main.temp_bill_no,
                    "is_insurance": is_insurance,
                    "summary": {
                        "total_amount": total_amount,
                        "total_discount": total_discount,
                        "net_amount": net_amount,
                        "insurance_claimable": insurance_claimable,
                        "patient_payable": patient_payable,
                    },
                },
                status=status.HTTP_201_CREATED,
            )

        except Exception as e:
            transaction.set_rollback(True)
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    # 🔁 Calculation logic reuse
    def calculate_totals(self, services):
        view = CalculateInsuranceView()
        view.request = self.request
        return view.post(self.request._request).data


class VisitDiagnosisCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data.copy()
        visit_id = data.get("visit")

        # 1️⃣ Auto-generate sequence number for this visit
        last_diagnosis = (
            VisitDiagnosis.objects.filter(visit=visit_id)
            .order_by("-sequence_no")
            .first()
        )
        next_sequence = (last_diagnosis.sequence_no + 1) if last_diagnosis else 1
        data["sequence_no"] = next_sequence

        serializer = VisitDiagnosisSerializer(data=data)
        if serializer.is_valid():
            serializer.save(
                diagnosed_by=request.user,
                created_by=request.user,
                code=generate_random_id("VDIAG"),
                branch=getattr(request.user, "branch", None),
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class InsuranceSchemeMasterListCreateView(APIView):
#     def get(self, request):
#         records = InsuranceSchemeMaster.objects.all()
#         print("records",records)
#         serializer = InsuranceSchemeMasterSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data = request.data.copy()
#         data['code'] = generate_random_id('ISM')
#         data['created_by'] = request.user.id
#         data['branch'] = request.user.branch

#         serializer = InsuranceSchemeMasterSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class InsuranceSchemeMasterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return InsuranceSchemeMaster.objects.get(code=code)
#         except InsuranceSchemeMaster.DoesNotExist:
#             return None

#     def get(self, request, code):
#         record = self.get_object(code)
#         if record:
#             serializer = InsuranceSchemeMasterSerializer(record)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         record = self.get_object(code)
#         if record:
#             serializer = InsuranceSchemeMasterSerializer(record, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, code):
#         record = self.get_object(code)
#         if record:
#             record.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class InsuranceSchemeMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("=== Inside GET: InsuranceSchemeMasterListCreateView ===")
        branch = request.user.branch
        try:
            records = InsuranceSchemeMaster.objects.filter(
                is_deactivate=False, branch=branch
            )
            print("✅ Records fetched successfully:", records)

            serializer = InsuranceSchemeMasterSerializer(records, many=True)
            print("✅ Serialized data length:", len(serializer.data))

            return Response(serializer.data)
        except Exception as e:
            print("❌ Error in GET /master/insurancescheme/:", str(e))
            import traceback

            traceback.print_exc()
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):

        data = request.data.copy()
        print(
            "ppppppppppppppp",
            data,
            "----",
            request.user.id,
            "----",
            request.user.branch,
        )
        data["code"] = generate_random_id("ISM")
        data["created_by"] = request.user.id
        data["branch_id"] = request.user.branch.id

        serializer = InsuranceSchemeMasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("00000000000000000000", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InsuranceSchemeMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        print(f"=== Fetching object with code: {code} ===")
        try:
            obj = InsuranceSchemeMaster.objects.get(code=code)
            print("✅ Object found:", obj)
            return obj
        except InsuranceSchemeMaster.DoesNotExist:
            print("❌ Object not found for code:", code)
            return None
        except Exception as e:
            print("❌ Unexpected error fetching object:", str(e))
            import traceback

            traceback.print_exc()
            return None

    def get(self, request, code):
        print(f"=== Inside GET single record for code: {code} ===")
        record = self.get_object(code)
        if record:
            serializer = InsuranceSchemeMasterSerializer(record)
            print("✅ Record serialized:", serializer.data)
            return Response(serializer.data)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        print(f"=== Inside PUT for code: {code} ===")
        record = self.get_object(code)
        if record:
            print("✅ Record found, updating with data:", request.data)
            serializer = InsuranceSchemeMasterSerializer(record, data=request.data)
            if serializer.is_valid():
                print("✅ Serializer valid — saving update.")
                serializer.save()
                print("✅ Record updated successfully.")
                return Response(serializer.data)
            print("❌ Validation errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        print("❌ Record not found for update.")
        return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        print(f"=== Inside DELETE for code: {code} ===")
        record = self.get_object(code)
        if record:
            print("✅ Record found — deleting:", record)
            record.delete()
            print("✅ Record deleted successfully.")
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class OpdBillingTemperLiveListCreateView(APIView):
    """
    POST → Create new billing temp record
    GET → List all billing temp records
    """

    def get(self, request):
        records = OpdBillingTemperLive.objects.all()
        serializer = OpdBillingTemperLiveSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()

        # Auto-generate unique codes
        data["code"] = generate_random_id("TEM")
        if not data.get("requisition_id"):
            data["requisition_id"] = generate_random_id("REQ")

        serializer = OpdBillingTemperLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user if request.user.is_authenticated else None
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OpdBillingTemperLiveDetailView(APIView):
    """
    GET → Retrieve
    PUT/PATCH → Update
    DELETE → Soft Delete
    """

    def get_object(self, code):
        return get_object_or_404(OpdBillingTemperLive, code=code)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = OpdBillingTemperLiveSerializer(record)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, code):
        record = self.get_object(code)
        data = request.data.copy()
        data["updated_by"] = request.user.id if request.user.is_authenticated else None
        serializer = OpdBillingTemperLiveSerializer(record, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, code):
        record = self.get_object(code)
        serializer = OpdBillingTemperLiveSerializer(
            record, data=request.data, partial=True
        )
        if serializer.is_valid():
            serializer.save(
                updated_by=request.user if request.user.is_authenticated else None
            )
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response(
            {"message": "Record deactivated successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )


# class OpdBillingCreateAPIView(APIView):

#     """
#     API to create OPD Billing Main + Sub records (Insurance or Cash flow)
#     """

#     def post(self, request):
#         if not request.user.is_authenticated:
#             return Response({"status": False, "message": "User not authenticated"}, status=401)
#         try:
#             with transaction.atomic():
#                 # 1️⃣ Extract data from request
#                 billing_data = request.data
#                 visit_id = billing_data.get('visit_id')
#                 branch_id = request.user.branch.id

#                 # 2️⃣ Get related objects
#                 branch = get_object_or_404(Branch, id=branch_id)
#                 visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)
#                 billling=BillingGroupTariffLinkLive.objects.filter(billing_group_name=visit.billing_group).last()
#                 print("billling",billling)
#                 uhid = visit.uhid

#                 # 3️⃣ Generate main bill code
#                 bill_code = generate_random_id('OBM')
#                 print("qqqqqqqqqqqqq",request.user,branch)
#                 # 4️⃣ Create OPD Billing Main
#                 main_bill = OpdBillingMainLive.objects.create(
#                     code=bill_code,
#                     branch=branch,
#                     uhid=uhid,
#                     visit_no=visit,
#                     bill_no=generate_random_id('OBL'),
#                     service_charge=billing_data.get('service_charge', 0),
#                     quantity=billing_data.get('quantity', 0),
#                     discount=billing_data.get('discount', 0),
#                     payable_amount=billing_data.get('payable_amount', 0),
#                     net_amount=billing_data.get('net_amount', 0),
#                     paid_amount=billing_data.get('paid_amount', 0),
#                     outstanding_amount=billing_data.get('outstanding_amount', 0),
#                     payment_mode=billing_data.get('payment_mode'),
#                     bill_status='active',
#                     payment_status=billing_data.get('payment_status', 'pending'),
#                     insurance_amt=billing_data.get('insurance_amt', 0),
#                     claim_status=billing_data.get('claim_status', 'pending'),
#                     claim_amt=billing_data.get('claim_amt', 0),
#                     created_by=request.user,
#                 )

#                 # 5️⃣ Create Sub Bill Entries
#                 for service in billing_data.get('services', []):
#                     print("service------",service)
#                     sub_code = generate_random_id('OBS')  # Billing Sub Code
#                     service_obj = get_object_or_404(ServiceChargeMasterLive, service_service=service['service_code'],tariff_name=billling.tariff.code)
#                     print("service_obj------",service_obj)

#                     OpdBillingSubLive.objects.create(
#                         code=sub_code,
#                         branch=branch,
#                         bill_no=main_bill,
#                         service_name=service_obj,
#                         service_charge=service.get('charge', 0),
#                         quantity=service.get('quantity', 1),
#                         discount=service.get('discount', 0),
#                         payable_amount=service.get('payable_amount', 0),
#                         net_amount=service.get('net_amount', 0),
#                         paid_amount=service.get('paid_amount', 0),  # co-pay by patient
#                         outstanding_amount=service.get('outstanding_amount', 0),  # insurance portion
#                         created_by=request.user
#                     )

#                 # ✅ Success response
#                 return Response({
#                     "status": True,
#                     "message": "OPD Billing created successfully",
#                     "bill_code": main_bill.code,
#                     "bill_no": main_bill.bill_no,
#                     "insurance_amt": main_bill.insurance_amt,
#                     "claim_status": main_bill.claim_status,
#                 }, status=status.HTTP_201_CREATED)

#         except Exception as e:
#             print("qqqqqqqqqqqqq",request.user,e)
#             return Response({
#                 "status": False,
#                 "message": str(e)
#             }, status=status.HTTP_400_BAD_REQUEST)


# class OpdBillingCreateAPIView(APIView):
#     """
#     Create final OPD bill (main + sub) using existing temp rows.
#     Also generates lab pending & results for test services.
#     """

#     def post(self, request):
#         if not request.user.is_authenticated:
#             return Response(
#                 {"status": False, "message": "User not authenticated"}, status=401
#             )

#         try:
#             with transaction.atomic():
#                 billing_data = request.data
#                 print("billing_data----------->>", billing_data)
#                 visit_id = billing_data.get("visit_id")
#                 if not visit_id:
#                     return Response(
#                         {"status": False, "message": "visit_id is required"}, status=400
#                     )

#                 branch = get_object_or_404(Branch, id=request.user.branch.id)
#                 visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)
#                 uhid = visit.uhid

#                 # Temp rows for this visit
#                 temp_qs = OpdBillingTemperLive.objects.filter(
#                     visit_no=visit, branch=branch, is_deactivate=False
#                 )
#                 temp_qty = OpdBillingTemperLive.objects.filter(
#                     visit_no=visit, branch=branch, is_deactivate=False
#                 ).count()

#                 if not temp_qs.exists():
#                     return Response(
#                         {
#                             "status": False,
#                             "message": "No temp billing rows found for this visit",
#                         },
#                         status=400,
#                     )

#                 # Totals from temp rows
#                 total_amount = sum(t.total_amount for t in temp_qs)
#                 total_discount = sum(t.discount for t in temp_qs)
#                 net_amount = sum(t.net_ammount for t in temp_qs)

#                 # Insurance scheme from billing group
#                 billling = BillingGroupTariffLinkLive.objects.filter(
#                     billing_group_name=visit.billing_group
#                 ).last()

#                 base_claim_type = None
#                 base_claim_value = 0
#                 if billling and hasattr(billling, "insurance_claim_type"):
#                     base_claim_type = billling.insurance_claim_type
#                     base_claim_value = billling.insurance_claim_value or 0

#                 # From request (frontend summary + overrides)
#                 manual_claim_amount = float(
#                     billing_data.get("insurance_claim_amount") or 0
#                 )
#                 override_claim_type = (
#                     billing_data.get("insurance_claim_type") or base_claim_type
#                 )
#                 override_claim_value = float(
#                     billing_data.get("insurance_claim_value") or base_claim_value
#                 )

#                 # ▶ Insurance calculation
#                 insurance_amt = 0.0
#                 paid_amount = 0.0
#                 patient_amt = 0.0
#                 outstanding_amount = 0.0

#                 if net_amount <= 0:
#                     insurance_amt = 0
#                     patient_amt = 0
#                 elif manual_claim_amount > 0:
#                     # User typed insurance coverage (e.g. 500) → patient = net - 500
#                     insurance_amt = min(manual_claim_amount, net_amount)
#                     patient_amt = net_amount - insurance_amt
#                 else:
#                     if override_claim_type == "percentage":
#                         # Example: 10% → patient 10%, insurance 90
#                         patient_amt = (net_amount * override_claim_value) / 100.0
#                         insurance_amt = net_amount - patient_amt
#                     else:
#                         # amount → co-pay (patient amount)
#                         patient_amt = min(override_claim_value, net_amount)
#                         insurance_amt = net_amount - patient_amt

#                 payment_mode = None
#                 # 🔴 Force payment status to PENDING always on bill creation
#                 payment_status = "pending"
#                 claim_status = billing_data.get("claim_status", "pending")
#                 outstanding_amount = billing_data.get(
#                     "outstanding_amount", outstanding_amount
#                 )

#                 # NOTE: request uses "loa_no", model uses "lou_no"
#                 lou_no = billing_data.get("loa_no") or billing_data.get("lou_no")
#                 claim_no = billing_data.get("claim_no")
#                 payable_amount = billing_data.get("paid_amount", paid_amount)
#                 # -------- Create OPD Billing Main --------
#                 main_bill = OpdBillingMainLive.objects.create(
#                     code=generate_random_id("OBM"),
#                     branch=branch,
#                     uhid=uhid,
#                     visit_no=visit,
#                     bill_no=generate_random_id("OBL"),
#                     service_charge=total_amount,
#                     quantity=temp_qty,  # வேண்டும்னா total qty சேர்க்கலாம்
#                     discount=total_discount,
#                     payable_amount=net_amount,  # net after discount
#                     net_amount=net_amount,
#                     paid_amount=0,  # patient payable (still stored, but status is PENDING)
#                     outstanding_amount=payable_amount,  # insurance part
#                     payment_mode=payment_mode,
#                     bill_status="active",
#                     payment_status=payment_status,  # ALWAYS "pending"
#                     insurance_amt=outstanding_amount,
#                     claim_status=claim_status,
#                     lou_no=lou_no,
#                     claim_no=claim_no,
#                     claim_amt=str(insurance_amt),
#                     created_by=request.user,
#                 )

#                 # Ratio for splitting per-service co-pay / insurance
#                 patient_ratio = (patient_amt / net_amount) if net_amount > 0 else 0

#                 # Common PTID for this visit (if already exists reuse)
#                 existing_pending = (
#                     PendingInvestigationmainLive.objects.filter(
#                         branch=branch, uhid=uhid, visit_id=visit, is_deactivate=False
#                     )
#                     .order_by("-created_at")
#                     .first()
#                 )
#                 ptid = (
#                     existing_pending.ptid
#                     if existing_pending
#                     else generate_random_id("PTID")
#                 )

#                 # -------- Sub bills + Lab creation --------
#                 for temp in temp_qs:
#                     service_obj = temp.service_name
#                     sm = service_obj.service_service  # ServiceMasterLive
#                     service_net = temp.net_ammount

#                     service_patient = round(service_net * patient_ratio, 2)
#                     service_insurance = service_net - service_patient

#                     OpdBillingSubLive.objects.create(
#                         code=generate_random_id("OBS"),
#                         branch=branch,
#                         bill_no=main_bill,
#                         service_name=service_obj,
#                         service_charge=temp.service_charge,
#                         quantity=temp.quantity,
#                         discount=temp.discount,
#                         payable_amount=service_net,
#                         net_amount=service_net,
#                         paid_amount=service_patient,
#                         outstanding_amount=service_insurance,
#                         created_by=request.user,
#                     )

#                     # ---- Lab Pending + Result (if service is test) ----
#                     # ---- Lab Pending + Result (if service is test) ----
#                     is_test = ServiceTestLive.objects.filter(
#                         test_name=service_obj.service_service,
#                         is_deactivate=False
#                     ).exists()

#                     if is_test:
#                         test_id_str = generate_random_id("TST")
#                         requisition_id = temp.requisition_id or generate_random_id("REQ")

#                         # 1️⃣ Pending Investigation (ONE per service/profile)
#                         pending_obj = PendingInvestigationmainLive.objects.create(
#                             code=generate_random_id("PIL"),
#                             branch=branch,
#                             ptid=ptid,
#                             test_id=test_id_str,
#                             uhid=uhid,
#                             visit_id=visit,
#                             bill_no=main_bill,
#                             profile_id=str(sm.code),
#                             profile_name=sm.service_name,
#                             department=str(sm.service_department) if sm.service_department else "",
#                             sub_department=str(sm.service_sub_department) if sm.service_sub_department else "",
#                             outsource=bool(sm.outsource),
#                             date_time=timezone.now(),
#                             location=getattr(request.user, "location", None),
#                             requisition_id=requisition_id,
#                             created_by=request.user,
#                         )

#                         # 2️⃣ Create LabResultEntry for EACH analyte
#                         service_tests = ServiceTestLive.objects.filter(
#                             test_name=sm,
#                             is_deactivate=False
#                         )

#                         for st in service_tests:
#                             LabResultEntryLive.objects.create(
#                                 code=generate_random_id("LAB"),
#                                 branch=branch,
#                                 test_id=pending_obj,
#                                 service_name=st.test_name,  # analyte
#                                 range="",          # will be filled at result entry
#                                 value="",          # EMPTY initially
#                                 units=st.units,
#                                 outsource=bool(sm.outsource),
#                                 status=None,
#                                 requisition_id=requisition_id,
#                                 created_by=request.user,
#                             )
#                 # -------- Temp rows deactivate (soft delete) --------
#                 temp_qs.delete()

#                 # -------- Visit status update --------
#                 # visit model-ல் 'visit_status' field இருக்கிறது என்று assume பண்ணிருக்கேன்
#                 visit.visit_status = "processing"
#                 visit.save(update_fields=["visit_status"])

#                 return Response(
#                     {
#                         "status": True,
#                         "message": "OPD Billing created successfully",
#                         "bill_code": main_bill.code,
#                         "bill_no": main_bill.bill_no,
#                         "insurance_amt": main_bill.insurance_amt,
#                         "claim_status": main_bill.claim_status,
#                         "payment_status": main_bill.payment_status,
#                     },
#                     status=status.HTTP_201_CREATED,
#                 )

#         except Exception as e:
#             print("❌ Error in OpdBillingCreateAPIView:", e)
#             return Response(
#                 {"status": False, "message": str(e)}, status=status.HTTP_400_BAD_REQUEST
#             )



class OpdBillingCreateAPIView(APIView):

    def post(self, request):
        if not request.user.is_authenticated:
            return Response({"status": False, "message": "Unauthenticated"}, status=401)

        try:
            with transaction.atomic():

                billing_data = request.data
                visit_id = billing_data.get("visit_id")
                if not visit_id:
                    return Response({"message": "visit_id required"}, status=400)

                branch = request.user.branch
                visit = get_object_or_404(PatientVisitMainsLive, visit_id=visit_id)
                uhid = visit.uhid

                # -----------------------------
                # TEMP BILLING ROWS
                # -----------------------------
                temp_qs = OpdBillingTemperLive.objects.filter(
                    visit_no=visit,
                    branch=branch,
                    is_deactivate=False
                )

                if not temp_qs.exists():
                    return Response({"message": "No temp rows"}, status=400)

                # -----------------------------
                # FINANCIAL TOTALS (OLD LOGIC)
                # -----------------------------
                total_amount = sum(t.total_amount for t in temp_qs)
                total_discount = sum(t.discount for t in temp_qs)
                net_amount = sum(t.net_ammount for t in temp_qs)

                payment_status = "pending"

                # -----------------------------
                # CREATE BILL MAIN (UNCHANGED)
                # -----------------------------
                main_bill = OpdBillingMainLive.objects.create(
                    code=generate_random_id("OBM"),
                    branch=branch,
                    uhid=uhid,
                    visit_no=visit,
                    bill_no=generate_random_id("OBL"),
                    service_charge=total_amount,
                    quantity=temp_qs.count(),
                    discount=total_discount,
                    payable_amount=net_amount,
                    net_amount=net_amount,
                    paid_amount=0,
                    outstanding_amount=net_amount,
                    payment_status=payment_status,
                    bill_status="active",
                    created_by=request.user
                )

                # -----------------------------
                # 🔑 PTID — CREATE ONCE PER VISIT
                # -----------------------------
                existing_ptid = PendingInvestigationmainLive.objects.filter(
                    branch=branch,
                    uhid=uhid,
                    visit_id=visit,
                    is_deactivate=False
                ).values_list("ptid", flat=True).first()

                ptid = existing_ptid or generate_random_id("PTID")

                # -----------------------------
                # SUB BILL + LIS CREATION
                # -----------------------------
                for temp in temp_qs:
                    service_obj = temp.service_name
                    sm = service_obj.service_service

                    # ---- Sub Bill (OLD) ----
                    OpdBillingSubLive.objects.create(
                        code=generate_random_id("OBS"),
                        branch=branch,
                        bill_no=main_bill,
                        service_name=service_obj,
                        service_charge=temp.service_charge,
                        quantity=temp.quantity,
                        discount=temp.discount,
                        payable_amount=temp.net_ammount,
                        net_amount=temp.net_ammount,
                        created_by=request.user
                    )

                    # -------------------------
                    # LIS CHECK (NEW)
                    # -------------------------
                    service_tests = ServiceTestLive.objects.filter(
                        test_name=sm,
                        is_deactivate=False
                    )

                    if not service_tests.exists():
                        continue  # Not a lab service

                    test_id = generate_random_id("TST")
                    requisition_id = temp.requisition_id or generate_random_id("REQ")

                    # -------------------------
                    # PENDING INVESTIGATION
                    # -------------------------
                    pending = PendingInvestigationmainLive.objects.create(
                        code=generate_random_id("PIL"),
                        branch=branch,
                        ptid=ptid,
                        test_id=test_id,
                        uhid=uhid,
                        visit_id=visit,
                        bill_no=main_bill,
                        profile_id=str(sm.code),
                        profile_name=sm.service_name,
                        department=str(sm.service_department or ""),
                        sub_department=str(sm.service_sub_department or ""),
                        outsource=bool(sm.outsource),
                        date_time=timezone.now(),
                        location=None,
                        requisition_id=requisition_id,
                        created_by=request.user
                    )

                    # -------------------------
                    # LAB RESULT ENTRIES
                    # -------------------------
                    for st in service_tests:
                        LabResultEntryLive.objects.create(
                            code=generate_random_id("LAB"),
                            branch=branch,
                            test_id=pending,
                            service_name=st.test_name,
                            value="",   # filled later
                            range="",   # snapshot later
                            units=st.units,
                            outsource=bool(sm.outsource),
                            requisition_id=requisition_id,
                            created_by=request.user
                        )

                # -----------------------------
                # CLEANUP TEMP ROWS
                # -----------------------------
                temp_qs.delete()

                visit.visit_status = "processing"
                visit.save(update_fields=["visit_status"])

                return Response({
                    "status": True,
                    "bill_no": main_bill.bill_no,
                    "ptid": ptid
                }, status=201)

        except Exception as e:
            return Response({"error": str(e)}, status=400)


from django.utils.dateparse import parse_date
from django.db.models import Sum

# (other imports as before)


class OpdBillingCombinedReportAPIView(APIView):
    """
    GET params:
      - from_date (YYYY-MM-DD)
      - to_date   (YYYY-MM-DD)
      - uhid (optional)
      - bill_no (optional)
      - status (optional) : "Paid" or "Pending" (case-insensitive)
    Response:
      {
        filters: {...},
        summary: [...],        # list of bills (bill-level numbers + paid/insurance/claim_pending)
        itemized: { bill_no: [ ... ] },
        totals: {...}          # includes DB aggregates + insurance totals
      }
    """

    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        try:
            from_date = request.GET.get("from_date") or request.GET.get("start_date")
            to_date = request.GET.get("to_date") or request.GET.get("end_date")
            uhid = request.GET.get("uhid")
            bill_no = request.GET.get("bill_no")
            status_filter = request.GET.get("status")  # optional: "Paid" or "Pending"

            # Default base filter: include Paid OR Insurance_Pending
            base_q = Q(payment_status__iexact="paid") | Q(
                payment_status__iexact="insurance_pending"
            )
            if status_filter:
                sf = status_filter.strip().lower()
                if sf == "paid":
                    base_q = Q(payment_status__iexact="paid") | Q(
                        payment_status__iexact="insurance_pending"
                    )
                elif sf == "pending":
                    base_q = Q(payment_status__iexact="pending") | Q(
                        payment_status__isnull=True
                    )
                else:
                    base_q = Q(payment_status__iexact=status_filter)

            # Query bills
            bills_qs = (
                OpdBillingMainLive.objects.filter(
                    base_q, is_deactivate=False, branch=branch
                )
                .select_related("uhid", "visit_no")
                .order_by("-bill_date_time")
            )

            # Apply filters
            if bill_no:
                bills_qs = bills_qs.filter(
                    bill_no=bill_no, is_deactivate=False, branch=branch
                )
            else:
                if from_date:
                    d1 = parse_date(from_date)
                    if d1:
                        bills_qs = bills_qs.filter(
                            bill_date_time__date__gte=d1,
                            is_deactivate=False,
                            branch=branch,
                        )
                if to_date:
                    d2 = parse_date(to_date)
                    if d2:
                        bills_qs = bills_qs.filter(
                            bill_date_time__date__lte=d2,
                            is_deactivate=False,
                            branch=branch,
                        )
                if uhid:
                    bills_qs = bills_qs.filter(
                        uhid__code=uhid, is_deactivate=False, branch=branch
                    )

            # Preload items and nested service relation
            items_qs = (
                OpdBillingSubLive.objects.filter(
                    bill_no__in=bills_qs, is_deactivate=False, branch=branch
                )
                .select_related(
                    "bill_no", "service_name", "service_name__service_service"
                )
                .order_by("bill_no__bill_no", "created_at")
            )

            # Group items by bill_no
            items_by_bill = {}
            for it in items_qs:
                key = it.bill_no.bill_no if it.bill_no else None
                items_by_bill.setdefault(key, []).append(it)

            # Build summary + itemized
            summary_serialized = []
            itemized = {}

            for bill in bills_qs:
                bill_key = bill.bill_no
                bill_items = items_by_bill.get(bill_key, [])

                # Prepare minimal item serialization
                serialized_items = []
                for it in bill_items:
                    item_net = float(getattr(it, "net_amount") or 0.0)
                    item_charge = float(getattr(it, "service_charge") or 0.0)
                    item_qty = int(getattr(it, "quantity") or 0)
                    item_discount = float(getattr(it, "discount") or 0.0)

                    # Resolve service label with fallbacks
                    scm = getattr(it, "service_name", None)
                    service_label = None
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

                    serialized_items.append(
                        {
                            "service_name": service_label,
                            "service_charge": round(item_charge, 2),
                            "quantity": item_qty,
                            "discount": round(item_discount, 2),
                            "net_amount": round(item_net, 2),
                        }
                    )

                itemized[bill_key] = serialized_items

                # Bill-level values (safe)
                bill_net = float(bill.net_amount or 0.0)
                bill_paid = float(bill.paid_amount or 0.0)
                bill_paid_claim_amt = float(bill.paid_claim_amt or 0.0)

                # claim_pending = net - paid - insurance_claimed (not negative)
                claim_pending = round(
                    max(0.0, bill_net - bill_paid - bill_paid_claim_amt), 2
                )

                summary_serialized.append(
                    {
                        "code": bill.code,
                        "bill_no": bill.bill_no,
                        "bill_date_time": bill.bill_date_time.strftime(
                            "%Y-%m-%d %H:%M:%S"
                        ),
                        "uhid": bill.uhid.code if bill.uhid else None,
                        "patient_name": (
                            getattr(bill.uhid, "first_name", None)
                            if bill.uhid
                            else None
                        ),
                        "service_charge": round(float(bill.service_charge or 0.0), 2),
                        "quantity": int(bill.quantity or 0),
                        "discount": round(float(bill.discount or 0.0), 2),
                        "payable_amount": round(float(bill.payable_amount or 0.0), 2),
                        "net_amount": round(bill_net, 2),
                        "paid_amount": round(bill_paid, 2),
                        "bill_paid_claim_amt": round(bill_paid_claim_amt, 2),
                        "claim_pending": claim_pending,
                        "payment_mode": bill.payment_mode,
                        "status": bill.payment_status,
                        "items_count": len(serialized_items),
                    }
                )

            # DB aggregates
            raw_totals = bills_qs.aggregate(
                total_service_charge=Sum("service_charge"),
                total_payable=Sum("payable_amount"),
                total_net=Sum("net_amount"),
                total_paid=Sum("paid_amount"),
                total_outstanding=Sum("outstanding_amount"),
                total_quantity=Sum("quantity"),
                total_discount=Sum("discount"),
            )
            totals = {k: (v or 0) for k, v in raw_totals.items()}

            # Insurance aggregates computed from per-bill summaries
            total_insurance_claimed = 0.0
            total_claim_pending = 0.0
            for s in summary_serialized:
                total_insurance_claimed += float(s.get("bill_paid_claim_amt", 0) or 0)
                total_claim_pending += float(s.get("claim_pending", 0) or 0)

            totals["total_insurance_claimed"] = round(total_insurance_claimed, 2)
            totals["total_claim_pending"] = round(total_claim_pending, 2)

            return Response(
                {
                    "filters": {
                        "from_date": from_date,
                        "to_date": to_date,
                        "uhid": uhid,
                        "bill_no": bill_no,
                        "status": status_filter,
                    },
                    "summary": summary_serialized,
                    "itemized": itemized,
                    "totals": totals,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            print("❌ Error in OpdBillingCombinedReportAPIView:", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


from django.db.models import Sum, Count, F, FloatField, ExpressionWrapper, Q

# class CorporateStatementReportView(APIView):
#     def get(self, request):
#         from_date = request.GET.get('from_date')
#         to_date = request.GET.get('to_date')
#         corporate_id = request.GET.get('corporate_id')  # CorporateMasterLive.code

#         filters = {}
#         if from_date and to_date:
#             filters['bill_no__bill_date_time__date__range'] = [from_date, to_date]
#         if corporate_id:
#             filters['service_name__tariff_name__InsuranceSchemeMaster__insurance_name__code'] = corporate_id
#         print("Filters applied:", filters)
#         # Join chain and summarize
#         qs = (
#             OpdBillingSubLive.objects.filter(**filters)
#             .values(
#                 'service_name__tariff_name__InsuranceSchemeMaster__insurance_name__corporate_name'
#             )
#             .annotate(
#                 total_service_charge=Sum('service_charge'),
#                 total_discount=Sum('discount'),
#                 total_net=Sum('net_amount'),
#                 total_paid=Sum('paid_amount'),
#                 total_outstanding=Sum('outstanding_amount'),
#             )
#             .order_by('service_name__tariff_name__InsuranceSchemeMaster__insurance_name__corporate_name')
#         )
#         print("--------------------",qs)
#         data = list(qs)
#         return Response({"corporate_summary": data}, status=status.HTTP_200_OK)


class CorporateStatementReportView(APIView):
    def get(self, request):
        branch=request.user.branch
        from_date = request.GET.get("from_date")
        to_date = request.GET.get("to_date")
        corporate_id = request.GET.get("corporate_id")  # code

        filters = {}
        if from_date and to_date:
            filters["bill_no__bill_date_time__date__range"] = [from_date, to_date]
        if corporate_id:
            filters[
                "service_name__tariff_name__InsuranceSchemeMaster__insurance_name__code"
            ] = corporate_id

        qs = (
            OpdBillingSubLive.objects.filter(**filters,is_deactivate=False,branch=branch)
            .values(
                corporate_name=F(
                    "service_name__tariff_name__InsuranceSchemeMaster__insurance_name__corporate_name"
                ),
            )
            .annotate(
                total_service_charge=Sum("service_charge"),
                total_discount=Sum("discount"),
                total_net=Sum("net_amount"),
                total_paid=Sum("paid_amount"),
                total_outstanding=Sum("outstanding_amount"),
            )
            .order_by("corporate_name")
        )

        data = list(qs)

        totals = {
            "total_billed": sum(i["total_service_charge"] or 0 for i in data),
            "total_paid": sum(i["total_paid"] or 0 for i in data),
            "total_outstanding": sum(i["total_outstanding"] or 0 for i in data),
        }

        return Response(
            {
                "records": data,
                "totals": totals,
            },
            status=status.HTTP_200_OK,
        )


from collections import OrderedDict


class OpenVisitsWithPatientAPIView(APIView):
    """
    Response shape:

    [
      {
        "uhid": "UHID123",
        "patient": {...},
        "visits": [ {...}, ... ]  # can be empty list
      }
    ]
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, uhid_param):
        qs = PatientVisitMainsLive.objects.filter(
            is_deactivate=False,
            visit_status="open",
        ).select_related("uhid")

        if uhid_param:
            qs = qs.filter(uhid__uhid__iexact=uhid_param)

        qs = qs.order_by("-created_at")

        grouped = OrderedDict()

        # 1) group pannara existing logic
        for visit in qs:
            patient = visit.uhid
            if not patient:
                continue

            uhid = patient.uhid

            if uhid not in grouped:
                grouped[uhid] = {
                    "uhid": uhid,
                    "patient": PatientsRegistrationsAllInOneLiveSerializer(
                        patient
                    ).data,
                    "visits": [],
                }

            grouped[uhid]["visits"].append(PatientVisitMainsLiveSerializer(visit).data)

        # 2) inga thaan pudhu logic:
        # specific UHID ketaachu, aana open visit illa → patient details kuda return pannanum
        if uhid_param and uhid_param not in grouped:
            patient = PatientsRegistrationsAllInOneLive.objects.filter(
                uhid__iexact=uhid_param
            ).first()

            if patient:
                grouped[patient.uhid] = {
                    "uhid": patient.uhid,
                    "patient": PatientsRegistrationsAllInOneLiveSerializer(
                        patient
                    ).data,
                    "visits": [],  # IMPORTANT: empty list
                }

        return Response(list(grouped.values()), status=status.HTTP_200_OK)
