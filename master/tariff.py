from .models import *
from registration.models import *
from in_patient.models import *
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
from Bbhimsv2_backend.utils import save_audit

class ServiceDepartmentDependingView(APIView):
    def get_object(self, code):
        try:
            return ServiceSubDepartmentLive.objects.filter(service_department=code)
        except ServiceSubDepartmentLive.DoesNotExist:
            return None

    def get(self, request, code):
        print("the get is working ")
        records = self.get_object(code)
        if records:
            serializer = ServiceSubDepartmentLiveSerializer(records, many=True)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)


class ServiceSubCategoryDependingView(APIView):
    def get_object(self, code):
        try:
            return ServiceSubCategoryLive.objects.filter(service_category=code)
        except ServiceSubCategoryLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ServiceSubCategoryAPISerializer(records, many=True)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)


# maniii
class ServiceMasterByCodeView(APIView):
    """
    Get ServiceMaster records by code_name and type.
    Example: /api/service-by-code/?code_name=DEPT01&type=department
             /api/service-by-code/?code_name=SUB01&type=subdepartment
    """

    def get(self, request):
        try:
            code_name = request.GET.get("code_name")
            code_type = request.GET.get("type")  # 'department' or 'subdepartment'
            print("code_name:1", code_name)
            print("code_type:1", code_type)
            if not code_name or not code_type:
                return Response(
                    {"detail": "Both 'code_name' and 'type' are required."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if code_type.lower() == "department":
                # Filter services by department code
                services = ServiceMasterLive.objects.filter(
                    service_department=code_name, is_deactivate=False
                )
                print("department else is working ", services)

            elif code_type.lower() == "subdepartment":
                # Filter services by sub-department code
                print("tr else is working ", code_name)
                services = ServiceMasterLive.objects.filter(
                    service_sub_department=code_name, is_deactivate=False
                )
                print("subdepartment else is working ", services)

            else:
                return Response(
                    {
                        "detail": "Invalid type. Must be 'department' or 'subdepartment'."
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if not services.exists():
                return Response(
                    {"detail": "No services found for this code."},
                    status=status.HTTP_404_NOT_FOUND,
                )

            serializer = ServiceMasterLiveViewSerializer(services, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ServiceRangeLiveListCreateView(APIView):
    def get(self, request):
        records = ServiceTestLive.objects.all()
        print("records", records)
        serializer = ServiceTestLiveSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SVRG")  # auto code
        data["created_by"] = request.user.id
        serializer = ServiceTestLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceRangeRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            print("the ocdse is ", code)
            return ServiceTestLive.objects.get(test_name=code)
        except ServiceTestLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = ServiceTestLive.objects.filter(test_name=code)
        print("the recordsssss are ", records)
        if records:
            serializer = ServiceTestLiveSerializerView(records, many=True)
            return Response(serializer.data)

        return Response(status=status.HTTP_404_NOT_FOUND)
#chandru
    # def put(self, request, code):
    #     if isinstance(request.data, str):
    #         data = json.loads(request.data)
    #         print("the data if is ", data)
    #     else:
    #         data = request.data.copy()
    #         print("the data elif is ", data)

    #     data["updated_by"] = request.user.id

    #     obj = self.get_object(code)
    #     print("the obj uis ", obj)
    #     print("the data uis ", data)
    #     if obj:
    #         # Update existing record

    #         serializer = ServiceTestLiveSerializerView(obj, data=data)
    #         if serializer.is_valid():
    #             serializer.save()
    #     else:
    #         # Create new record
    #         data["code"] = generate_random_id("SVRG")  # auto code
    #         data["created_by"] = request.user.id
    #         serializer = ServiceTestLiveSerializerView(data=data)

    #     if serializer.is_valid():
    #         serializer.save()
    #         print("the serializer is valid ", serializer.validated_data)
    #         return Response(serializer.data)
    #     print("the serializer is errro ", serializer.errors)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#mani
    def put(self, request, code):

        # -------- Parse request data --------
        if isinstance(request.data, str):
            data = json.loads(request.data)
        else:
            data = request.data.copy()

        data["updated_by"] = request.user.id

        # -------- Resolve test_name (ServiceMasterLive) --------
        service = ServiceMasterLive.objects.filter(code=code).first()
        if not service:
            return Response(
                {"error": "Invalid service code"},
                status=status.HTTP_400_BAD_REQUEST
            )

        data["test_name_id"] = service.pk

        # -------- Resolve sample_type (STRING CODE → PK) --------
        sample_code = data.get("sample_type")
        if sample_code:
            sample = SampleMasterLive.objects.filter(code=sample_code).first()
            if not sample:
                return Response(
                    {"error": "Invalid sample type"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            data["sample_type_id"] = sample.pk


        # -------- Resolve tube_type (INT PK) --------
        tube_id = data.get("tube_type")
        if tube_id:
            tube = TubeTypeMaster.objects.filter(id=tube_id).first()
            if not tube:
                return Response(
                    {"error": "Invalid tube type"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            data["tube_type_id"] = tube.pk


        # -------- Find existing record --------
        obj = ServiceTestLive.objects.filter(test_name=service).first()

        if obj:
            # UPDATE
            serializer = ServiceTestLiveSerializerView(
                obj, data=data, partial=True
            )
        else:
            # CREATE
            data["code"] = generate_random_id("SVRG")
            data["created_by"] = request.user.id
            data["branch"] = request.user.branch.id   # 👈 correct
            serializer = ServiceTestLiveSerializerView(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  
    
    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)





class ProfileLiveListCreateView(APIView):
    def get(self, request):
        records = ProfileServiceLive.objects.all()
        print("records", records)
        serializer = ProfileServiceLiveSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("PSL")  # auto code
        data["profile_id"] = generate_random_id("PSPI")  # auto code
        data["created_by"] = request.user.id
        print("===data===", data)
        serializer = ProfileServiceLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            print("the ocdse is ", code)
            return ProfileServiceLive.objects.get(test_name=code)
        except ProfileServiceLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = ProfileServiceLive.objects.filter(test_name=code)
        print("the recordsssss are ", records)
        if records:
            serializer = ProfileServiceLiveSerializerView(records, many=True)
            return Response(serializer.data)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        if isinstance(request.data, str):
            data = json.loads(request.data)
            print("the data if is ", data)
        else:
            data = request.data.copy()
            print("the data elif is ", data)

        data["updated_by"] = request.user.id

        obj = self.get_object(code)
        print("the obj uis ", obj)
        print("the data uis ", data)
        if obj:
            # Update existing record

            serializer = ProfileServiceLiveSerializerView(obj, data=data)
            if serializer.is_valid():
                serializer.save()
        else:
            # Create new record
            data["code"] = generate_random_id("SVRG")  # auto code
            data["created_by"] = request.user.id
            serializer = ProfileServiceLiveSerializerView(data=data)

        if serializer.is_valid():
            serializer.save()
            print("the serializer is valid ", serializer.validated_data)
            return Response(serializer.data)
        print("the serializer is errro ", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class ProfilemainListCreateView(APIView):
    def get(self, request):
        records = ProfileServiceMain.objects.all()
        print("records", records)
        serializer = ProfileServiceMainSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("d=a=t=a=", data)
        serializer = ProfileServiceMainSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OpdPackageMasterLiveView(APIView):
    def get(self, request):
        records = OpdPackageMasterLive.objects.all()
        print("records", records)
        serializer = OpdPackageMastersLiveSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("===d=a=t=a===", data)
        serializer = OpdPackageMastersLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileMasterByCodeView(APIView):
    """
    Get ServiceMaster records by code_name and type.
    Example: /api/service-by-code/?code_name=DEPT01&type=department
             /api/service-by-code/?code_name=SUB01&type=subdepartment
    """

    def get(self, request):
        try:
            code_name = request.GET.get("code_name")
            code_type = request.GET.get("type")  # 'department' or 'subdepartment'

            if not code_name or not code_type:
                return Response(
                    {"detail": "Both 'code_name' and 'type' are required."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            print("codeaaaaa_name:", code_name)
            print("code_sddtype:", code_type)
            if code_type.lower() == "department":
                # Filter services by department code
                services = ProfileServiceMain.objects.filter(
                    service_department_id=code_name
                )
                print("the sssssservucesa", services)
            elif code_type.lower() == "subdepartment":
                print("tr else is working ", type(code_name))
                # Filter services by sub-department code
                services = ProfileServiceMain.objects.filter(
                    service_sub_department_id=code_name
                )
                for ser in services:
                    print("Profile:", ser.profile)
                print("the servucesa", services)
            else:
                return Response(
                    {
                        "detail": "Invalid type. Must be 'department' or 'subdepartment'."
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            if not services.exists():
                return Response(
                    {"detail": "No services found for this code."},
                    status=status.HTTP_404_NOT_FOUND,
                )

            serializer = ProfileServiceMainSerializer(services, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            print("==e==", e)
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ProfileChargeMasterLiveView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ProfileChargeMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = ProfileChargeMasterLiveSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("===data===", data)

        # If single object, wrap it in a list
        if isinstance(data, dict) and "profiles" not in data:
            data = [data]
            for item in data:
                item["code"] = generate_random_id("PFSM")
        elif isinstance(data, dict) and "profiles" in data:
            data = data["profiles"]
            for item in data:
                item["code"] = generate_random_id("PFSM")

        serializer = ProfileChargeMasterLiveSerializerView(data=data, many=True)
        if serializer.is_valid():
            instances = serializer.save()  # Save returns list of instances
            for instance in instances:
                # 🔥 AUDIT LOG — CREATE
                save_audit(
                    request=request,
                    action="CREATE",
                    model_name="ProfileChargeMasterLive",
                    object_id=instance.code,
                    description=f"ProfileCharge created: {instance}",
                    user=request.user,
                )
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print("Serializer errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class Ipd_Services_Add(APIView):
    def get(self, request):
        try:
            billing_group = request.GET.get("billing_group")
            print("the billing group is ", billing_group)
            tariff_links = BillingGroupTariffLinkLive.objects.filter(
                billing_group_name_id=billing_group, is_deactivate=False
            )
            tariff_ids = [link.tariff_id for link in tariff_links]
            print(f"Tariff IDs hhh: {tariff_ids}")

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

            print(f"Services gggg Found: {services.count()}")

            # 5. Serialize Data
            service_data = []
            for service in services:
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
                        "insurance_claimable_percent": service.insurance_claimable_percent,
                    }
                )

            response_data = {
                "billing_group": {"code": billing_group},
                "tariffs_found": len(tariff_ids),
                "services_found": len(service_data),
                "services": service_data,
            }

            return Response(response_data)

        except Exception as e:
            import traceback

            print("❌ ERROR TRACEBACK ❌")
            traceback.print_exc()
            print("❌ ERROR MESSAGE:", e)
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class IpdBilling(APIView):
    def get(self, request, code):
        print("the code is ", code)
        records = ProfileChargeMasterLive.objects.all()
        print("records", records)
        serializer = ProfileChargeMasterLiveSerializerView(records, many=True)
        return Response(serializer.ssr)

    def post(self, request, code):
        try:
            data = request.data
            print("=== Incoming Data ===", data)

            uhid = data.get("uhid")
            admission_id = data.get("admission_id")
            billing_items = data.get("billing_items", [])

            # Parse JSON string if needed
            if isinstance(billing_items, str):
                import json

                billing_items = json.loads(billing_items)

            if not billing_items:
                return Response(
                    {"error": "No billing items provided"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # ------------------------------------------
            # Step 1: Calculate totals (for main billing)
            # ------------------------------------------
            total_service_charge = 0
            total_insurance_amt = 0
            total_qty = 0

            for item in billing_items:
                qty = float(item.get("quantity", 1))
                charge = float(item.get("charge", 0))
                ins_percent = float(item.get("insurance", 0))

                total_service_charge += charge * qty
                total_insurance_amt += (charge * qty) * (ins_percent / 100)
                total_qty += qty

            net_amt = total_service_charge - total_insurance_amt
            payable_amt = net_amt

            # ------------------------------------------
            # Step 2: Create ONE main billing record
            # ------------------------------------------
            main_data = {
                "code": generate_random_id("IPBLM"),
                "ipd_bill_no": generate_random_id("IPB"),
                "uhid": uhid,
                "admission_id": admission_id,
                "bill_types": "cash",
                "service_charge": total_service_charge,
                "discount": total_insurance_amt,
                "net_amt": net_amt,
                "payable_amt": payable_amt,
                "tot_qty": total_qty,
            }

            print("Main billing data:", main_data)
            main_serializer = IPDBillingMainLiveSerializerView(data=main_data)

            if not main_serializer.is_valid():
                print("❌ Main serializer errors:", main_serializer.errors)
                return Response(
                    main_serializer.errors, status=status.HTTP_400_BAD_REQUEST
                )

            main_instance = main_serializer.save()
            print("✅ Main record created:", main_instance.code)

            # ------------------------------------------
            # Step 3: Create MULTIPLE sub billing items
            # ------------------------------------------
            sub_records = []
            for item in billing_items:
                qty = float(item.get("quantity", 1))
                charge = float(item.get("charge", 0))
                insurance = float(item.get("insurance", 0))

                # Compute per-item values
                discount_amt = (charge * qty) * (insurance / 100)
                net_amt = (charge * qty) - discount_amt
                payable_amt = net_amt

                sub_data = {
                    "code": generate_random_id("IPBLS"),
                    "ipd_bill_no": main_instance.pk,  # ForeignKey to main billing
                    "uhid": uhid,
                    "admission_id": admission_id,
                    "service_name": item.get("service_name"),
                    "qty": qty,
                    "service_charge": charge,
                    "discount": discount_amt,
                    "net_amt": net_amt,
                    "payabl_amt": payable_amt,
                    "outstanding_amt": 0,  # optional
                }
                sub_serializer = IPDBillingSubLiveSerializerView(data=sub_data)
                if sub_serializer.is_valid():
                    sub_instance = sub_serializer.save()
                    sub_records.append(sub_serializer.data)
                else:
                    print("❌ Sub serializer error:", sub_serializer.errors)
                    # Rollback main record if sub fails
                    main_instance.delete()
                    return Response(
                        sub_serializer.errors, status=status.HTTP_400_BAD_REQUEST
                    )

            # ------------------------------------------
            # Step 4: Return success response
            # ------------------------------------------
            return Response(
                {
                    "message": "✅ Billing record created successfully",
                    "main": main_serializer.data,
                    "billing_items": sub_records,
                },
                status=status.HTTP_201_CREATED,
            )

        except Exception as e:
            print("❌ Error in IpdBilling:", e)
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class PackageServiceLive(APIView):
    def get(self, request):
        branch = request.user.branch
        records = OpdPackageMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = OpdPackageMasterLiveViewSerializer(records, many=True)
        return Response(serializer.data)


class ProfileChargeUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            print("the ocdse is ", code)
            return ProfileServiceMain.objects.get(service_sub_department=code)
        except ProfileServiceMain.DoesNotExist:
            return None

    def get(self, request, code):
        # Get ProfileServiceMain records for that sub-department
        records = ProfileServiceMain.objects.filter(service_sub_department=code)
        print("the recordsssss are ", records)

        profile_codes = list(records.values_list("profile__code", flat=True).distinct())
        print("Profile codes:", profile_codes)

        # Get related "live" profile records using the profile codes
        live_records = ProfileServiceLive.objects.filter(
            profile_name__code__in=profile_codes
        )
        print("Associated Service Tests (Live):", live_records)

        # 🔹 Get the service codes from live data
        live_codes = list(
            live_records.values_list("service_name__code", flat=True).distinct()
        )
        print("Live data service codes:", live_codes)

        # 🔹 Fetch service details from ServiceChargeMaster using those codes
        service_details = ServiceChargeMasterLive.objects.filter(
            service_service__in=live_codes
        )
        print(
            "Service details from ServiceChargeMaster:", list(service_details.values())
        )

        if records.exists():
            serializer_main = ProfileServiceMainSerializer(records, many=True)
            serializer_live = ServiceChargeMasterLiveSerializerCreate(
                service_details, many=True
            )
            print("the serializssssser live data is ", serializer_live.data)
            return Response(
                {
                    "profile_service_main": serializer_main.data,
                    "profile_service_live": serializer_live.data,
                },
                status=status.HTTP_200_OK,
            )

        return Response(
            {"detail": "No records found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, code):
        if isinstance(request.data, str):
            data = json.loads(request.data)
            print("the data if is ", data)
        else:
            data = request.data.copy()
            print("the data elif is ", data)

        data["updated_by"] = request.user.id

        obj = self.get_object(code)
        print("the obj uis ", obj)
        print("the data uis ", data)
        if obj:
            # Update existing record

            serializer = ProfileServiceMainSerializer(obj, data=data)
            if serializer.is_valid():
                serializer.save()
        else:
            # Create new record
            data["code"] = generate_random_id("SVRG")  # auto code
            data["created_by"] = request.user.id
            serializer = ProfileServiceMainSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            print("the serializer is valid ", serializer.validated_data)
            return Response(serializer.data)
        print("the serializer is errro ", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class ServiceMasterLiveRetrieveViewforcode(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            print("the code is", code)
            # Fetch all services for the given sub department
            return ServiceMasterLive.objects.filter(
                service_sub_department=code, is_deactivate=False
            )
        except Exception as e:
            print("Error fetching services:", e)
            return None

    def get(self, request, code):
        records = self.get_object(code)
        print("Sub-department code:", code)

        if records is not None and records.exists():
            print("Number of services:", records.count())

            all_tests = []  # to collect all related ServiceTestLive objects

            for rec in records:
                print(f"Service code: {rec.code} | Service name: {rec.service_name}")

                # Fetch all ServiceTestLive linked by service code
                service_tests = ServiceChargeMasterLive.objects.filter(
                    service_service=rec.code, is_deactivate=False
                )
                print("Associated Service Tests:", service_tests)

                # Extend the list with these test objects
                all_tests.extend(list(service_tests))

            # Remove duplicates if any (optional)
            all_tests = list(set(all_tests))

            # Serialize all collected test data
            serializer = ServiceChargeMasterLiveSerializerCreate(all_tests, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(
            {"error": "No records found."}, status=status.HTTP_404_NOT_FOUND
        )
