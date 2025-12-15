from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from Bbhimsv2_backend.utils import save_audit


# ==================== Wing Master 28/07/2025 Mantu ==============================
class WingMasterLiveCreateView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        print("===========================", branch)
        records = WingMasterLive.objects.filter(branch=branch, is_deactivate=False)
        serializer = WingMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create."}, status=status.HTTP_403_FORBIDDEN
            )

        data = request.data.copy()
        data["code"] = generate_random_id("WING")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        data["updated_by"] = request.user.id

        serializer = WingMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT: CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="WingMasterLive",
                object_id=instance.code,
                description=f"Created Wing: {instance.wing_name}",
                user=request.user,
            )
            print("=================================================")
            return Response(
                {"message": "Record created successfully.", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WingMasterLiveRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return WingMasterLive.objects.get(code=code, is_deactivate=False)
        except WingMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = WingMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)

    # ============================
    # 🔥 PUT — FULL UPDATE
    # ============================
    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)

        old_name = record.wing_name  # before update

        serializer = WingMasterLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="WingMasterLive",
                object_id=updated_instance.code,
                description=f"Wing updated: '{old_name}' → '{updated_instance.wing_name}'",
                user=request.user
            )

            return Response({
                "message": "Record updated successfully.",
                "data": serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ============================
    #  PATCH — PARTIAL UPDATE
    # ============================
    def patch(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)

        old_name = record.wing_name  # before update

        serializer = WingMasterLiveSerializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            updated_instance = serializer.save()

            #  AUDIT LOG — UPDATE (PATCH)
            save_audit(
                request=request,
                action="UPDATE",
                model_name="WingMasterLive",
                object_id=updated_instance.code,
                description=f"Wing partially updated: '{old_name}' → '{updated_instance.wing_name}'",
                user=request.user
            )

            return Response({
                "message": "Record updated successfully.",
                "data": serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ============================
    #  DELETE — SOFT DELETE
    # ============================
    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.wing_name
        record.is_deactivate = True
        record.save()

        #  AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="WingMasterLive",
            object_id=record.code,
            description=f"Wing deactivated: {deleted_name}",
            user=request.user
        )

        return Response({"message": "Record deactivated successfully."}, status=status.HTTP_200_OK)


# ==================== Floor Master 28/07/2025 Mantu ==============================
class FloorMasterCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = FloorMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = FloorMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create."}, status=status.HTTP_403_FORBIDDEN
            )

        data = request.data.copy()
        data["code"] = generate_random_id("FLRM")
        data["branch"] = request.user.branch
        data["created_by"] = request.user.id
        data["updated_by"] = request.user.id
        serializer = FloorMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Record created successfully.", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FloorMasterLiveRetrieveUpdateDestroyView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return FloorMasterLive.objects.get(code=code, is_deactivate=False)
        except FloorMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = FloorMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = FloorMasterLiveSerializer(record, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def patch(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = FloorMasterLiveSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record is None:
            return Response(
                {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
            )

        # record.is_deactivate = True
        record.delete()
        return Response(
            {"message": "Record deactivated successfully."}, status=status.HTTP_200_OK
        )


# ==================== Room Master 28/07/2025 Mantu ==============================
class RoomMasterCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = RoomMasterLive.objects.filter(branch=branch, is_deactivate=False)
        serializer = RoomMasterLiveSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ROM")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        data["updated_by"] = request.user.id

        serializer = RoomMasterLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="RoomMasterLive",
                object_id=instance.code,
                description=f"Room created: {instance}",
                user=request.user
            )

            return Response(
                {"message": "Record created successfully.", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RoomMasterLiveRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return RoomMasterLive.objects.get(code=code, is_deactivate=False)
        except RoomMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = RoomMasterLiveSerializerView(record)
            return Response(serializer.data)
        return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.room_number

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = RoomMasterLiveSerializerView(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="RoomMasterLive",
                    object_id=code,
                    description=f"Room updated: {old_name} → {updated_instance.room_number}",
                    user=request.user
                )

                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, code):
        record = self.get_object(code)

        if record:
            old_name = record.room_number

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = RoomMasterLiveSerializerView(record, data=data, partial=True)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE (PATCH)
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="RoomMasterLive",
                    object_id=code,
                    description=f"Room updated (partial): {old_name} → {updated_instance.room_number}",
                    user=request.user
                )

                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)
    
    def delete(self, request, code):
        record = self.get_object(code)

        if record is None:
            return Response({"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND)

        room_name = record.room_number

        record.is_deactivate = True
        record.save()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="RoomMasterLive",
            object_id=code,
            description=f"Room deactivated: {room_name}",
            user=request.user
        )

        return Response(
            {"message": "Record deactivated successfully."},
            status=status.HTTP_200_OK,
        )


# ==================== Ward Category Master 28/07/2025 Mantu ==============================
class AdmissionWardCateCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = AdmissionWardCateLive.objects.filter(
            branch=request.user.branch.id, is_deactivate=False
        )
        serializer = AdmissionWardCateLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create."}, status=status.HTTP_403_FORBIDDEN
            )

        data = request.data.copy()
        data["code"] = generate_random_id("WADCAT")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        data["updated_by"] = request.user.id
        serializer = AdmissionWardCateLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Record created successfully.", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdmissionWardCateLiveRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return AdmissionWardCateLive.objects.get(pk=pk, is_deactivate=False)
        except AdmissionWardCateLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = AdmissionWardCateLiveSerializer(record)
            return Response(serializer.data)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = AdmissionWardCateLiveSerializer(record, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = AdmissionWardCateLiveSerializer(
                record, data=data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(pk)
        if record is None:
            return Response(
                {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
            )

        # record.is_deactivate = True
        record.delete()
        return Response(
            {"message": "Record deactivated successfully."}, status=status.HTTP_200_OK
        )


# ==================== Bed Master 30/07/2025 Mantu ==============================
class BedMasterCateCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = BedMasterLive.objects.filter(is_deactivate=False)
        serializer = BedMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create."}, status=status.HTTP_403_FORBIDDEN
            )

        data = request.data.copy()
        data["code"] = generate_random_id("WADCAT")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        data["updated_by"] = request.user.id
        serializer = BedMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Record created successfully.", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BedMasterLiveRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return BedMasterLive.objects.get(pk=pk, is_deactivate=False)
        except BedMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = BedMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = BedMasterLiveSerializer(record, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = BedMasterLiveSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully.", "data": serializer.data}
                )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(pk)
        if record is None:
            return Response(
                {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
            )

        # record.is_deactivate = True
        record.delete()
        return Response(
            {"message": "Record deactivated successfully."}, status=status.HTTP_200_OK
        )

    # ==================== Corporate Master 30/07/2025 Mantu ==============================
    # class CorporateMasterCreateView(APIView):
    #     authentication_classes = [JWTAuthentication]
    #     permission_classes = [IsAuthenticated]

    #     def get(self, request):
    #         records=CorporateMasterLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
    #         serializer=CorporateMasterLiveSerializer(records, many=True)
    #         return Response(serializer.data)

    #     def post(self, request):
    #         if not request.user.is_admin:
    #             return Response({"error":"Only Admin can create record"},status=status.HTTP_403_FORBIDDEN)

    #         data = request.data.copy()
    #         data['branch']= request.user.branch.id
    #         data['code'] = generate_random_id('CORP')
    #         data['created_by'] = request.user.id
    #         data['updated_by'] = request.user.id

    #         serializer=CorporateMasterLiveSerializer(data=data)
    #         if serializer.is_valid():
    #             serializer.save()
    #             return Response({
    #                 'message': "Record saved successfully",
    #                 "data":serializer.data
    #             }, status=status.HTTP_201_CREATED)
    #         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # class CorporateMasterRetrieveUpdateDesDestroyeView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return CorporateMasterLive.objects.get(pk=pk, is_deactivate=False)
        except CorporateMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = CorporateMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can updata record"},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = CorporateMasterLiveSerializer(record, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully"},
                    status=status.HTTP_200_OK,
                )
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update record"},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = CorporateMasterLiveSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {"message": "Record updated successfully"},
                    status=status.HTTP_200_OK,
                )
            return Response(serializer.errors, Status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete record"},
                status=status.HTTP_403_FORBIDDEN,
            )

        record = self.get_object(pk)
        if not record:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )

        record.delete()
        return Response(
            {"message": "Record deleted successfully."}, status=status.HTTP_200_OK
        )
