from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework import status
from .models import PatientVisitMains
from .serializers import *

# from utils import generate_random_id  # use your existing ID generator


class PatientVisitListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    # parser_classes = [MultiPartParser, FormParser]

    def get(self, request):
        uhid = request.GET.get("uhid")
        print("=uhid=", uhid)
        patient_detail = PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid)
        patient_serializer = PatientsRegistrationsAllInOneSerializer(
            patient_detail
        ).data
        visits = PatientVisitMainsLive.objects.filter(uhid__uhid=uhid)
        serializer = PatientVisitMainsLiveFilterSerializer(visits, many=True)
        json_data = {"patient": patient_serializer, "visits": serializer.data}
        return Response(json_data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()
        uhid = request.GET.get("uhid")
        print("==post===", uhid)
        print("==data=", data)
        data["code"] = generate_random_id("VISIT")
        data["visit_id"] = generate_random_id("VISIT")
        # data['branch'] = request.user.branch.id
        data["uhid"] = uhid  # pass UHID from URL
        print("==data===", data)
        serializer = PatientVisitMainsLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("==seril---errror", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PatientVisitRetrieveUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]
    # parser_classes = [MultiPartParser, FormParser]

    def get_object(self, code):
        return PatientVisitMainsLive.objects.filter(code=code).first()

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = PatientVisitMainsLiveSerializer(record)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": "Visit not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(
                {"error": "Visit not found"}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = PatientVisitMainsLiveSerializer(
            record, data=request.data, partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(
                {"error": "Visit not found"}, status=status.HTTP_404_NOT_FOUND
            )
        record.delete()
        return Response({"message": "Visit deleted"}, status=status.HTTP_204_NO_CONTENT)


class PatientsDataView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, uhid):
        return PatientsRegistrationsAllInOneLive.objects.get(uhid=uhid)

    def get(self, request, uhid):
        record = self.get_object(uhid)
        if record:
            serializer = PatientsRegistrationsAllInOneLiveViewSerializer(record)
            return Response({"data": serializer.data}, status=status.HTTP_200_OK)
        return Response(
            {"error": "Patient not found"}, status=status.HTTP_404_NOT_FOUND
        )


from django.http import JsonResponse


def delete_all_data(request):
    try:
        # Delete all records from the table
        deleted_count, _ = PatientsRegistrationsAllInOneLive.objects.all().delete()

        return JsonResponse(
            {
                "success": True,
                "message": f"Successfully deleted {deleted_count} records",
                "deleted_count": deleted_count,
            }
        )

    except Exception as e:
        return JsonResponse(
            {"success": False, "message": f"Error deleting data: {str(e)}"}, status=500
        )


from django.db.models import Q


class PaidPaymentBillsAPIView(APIView):
    permission_classes = [IsAuthenticated]  # optional, only for logged-in users

    def get(self, request):
        # Filter bills with payment_status = 'pending'
        branch=request.user.branch
        print
        paid_bills = OpdBillingMainLive.objects.filter(
            Q(payment_status="paid") | Q(payment_status="insurance_pending"),is_deactivate=False,branch=branch
        )
        print("hhhhhhhhhhhhhhh", len(paid_bills))
        # Serialize the queryset
        serializer = OpdBillingMainLiveViewSerializer(paid_bills, many=True)

        return Response(
            {"status": "success", "count": paid_bills.count(), "data": serializer.data}
        )


class PaidPaymentBillSingleAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        bill = OpdBillingMainLive.objects.filter(code=code).last()
        if not bill:
            return Response(
                {"status": "error", "message": "Bill not found"}, status=404
            )

        # Sub bills
        sub_bills = OpdBillingSubLive.objects.filter(bill_no=bill).values(
            "service_name__service_service__service_title",
            "service_charge",
            "quantity",
            "discount",
            "payable_amount",
            "net_amount",
        )

        # UHID (patient) details
        patient = {
            "first_name": bill.uhid.first_name if bill.uhid else "",
            "last_name": bill.uhid.last_name if bill.uhid else "",
            "uhid": bill.uhid.uhid if bill.uhid else "",
            "gender": (
                str(bill.uhid.gender) if bill.uhid and bill.uhid.gender else ""
            ),  # <-- FIX
            "patient_phone": bill.uhid.patient_phone if bill.uhid else "",
            "address": bill.uhid.address if bill.uhid else "",
            "city": str(bill.uhid.city) if bill.uhid and bill.uhid.city else "",
            "state": str(bill.uhid.state) if bill.uhid and bill.uhid.state else "",
            "pin_code": bill.uhid.pin_code if bill.uhid else "",
        }

        # Visit details
        visit = {
            "visit_date_time": bill.visit_no.visit_date_time if bill.visit_no else "",
            "doctor": (
                str(bill.visit_no.doctor)
                if bill.visit_no and bill.visit_no.doctor
                else ""
            ),
            "visit_id": (
                str(bill.visit_no.visit_id)
                if bill.visit_no and bill.visit_no.visit_id
                else ""
            ),
        }

        bill_data = {
            "bill_no": bill.bill_no,
            "bill_date_time": bill.bill_date_time,
            "payment_status": bill.payment_status,
            "net_amount": bill.net_amount,
            "paid_amount": bill.paid_amount,
            "outstanding_amount": bill.outstanding_amount,
            "uhid": patient,
            "visit_no": visit,
            "sub_bills": list(sub_bills),
        }

        return Response({"status": "success", "data": bill_data})


class PartialPaymentBillsAPIView(APIView):
    permission_classes = [IsAuthenticated]  # optional, only for logged-in users #paid

    def get(self, request):
        branch = request.user.branch
        # Filter bills with payment_status = 'pending'
        Partially_Paid = OpdBillingMainLive.objects.filter(
            payment_status="partially_paid", is_deactivate=False, branch=branch
        )
        print("hhhhhhhhhhhhhhh", Partially_Paid)
        # Serialize the queryset
        serializer = OpdBillingMainLiveViewSerializer(Partially_Paid, many=True)

        return Response(
            {
                "status": "success",
                "count": Partially_Paid.count(),
                "data": serializer.data,
            }
        )


class PartialPaymentBillSingleAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        bill = OpdBillingMainLive.objects.filter(code=code).last()
        if not bill:
            return Response(
                {"status": "error", "message": "Bill not found"}, status=404
            )

        # Sub bills
        sub_bills = OpdBillingSubLive.objects.filter(bill_no=bill).values(
            "service_name__service_service__service_title",
            "service_charge",
            "quantity",
            "discount",
            "payable_amount",
            "net_amount",
        )

        # UHID (patient) details
        patient = {
            "first_name": bill.uhid.first_name if bill.uhid else "",
            "last_name": bill.uhid.last_name if bill.uhid else "",
            "uhid": bill.uhid.uhid if bill.uhid else "",
            "gender": (
                str(bill.uhid.gender) if bill.uhid and bill.uhid.gender else ""
            ),  # <-- FIX
            "patient_phone": bill.uhid.patient_phone if bill.uhid else "",
            "address": bill.uhid.address if bill.uhid else "",
            "city": str(bill.uhid.city) if bill.uhid and bill.uhid.city else "",
            "state": str(bill.uhid.state) if bill.uhid and bill.uhid.state else "",
            "pin_code": bill.uhid.pin_code if bill.uhid else "",
        }

        # Visit details
        visit = {
            "visit_date_time": bill.visit_no.visit_date_time if bill.visit_no else "",
            "doctor": (
                str(bill.visit_no.doctor)
                if bill.visit_no and bill.visit_no.doctor
                else ""
            ),
            "visit_id": (
                str(bill.visit_no.visit_id)
                if bill.visit_no and bill.visit_no.visit_id
                else ""
            ),
        }

        bill_data = {
            "bill_no": bill.bill_no,
            "bill_date_time": bill.bill_date_time,
            "payment_status": bill.payment_status,
            "net_amount": bill.net_amount,
            "paid_amount": bill.paid_amount,
            "outstanding_amount": bill.outstanding_amount,
            "uhid": patient,
            "visit_no": visit,
            "sub_bills": list(sub_bills),
        }

        return Response({"status": "success", "data": bill_data})


class PatientVisitDetailAPIView(APIView):
    """
    API to get a single Patient Visit by code
    """

    def get_object(self, code):
        try:
            # Try to get by code first, then by visit_id
            visit = PatientVisitMainsLive.objects.filter(uhid_id=code)
            print("visit-----------------0001", visit)
            return visit
        except PatientVisitMainsLive.DoesNotExist:
            return None

    def get(self, request, code):
        try:
            visit = self.get_object(code)
            serializer = PatientVisitMainsLiveFilterSerializer(visit, many=True)
            return Response(
                {
                    "success": True,
                    "message": "Patient visit retrieved successfully",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            print("Error fetching visit:", str(e))
            return Response(
                {"success": False, "error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
