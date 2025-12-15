# views.py
import json
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import LabPendingInvestigationLive
from .serializers import *

# from .permissions import IsAdminUser
from django.shortcuts import get_object_or_404

from collections import defaultdict
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import LabPendingInvestigationLive
from master.models import ServiceMasterLive
from .serializers import LabPendingInvestigationtestLiveSerializer
from Bbhimsv2_backend.utils import save_audit

class LabPendingInvestigationListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        # Filter active paid investigations
        records = LabPendingInvestigationLive.objects.filter(
            is_deactivate=False, visit_id__payment_status="paid"
        )

        # Group investigations by UHID
        grouped_data = defaultdict(list)
        uhid_service_codes = defaultdict(set)

        for record in records:
            uhid = record.uhid.uhid if record.uhid else "Unknown UHID"
            grouped_data[uhid].append(record)
            if record.service_name and record.service_name.code:
                uhid_service_codes[uhid].add(record.service_name.code)

        result = []

        for uhid, investigations in grouped_data.items():
            service_codes = list(uhid_service_codes[uhid])

            # Fetch service charges from ServiceChargeMaster
            service_charges = ServiceChargeMasterLive.objects.filter(
                service_service__code__in=service_codes,
                service_service__is_deactivate=False,
            ).select_related("service_service")

            # Build service map with charges
            service_map = {}
            total_amount = 0.0

            for service_charge in service_charges:
                service = service_charge.service_service
                charges_value = service_charge.service_charge

                # Convert charges to proper types
                if charges_value is None:
                    charges_float = 0.0
                    charges_display = "0.0"
                elif isinstance(charges_value, str):
                    try:
                        charges_float = float(charges_value)
                        charges_display = charges_value  # Keep original string
                    except (ValueError, TypeError):
                        charges_float = 0.0
                        charges_display = "0.0"
                else:
                    charges_float = float(charges_value)
                    charges_display = str(charges_value)

                service_map[service.code] = {
                    "name": service.service_name,
                    "charges": charges_float,
                    "charges_display": charges_display,
                }

                total_amount += charges_float

            # Serialize investigations
            serializer = LabPendingInvestigationtestLiveSerializer(
                investigations, many=True
            )

            enriched_investigations = []
            for inv_data in serializer.data:
                service_code = inv_data.get("service_name")

                if service_code and service_code in service_map:
                    service_info = service_map[service_code]
                    inv_data["service_display_name"] = service_info["name"]
                    inv_data["charges"] = service_info["charges"]
                    inv_data["charges_display"] = service_info["charges_display"]
                else:
                    inv_data["service_display_name"] = "Unknown Service"
                    inv_data["charges"] = 0.0
                    inv_data["charges_display"] = "0.0"

                enriched_investigations.append(inv_data)

            result.append(
                {
                    "uhid": uhid,
                    "investigations": enriched_investigations,
                    "total_amount": total_amount,
                }
            )

        return Response(result, status=200)

    def post(self, request):
        self.check_permissions(request)
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        # data['order_id'] = generate_random_id('ORD')
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        serializer = LabPendingInvestigationtestLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LabPendingInvestigationRetrieveUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(
            LabPendingInvestigationLive, pk=code, is_deactivate=False
        )

    def get(self, request, code):
        print("fdafdfd")
        record = self.get_object(code)
        print("recordlllll", record)
        serializer = LabPendingInvestigationtestLiveSerializer(record)
        print("serializermmmmmmmdddddd", serializer)
        return Response(serializer.data)

    def put(self, request, code):
        self.check_permissions(request)
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can update entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        record = self.get_object(code)
        serializer = LabPendingInvestigationtestLiveSerializer(
            record, data=request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        self.check_permissions(request)
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can delete entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response(
            {"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT
        )


# views.py

from .models import SampleCollectedLive
from .serializers import (
    SampleCollectedLiveSerializer,
    SampleCollectedExportLiveSerializer,
)


# from .permissions import IsAdminUser  # Optional, use if needed
#
class SampleCollectedListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = SampleCollectedLive.objects.filter(is_deactivate=False)
        serializer = SampleCollectedLiveSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        serializer = SampleCollectedLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SampleCollectedRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(SampleCollectedLive, pk=code, is_deactivate=False)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = SampleCollectedLiveSerializer(record)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can update entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        record = self.get_object(code)
        serializer = SampleCollectedLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can delete entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response(
            {"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT
        )


class SampleCollectedExportAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        fields = request.data.get("fields", [])
        if not fields:
            return Response(
                {"detail": "Fields list is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id
        records = SampleCollectedLive.objects.filter(is_deactivate=False)
        serializer = SampleCollectedExportLiveSerializer(
            records, many=True, context={"fields": fields}
        )
        return Response(serializer.data, status=status.HTTP_200_OK)


class LabResultEntryListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = LabResultEntryLive.objects.filter(is_deactivate=False)
        serializer = LabResultEntryLiveSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id
        serializer = LabResultEntryLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LabResultEntryRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(LabResultEntryLive, code=code, is_deactivate=False)

    def get(self, request, code):
        instance = self.get_object(code)
        serializer = LabResultEntryLiveSerializer(instance)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can update entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        instance = self.get_object(code)
        serializer = LabResultEntryLiveSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can delete entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        instance = self.get_object(code)
        instance.is_deactivate = True
        instance.save()
        return Response(
            {"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT
        )


# validation record
class ValidationRecordListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ValidationRecordLive.objects.filter(is_deactivate=False)
        serializer = ValidationRecordLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id
        serializer = ValidationRecordLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ValidationRecordRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(ValidationRecordLive, code=code, is_deactivate=False)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = ValidationRecordLiveSerializer(record)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can update entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        record = self.get_object(code)
        serializer = ValidationRecordLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can delete entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response(
            {"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT
        )


class PendingInvestigationIPDListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PendingInvestigationIPDLive.objects.filter(is_deactivate=False)
        serializer = PendingInvestigationIPDLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id
        serializer = PendingInvestigationIPDLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PendingInvestigationIPDRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(
            PendingInvestigationIPDLive, code=code, is_deactivate=False
        )

    def get(self, request, code):
        instance = self.get_object(code)
        serializer = PendingInvestigationIPDLiveSerializer(instance)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can update entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        instance = self.get_object(code)
        serializer = PendingInvestigationIPDLiveSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can delete entries."},
                status=status.HTTP_403_FORBIDDEN,
            )

        instance = self.get_object(code)
        instance.is_deactivate = True
        instance.save()
        return Response(
            {"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT
        )


class PendingInvestigationIPDOnlyListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PendingInvestigationIPDLive.objects.filter(is_deactivate=False)
        serializer = PendingInvestigationIPDLiveSerializer(records, many=True)
        return Response(serializer.data)


class PendingInvestigationIPDSingleGetAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        record = get_object_or_404(
            PendingInvestigationIPDLive, code=code, is_deactivate=False
        )
        serializer = PendingInvestigationIPDLiveSerializer(record)
        return Response(serializer.data)


class SampleCollectedIPDListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = SampleCollectedIPDLive.objects.filter(is_deactivate=False)
        serializer = SampleCollectedIPDLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create records."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        serializer = SampleCollectedIPDLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SampleCollectedIPDRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(SampleCollectedIPDLive, code=code, is_deactivate=False)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = SampleCollectedIPDLiveSerializer(record)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can update."},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        record = self.get_object(code)
        serializer = SampleCollectedIPDLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can delete."},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response(
            {"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT
        )


class SampleCollectedIPDOnlyListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = SampleCollectedIPDLive.objects.filter(is_deactivate=False)
        serializer = SampleCollectedIPDLiveSerializer(records, many=True)
        return Response(serializer.data)


class SampleCollectedIPDSingleGetAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        record = get_object_or_404(
            SampleCollectedIPDLive, code=code, is_deactivate=False
        )
        serializer = SampleCollectedIPDLiveSerializer(record)
        return Response(serializer.data)


# chandru
class ResultListCreateTempAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = LabTestResultTemp.objects.filter(is_deactivate=False)
        serializer = LabTestResultTempSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        print("the pot is working ", request.data)
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )
        data = request.data.copy()
        print("==data==", data)
        serializer = LabTestResultTempSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("wwwwwwwwww", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ResultListCreateMainAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = LabTestResultMain.objects.filter(is_deactivate=False)
        serializer = LabTestResultMainSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )
        data = request.data.copy()

        serializer = LabTestResultMainSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ResultListCreateTempAPIViewALL(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        print("the get of result all is working", code)
        records = LabTestResultTemp.objects.filter(uhid=code)
        print("=records=", records)
        for rec in records:
            name = rec.name
            uhid = rec.uhid
            doctor_name = rec.doctor_name
            service_name = rec.service_name
            test_range = rec.test_range
            value = rec.value
            data = LabTestResultMain.objects.create(
                name=name,
                uhid=uhid,
                doctor_name=doctor_name,
                service_name=service_name,
                test_range=test_range,
                value=value,
            )
            print("==data==", data)
            rec.delete()
        status_change = LabPendingInvestigationLive.objects.filter(uhid=code)
        for sts in status_change:
            print("the sts is ", sts)
            sts.investigation_status = "completed"
            print("after changed sts is ", sts)
            sts.save()
        return Response("successfully saved ")


class ResultListCreateTempAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        print("get working temp")
        records = LabTestResultTemp.objects.all()
        serializer = LabTestResultTempSerializer(records, many=True)
        print("the serializer data is ", serializer.data)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        print("the pot is working ", request.data)
        # if not request.user.is_staff:
        #     return Response({"detail": "Only admin users can create entries."}, status=status.HTTP_403_FORBIDDEN)
        data = request.data.copy()
        print("==data==", data)
        serializer = LabTestResultTempSerializer(data=data)

        # print('the serializer is valid or not',serializer.is_valid())

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("wwwwwwwwww", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ResultListCreateMainAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        print("the get is working ")
        records = LabTestResultMain.objects.all()
        print("the record is ", records)
        serializer = LabTestResultMainSerializerGET(records, many=True)
        print("the serializer is ", serializer.data)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can create entries."},
                status=status.HTTP_403_FORBIDDEN,
            )
        data = request.data.copy()

        serializer = LabTestResultMainSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =================================== Afsal ============================


class PendingInvestigationmainLiveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("get working temp")
        branch=request.user.branch
        records = PendingInvestigationmainLive.objects.filter(is_deactivate=False,branch=branch).order_by('-created_by')
        serializer = PendingInvestigationmainLiveSerializerView(records, many=True)

        print("\n========= SERIALIZER DATA START =========")
        print(json.dumps(serializer.data, indent=4))
        print("========= SERIALIZER DATA END =========\n")

        return Response(serializer.data, status=status.HTTP_200_OK)



class PendingInvestigationPTIDGroupedAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch

        records = PendingInvestigationmainLive.objects.filter(
            branch=branch,
            is_deactivate=False
        )

        grouped = {}

        for r in records:
            if r.ptid not in grouped:
                grouped[r.ptid] = {
                    "ptid": r.ptid,
                    "uhid": r.uhid.uhid if r.uhid else "",
                    "patient_name": f"{r.uhid.first_name} {r.uhid.last_name}" if r.uhid else "",
                    "visit_id": r.visit_id.visit_id if r.visit_id else "",
                    "count": 0,
                    "date_time": r.date_time
                }
            grouped[r.ptid]["count"] += 1

        return Response(list(grouped.values()))



class PendingInvestigationmainViewLiveAPIView(APIView):
    def get_object(self, ptid):
        print("get working for single record", ptid)
        try:
            return PendingInvestigationmainLive.objects.filter(ptid=ptid).last()
        except PendingInvestigationmainLive.DoesNotExist:
            return None

    def get(self, request, ptid):
        print("get working for single record", ptid)
        record = self.get_object(ptid=ptid)
        if record:
            serializer = PendingInvestigationmainLiveSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PendingInvestigationmainLiveSerializerView(
                record, data=request.data
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )


class SampleMasterLiveAPIView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        try:
            print("get working temp1",request)
            branch=request.user.branch
            records = SampleMasterLive.objects.filter(is_deactivate=False,branch=branch)
            serializer = SampleMasterLiveSerializer(records, many=True)

            print("\n========= SERIALIZER DATA START =========")
            print(json.dumps(serializer.data))
            print("========= SERIALIZER DATA END =========\n")

            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            print("Error occurred:", str(e))
            return Response(
                {"detail": "An error occurred while processing the request."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
    
from django.utils.dateparse import parse_datetime    


class SampleCollectedLiveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        data = request.data.copy()
        
        # Convert "2025-11-25 07:57:46" to datetime
        if "date_time" in data and data["date_time"]:
            data["date_time"] = parse_datetime(
                data["date_time"].replace(" ", "T")
            )

        serializer = SampleCollectedLiveSerializer(data=data)

        if serializer.is_valid():
            serializer.save()
            return Response({
                "status": "success",
                "message": "Sample Collected saved successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "status": "error",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)    
        
        
        
        
        
#maniii



# views_api.py (or wherever your APIViews are)


class TubeTypeMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = TubeTypeMaster.objects.filter(is_deactivate=False, branch=branch)
        serializer = TubeTypeMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = TubeTypeMasterSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="TubeTypeMaster",
                object_id=instance.pk,
                description=f"Tube Type created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TubeTypeMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, branch):
        try:
            return TubeTypeMaster.objects.get(pk=pk, branch=branch)
        except TubeTypeMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk, request.user.branch)
        if record:
            serializer = TubeTypeMasterSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk, request.user.branch)
        if record:
            old_name = record.tube_name
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = TubeTypeMasterSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="TubeTypeMaster",
                    object_id=pk,
                    description=f"Tube Type updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk, request.user.branch)
        if record:
            deleted_name = record.tube_name
            record.delete()   # or soft-delete by setting is_deactivate=True

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="TubeTypeMaster",
                object_id=pk,
                description=f"Tube Type deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)





class PendingInvestigationDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, ptid):
        pendings = PendingInvestigationmainLive.objects.filter(
            ptid=ptid,
            is_deactivate=False
        )

        if not pendings.exists():
            return Response({"detail": "No pending tests"}, status=404)

        tests_data = []
        tube_summary = {}

        for pending in pendings:
            # ServiceMaster (profile or single test)
            service = ServiceMasterLive.objects.filter(
                service_name=pending.profile_name
            ).first()

            if not service:
                continue

            # All analytes under this service
            service_tests = ServiceTestLive.objects.filter(
                test_name=service,
                is_deactivate=False
            )

            for st in service_tests:
                sample = st.sample_type.sample_name if st.sample_type else "UNKNOWN"
                tube = st.tube_type.tube_name if st.tube_type else "UNKNOWN"
                color = st.tube_type.color if st.tube_type else ""

                key = f"{sample}-{tube}"

                if key not in tube_summary:
                    tube_summary[key] = {
                        "sample": sample,
                        "tube": tube,
                        "color": color,
                        "count": 1
                    }

                tests_data.append({
                    "test_id": pending.test_id,
                    "profile_name": pending.profile_name,
                    "analyte": st.test_name.service_name,
                    "sample_type": sample,
                    "tube_type": tube,
                    "tube_color": color,
                    "code": pending.code
                })

        return Response({
            "ptid": ptid,
            "tests": tests_data,
            "tube_summary": list(tube_summary.values())
        })
        

import barcode
from barcode.writer import ImageWriter
from django.core.files.base import ContentFile
from io import BytesIO

def generate_barcode_image(barcode_text):
    code128 = barcode.get_barcode_class("code128")

    buffer = BytesIO()

    barcode_obj = code128(
        barcode_text,
        writer=ImageWriter()
    )

    barcode_obj.write(
        buffer,
        options={
            "module_width": 0.2,     # controls width
            "module_height": 15.0,   # controls height
            "font_size": 8,
            "text_distance": 2,
            "quiet_zone": 1,
            "dpi": 300
        }
    )

    return ContentFile(
        buffer.getvalue(),
        name=f"{barcode_text}.png"
    )
from django.db import transaction


class SampleCollectionAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        ptid = request.data.get("ptid")
        pending_codes = request.data.get("pending_codes", [])
        print("Received pending_codes:", pending_codes)
        pending_codes = [c for c in pending_codes if c]

        if not pending_codes:
            return Response({"detail": "No tests selected"}, status=400)

        pending_qs = PendingInvestigationmainLive.objects.filter(
            ptid=ptid,
            code__in=pending_codes,
            is_deactivate=False
        )
        print("Pending QuerySet:", pending_qs)
        if not pending_qs.exists():
            return Response({"detail": "No valid pending tests"}, status=400)

        tube_barcode_map = {}

        with transaction.atomic():  # 🔒 SAFETY

            for rec in pending_qs:
                print("Processing record:", rec)
                labresult=LabResultEntryLive.objects.filter(test_id=rec.code,is_deactivate=False).first()
                
                if labresult:
                    print("labresult", labresult,labresult.service_name.code)
                    service_tests = ServiceTestLive.objects.filter(
                        test_name=labresult.service_name.code,
                        is_deactivate=False
                    )
                    print("service_tests", service_tests)

                    for st in service_tests:
                        tube = st.tube_type
                        tube_key = tube.id
                        

                        if tube_key not in tube_barcode_map:
                            barcode_text = self.generate_barcode(
                                rec.branch.id,
                                tube.tube_name
                            )
                            barcode_image = generate_barcode_image(barcode_text)

                            tube_barcode_map[tube_key] = {
                                "text": barcode_text,
                                "image": barcode_image
                            }

                        barcode_data = tube_barcode_map[tube_key]

                        sc = SampleCollectionLive.objects.create(
                            code=generate_random_id("SCT"),
                            branch=rec.branch,
                            ptid=rec.ptid,
                            test_id=rec.test_id,
                            lab_service_name=rec.profile_name,
                            sample_type=st.sample_type,
                            tube_type=tube,
                            sample_barcode=barcode_data["text"],
                            technician_name=request.user.first_name,
                            requisition_id=rec.requisition_id,
                            created_by=request.user
                        )
                        print("Created SampleCollectionLive:", sc)
                        sc.barcode_image.save(
                            barcode_data["image"].name,
                            barcode_data["image"],
                            save=True
                        )

                        SampleCollectedLive.objects.create(
                            code=generate_random_id("SCD"),
                            branch=rec.branch,
                            ptid=rec.ptid,
                            test_id=rec.test_id,
                            profile_name=rec.profile_name,
                            department=rec.department,
                            sub_department=rec.sub_department,
                            status="waiting",
                            doctor_id="AUTO",
                            location=rec.location,
                            requisition_id=rec.requisition_id,
                            created_by=request.user
                        )
                        print("Created SampleCollectedLive:")
                        
                    # 🔄 STATUS UPDATE
                    rec.is_deactivate = True
                    rec.updated_by = request.user
                    rec.save()
                else:
                    print(f"No LabResultEntryLive found for ptid={ptid}, test_id={rec.test_id}")
        return Response(
            {"status": "success", "message": "Sample collected successfully"},
            status=201
        )
    def generate_barcode(self, branch_code, tube_name):
        year = timezone.now().strftime("%y")
        count = SampleCollectionLive.objects.count() + 1
        short = tube_name[:2].upper()
        return f"{branch_code}-{year}-{short}-{count:04d}"