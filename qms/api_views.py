from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from mainapp.id_configure import *
from master.models import TitleMasterLive
from django.http import JsonResponse
from .api_serializers import *
from django.shortcuts import render, get_object_or_404
from rest_framework_simplejwt.tokens import AccessToken
from datetime import timedelta
from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .serializers import *
from .models import *
from appointment.models import *
import json
from Bbhimsv2_backend.utils import save_audit


class CentralisedAdminViewAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Uncomment if authentication is needed

    def get(self, request):
        # Get all active wings (not deactivated)
        records = CentralisedAdminViewLive.objects.filter(is_deactivate=False)
        print("=== Retrieved wings ===", records.count())  # Debug print

        # Serialize the data
        serializer = CentralisedAdminViewLiveSerializer(records, many=True)
        print("serializer----", serializer.data)
        return Response(serializer.data)


class CentralisedAdminViewListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Uncomment if authentication is needed

    def get(self, request):
        records = CentralisedAdminViewLive.objects.filter(is_deactivate=False)
        serializer = CentralisedAdminViewLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create token numbers"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        serializer = CentralisedAdminViewLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CentralisedAdminViewRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Uncomment if authentication is needed

    def get_object(self, code):
        return get_object_or_404(CentralisedAdminViewLive, code=code)

    def get(self, request, code):
        room = self.get_object(code)
        serializer = CentralisedAdminViewLiveSerializer(room)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update token numbers"},
                status=status.HTTP_403_FORBIDDEN,
            )

        room = self.get_object(code)
        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        serializer = CentralisedAdminViewLiveSerializer(room, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete token numbers"},
                status=status.HTTP_403_FORBIDDEN,
            )

        room = self.get_object(code)
        room.is_deactivate = True
        room.save()
        return Response(
            {"message": "Token number deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


class TokenCreationDoneAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = TokenCreationDoneLive.objects.filter(is_deactivate=False)
        serializer = TokenCreationDoneLiveSerializer(records, many=True)
        return Response(serializer.data)


class TokenCreationDoneListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    print("the function toke is working ")

    def get(self, request):
        records = TokenCreationDoneLive.objects.filter(is_deactivate=False)
        serializer = TokenCreationDoneLiveSerializer(records, many=True)
        print("GET: serialized token records:", serializer.data)
        return Response(serializer.data)

    def post(self, request):
        print("POST: Request data:", request.data)

        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create token records"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["created_by_id"] = request.user.id
        data["code"] = generate_random_id("TKN")
        data["branch"] = request.user.branch.id

        # Map doctor name to ID
        doctor_name = data.get("doctor")
        print("POST: Doctor name from frontend:", doctor_name)
        try:
            doctor_obj = DoctorTableLive.objects.get(doctor_name=doctor_name)
            print("POST: Doctor object found:", doctor_obj)
        except DoctorTableLive.DoesNotExist:
            return Response(
                {"error": f'Doctor "{doctor_name}" not found'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        data["doct_name"] = doctor_obj.code

        # Fetch patient from BookedAppointmentsLive
        patient_id = data.get("patient_id")
        print("the patient id is ", patient_id)
        try:
            booked_appointment = BookedAppointmentsLive.objects.get(
                code=patient_id, is_deactivate=False
            )
            print("POST: Booked appointment found:", booked_appointment)
        except BookedAppointmentsLive.DoesNotExist:
            return Response(
                {"error": f"Patient with ID {patient_id} not found for this doctor"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Fill patient details from model
        data["pt_id"] = booked_appointment.code
        data["pt_name"] = (
            f"{booked_appointment.first_name} {booked_appointment.middle_name or ''} {booked_appointment.last_name}".strip()
        )
        data["speciality"] = getattr(doctor_obj, "speciality", "General")
        print(
            "POST: Patient details filled from model:",
            {
                "pt_id": data["pt_id"],
                "pt_name": data["pt_name"],
                "speciality": data["speciality"],
            },
        )

        # Convert numeric fields
        try:
            data["room_no"] = int(data.get("room"))
        except (ValueError, TypeError):
            return Response(
                {"error": "Invalid room number"}, status=status.HTTP_400_BAD_REQUEST
            )

        # Compute max token assigned for this doctor + date
        tokens_for_doctor = TokenCreationDoneLive.objects.filter(
            doct_name_id=doctor_obj.code, date=data["date"], is_deactivate=False
        )
        max_token_assigned = (
            tokens_for_doctor.order_by("-token_no").first().token_no
            if tokens_for_doctor.exists()
            else 0
        )
        print(
            f'POST: Current max token for doctor {doctor_name} on {data["date"]}:',
            max_token_assigned,
        )
        try:
            token_conf = TokenMasterConfLive.objects.get(doct_name_id=doctor_obj.code)
            max_token_allowed = token_conf.max_token_assigned
        except TokenMasterConfLive.DoesNotExist:
            max_token_allowed = 10  # fallback default if config missing

        print(f"POST: Max allowed token for doctor {doctor_name}:", max_token_allowed)
        # Check token limit
        requested_token_no = int(data.get("token_no", 0))

        # Auto-assign next token if not provided or <= 0
        if requested_token_no <= 0:
            requested_token_no = max_token_assigned + 1

        # Ensure it does not exceed max allowed
        if requested_token_no > max_token_allowed:
            return Response(
                {
                    "error": f"Token number exceeds max allowed token ({max_token_allowed}) for this doctor"
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        data["token_no"] = requested_token_no
        print("POST: Final token number to save:", data["token_no"])

        # Serialize and save
        serializer = TokenCreationDoneLiveSerializer(data=data)
        print("POST: Serializer initialized, is valid?", serializer.is_valid())
        if serializer.is_valid():
            serializer.save()
            print("POST: Token created successfully:", serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print("POST: Serializer errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TokenCreationDoneRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        print("the code is ", code)
        return TokenCreationDoneLive.objects.get(code=code)

    def get(self, request, code):
        token = self.get_object(code)
        serializer = TokenCreationDoneLiveSerializer(token)
        return Response(serializer.data)

    def put(self, request, code):
        print("PUT request received", request.data)
        if not request.user.is_admin:
            return JsonResponse(
                {"error": "Only admin can update token records"},
                status=status.HTTP_403_FORBIDDEN,
            )

        # Get the object
        try:
            token_obj = TokenCreationDoneLive.objects.get(code=code)
            token_obj.status = "IN"
            token_obj.updated_by_id = request.user.id
            token_obj.updated_at = timezone.now()
            token_obj.save()

            print("the token object is1", token_obj.status)
        except TokenCreationDoneLive.DoesNotExist:
            return JsonResponse(
                {"error": "Token record not found"}, status=status.HTTP_404_NOT_FOUND
            )

        # Return response
        # response_data = {
        #     'code': token_obj.code,
        #     'date': token_obj.date,
        #     'speciality': token_obj.speciality,
        #     'pt_id': token_obj.pt_id,
        #     'pt_name': token_obj.pt_name,
        #     'token_no': token_obj.token_no,
        #     'room_no': token_obj.room_no,
        #     'status': token_obj.status,
        #     'is_deactivate': token_obj.is_deactivate,
        #     'doct_name': token_obj.doct_name,
        #     'in_time': token_obj.in_time,
        #     'updated_by_id': token_obj.updated_by_id,
        #     'updated_at': token_obj.updated_at,
        # }
        # response_data = "SUCCESS"
        # return JsonResponse(response_data, status=status.HTTP_200_OK)
        return JsonResponse(
            {
                "message": f"Token {code} status updated successfully",
                "code": token_obj.code,
                "status": token_obj.status,
                "updated_by": token_obj.updated_by_id,
                "updated_at": token_obj.updated_at,
            },
            status=status.HTTP_200_OK,
        )

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete token records"},
                status=status.HTTP_403_FORBIDDEN,
            )

        token = self.get_object(code)
        token.is_deactivate = True
        token.save()
        return Response(
            {"message": "Token record deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


class TokenCreationDoneRetrieveUpdateDeleteAPIViewForOut(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        print("the code is ", code)
        return TokenCreationDoneLive.objects.get(code=code)

    def get(self, request, code):
        token = self.get_object(code)
        serializer = TokenCreationDoneLiveSerializer(token)
        return Response(serializer.data)

    def put(self, request, code):
        print("the code is ", code)
        print("PUT request received", request.data)
        if not request.user.is_admin:
            return JsonResponse(
                {"error": "Only admin can update token records"},
                status=status.HTTP_403_FORBIDDEN,
            )

        # Get the object
        try:
            token_obj = TokenCreationDoneLive.objects.get(code=code)
            token_obj.status = "OUT"
            token_obj.updated_by_id = request.user.id
            token_obj.updated_at = timezone.now()
            token_obj.save()

            print("the token object is1", token_obj.status)
        except TokenCreationDoneLive.DoesNotExist:
            return JsonResponse(
                {"error": "Token record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        return JsonResponse(
            {
                "message": f"Token {code} status updated successfully",
                "code": token_obj.code,
                "status": token_obj.status,
                "updated_by": token_obj.updated_by_id,
                "updated_at": token_obj.updated_at,
            },
            status=status.HTTP_200_OK,
        )

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete token records"},
                status=status.HTTP_403_FORBIDDEN,
            )

        token = self.get_object(code)
        token.is_deactivate = True
        token.save()
        return Response(
            {"message": "Token record deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


class TokenCreationDoneRetrieveUpdateDeleteAPIViewForMissed(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        print("the missed code is ", code)
        return TokenCreationDoneLive.objects.get(code=code)

    def get(self, request, code):
        token = self.get_object(code)
        serializer = TokenCreationDoneLiveSerializer(token)
        return Response(serializer.data)

    def put(self, request, code):
        print("the missedcode is ", code)
        print("PUT missed request received", request.data)
        if not request.user.is_admin:
            return JsonResponse(
                {"error": "Only admin can update token records"},
                status=status.HTTP_403_FORBIDDEN,
            )

        # Get the object
        try:
            token_obj = TokenCreationDoneLive.objects.get(code=code)
            token_obj.status = "MISSED"
            token_obj.updated_by_id = request.user.id
            token_obj.updated_at = timezone.now()
            token_obj.save()

            print("the missed token object is1", token_obj.status)
        except TokenCreationDoneLive.DoesNotExist:
            return JsonResponse(
                {"error": "Token record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        return JsonResponse(
            {
                "message": f"Token {code} status updated successfully",
                "code": token_obj.code,
                "status": token_obj.status,
                "updated_by": token_obj.updated_by_id,
                "updated_at": token_obj.updated_at,
            },
            status=status.HTTP_200_OK,
        )

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete token records"},
                status=status.HTTP_403_FORBIDDEN,
            )

        token = self.get_object(code)
        token.is_deactivate = True
        token.save()
        return Response(
            {"message": "Token record deactivated"}, status=status.HTTP_204_NO_CONTENT
        )


class TokenMasterConfAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = TokenMasterConfLive.objects.filter(is_deactivate=False)

        # # Optional filters
        # doct_name = request.query_params.get('doct_name')
        # date = request.query_params.get('date')
        # status_filter = request.query_params.get('status')

        # if doct_name:
        #     records = records.filter(doct_name__code=doct_name)
        # if date:
        #     records = records.filter(date=date)
        # if status_filter:
        #     records = records.filter(status__iexact=status_filter)

        serializer = TokenMasterConfLiveSerializer(records, many=True)
        return Response(serializer.data)


class TokenMasterConfListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = TokenMasterConfLive.objects.filter(is_deactivate=False)
        serializer = TokenMasterConfLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create token master configs"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["created_by_id"] = request.user.id
        data["code"] = generate_random_id("TMC")
        data["branch"] = request.user.branch.id

        serializer = TokenMasterConfLiveSerializer(data=data)
        if not serializer.is_valid():
            print("############## Serializer Errors:", serializer.errors)

            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="TokenMasterConfLive",
                object_id=instance.code,
                description=f"Token Master Config created: {instance.code}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TokenMasterConfRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(TokenMasterConfLive, code=code)

    def get(self, request, code):
        obj = self.get_object(code)
        serializer = TokenMasterConfLiveSerializer(obj)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update token master configs"},
                status=status.HTTP_403_FORBIDDEN,
            )

        obj = self.get_object(code)

        old_prefix = obj.code  # capture old value before update
        old_start_from = obj.date

        data = request.data.copy()
        data["updated_by_id"] = request.user.id

        serializer = TokenMasterConfLiveSerializer(obj, data=data, partial=True)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="TokenMasterConfLive",
                object_id=updated_instance.code,
                description=(
                    f"Token Master Config updated: "
                    f"prefix '{old_prefix}' → '{updated_instance.code}', "
                    f"start_from '{old_start_from}' → '{updated_instance.date}'"
                ),
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete token master configs"},
                status=status.HTTP_403_FORBIDDEN,
            )

        obj = self.get_object(code)
        deleted_name = obj.code

        obj.is_deactivate = True
        obj.save()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="TokenMasterConfLive",
            object_id=obj.code,
            description=f"Token Master Config deleted: {deleted_name}",
            user=request.user,
        )

        return Response(
            {"message": "Token master config deactivated"},
            status=status.HTTP_204_NO_CONTENT,
        )


class ReplicatedTokenMasterConfLiveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ReplicatedTokenMasterConfLive.objects.filter(is_deactivate=False)
        serializer = ReplicatedTokenMasterConfLiveSerializer(records, many=True)
        return Response(serializer.data)


class ReplicatedTokenMasterConfLiveListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = ReplicatedTokenMasterConfLive.objects.filter(is_deactivate=False)
        serializer = ReplicatedTokenMasterConfLiveSerializer(queryset, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN
            )
        data = request.data.copy()
        data["created_by_id"] = request.user.id
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id  # PF = Patient Feedback

        serializer = ReplicatedTokenMasterConfLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ReplicatedTokenMasterConfLiveRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ReplicatedTokenMasterConfLive.objects.get(code=code)
        except ReplicatedTokenMasterConfLive.DoesNotExist:
            return None

    def get(self, request, code):
        instance = self.get_object(code)
        if not instance:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = ReplicatedTokenMasterConfLiveSerializer(instance)
        return Response(serializer.data)

    def put(self, request, code):
        instance = self.get_object(code)

        data = request.data.copy()
        data["updated_by_id"] = request.user.id

        if not instance:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        if not request.user.is_staff:
            return Response(
                {"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN
            )

        serializer = ReplicatedTokenMasterConfLiveSerializer(
            instance, data=request.data
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        instance = self.get_object(code)
        if not instance:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        if not request.user.is_staff:
            return Response(
                {"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN
            )

        instance.is_deactivate = True
        instance.save()
        return Response({"detail": "Deleted (soft)"}, status=status.HTTP_204_NO_CONTENT)


class SlipCreationLiveListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        queryset = SlipCreationLive.objects.filter(is_deactivate=False)
        serializer = SlipCreationLiveSerializer(queryset, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN
            )

        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by_id"] = request.user.id

        serializer = SlipCreationLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SlipCreationLiveRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return SlipCreationLive.objects.get(code=code)
        except SlipCreationLive.DoesNotExist:
            return None

    def get(self, request, code):
        instance = self.get_object(code)
        if not instance:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = SlipCreationLiveSerializer(instance)
        return Response(serializer.data)

    def put(self, request, code):
        instance = self.get_object(code)
        data = request.data.copy()
        data["updated_by_id"] = request.user.id

        if not instance:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        if not request.user.is_admin:
            return Response(
                {"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN
            )

        serializer = SlipCreationLiveSerializer(instance, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        instance = self.get_object(code)
        if not instance:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        if not request.user.is_staff:
            return Response(
                {"detail": "Permission denied."}, status=status.HTTP_403_FORBIDDEN
            )

        instance.is_deactivate = True
        instance.save()
        return Response({"detail": "Deleted (soft)"}, status=status.HTTP_204_NO_CONTENT)


# doctor schedule create
def generate_slots(schedule):
    slots = []
    start = datetime.combine(datetime.today(), schedule.doctor_schedule_start_time)
    end = datetime.combine(datetime.today(), schedule.doctor_schedule_end_time)
    duration = datetime.combine(
        datetime.today(), schedule.average_consulting_time
    ) - datetime.combine(datetime.today(), datetime.min.time())

    # Convert break start and end to datetime
    break_start = (
        datetime.combine(datetime.today(), schedule.break_start_time)
        if schedule.include_break_time and schedule.break_start_time
        else None
    )
    break_end = (
        datetime.combine(datetime.today(), schedule.break_end_time)
        if schedule.include_break_time and schedule.break_end_time
        else None
    )

    token = 1
    current = start

    while current + duration <= end:
        next_slot = current + duration

        # Skip break time slots
        if (
            break_start
            and break_end
            and (current >= break_start and next_slot <= break_end)
        ):
            current = break_end
            continue

        # Create slot
        DoctorSlotTableLive.objects.create(
            schedule=schedule,
            slot_start_time=current.time(),
            slot_end_time=next_slot.time(),
            token_number=token,
        )

        token += 1
        current = next_slot


# Example usage in your view or post-save signal:
# schedule = DoctorScheduleTimeTableLive.objects.get(code='SCHED001')
# generate_slots(schedule)


class DoctorScheduleTimeListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DoctorScheduleTimeTableLive.objects.filter(is_deactivate=False)
        serializer = DoctorScheduleTableTimeLiveSerializer(records, many=True)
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
        serializer = DoctorScheduleTableTimeLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DoctorScheduleTimeRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(
            DoctorScheduleTimeTableLive, code=code, is_deactivate=False
        )

    def get(self, request, code):
        record = self.get_object(code)
        serializer = DoctorScheduleTableTimeLiveSerializer(record)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response(
                {"detail": "Only admin users can update."},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(code)
        data = request.data.copy()
        data["updated_by_id"] = request.user.id
        serializer = DoctorScheduleTableTimeLiveSerializer(record, data=request.data)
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


class DoctorScheduleTimeOnlyListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DoctorScheduleTimeTableLive.objects.filter(is_deactivate=False)
        serializer = DoctorScheduleTableTimeLiveSerializer(records, many=True)
        return Response(serializer.data)


class DoctorScheduleTimeSingleGetAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        record = get_object_or_404(
            DoctorScheduleTimeTableLive, code=code, is_deactivate=False
        )
        serializer = DoctorScheduleTableTimeLiveSerializer(record)
        return Response(serializer.data)


class DoctorSlotListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DoctorSlotTableLive.objects.filter(is_deactivate=False)
        serializer = DoctorSlotTableLiveSerializer(records, many=True)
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

        serializer = DoctorSlotTableLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DoctorSlotRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(DoctorSlotTableLive, code=code, is_deactivate=False)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = DoctorSlotTableLiveSerializer(record)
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
        serializer = DoctorSlotTableLiveSerializer(record, data=request.data)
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


class DoctorSlotOnlyListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DoctorSlotTableLive.objects.filter(is_deactivate=False)
        serializer = DoctorSlotTableLiveSerializer(records, many=True)
        return Response(serializer.data)


class DoctorSlotSingleGetAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        record = get_object_or_404(DoctorSlotTableLive, code=code, is_deactivate=False)
        serializer = DoctorSlotTableLiveSerializer(record)
        return Response(serializer.data)
