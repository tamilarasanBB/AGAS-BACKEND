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
import pandas as pd
from io import BytesIO
from django.http import HttpResponse
from .models import ServiceCategory
from Bbhimsv2_backend.utils import save_audit


class BruitThrillLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = BruitThrillLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = BruitThrillLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("BRT")  # auto code
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = BruitThrillLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="BruitThrillLive",
                object_id=instance.code,
                description=f"Bruit/Thrill created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BruitThrillLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return BruitThrillLive.objects.get(code=code)
        except BruitThrillLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BruitThrillLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = BruitThrillLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="BruitThrillLive",
                    object_id=code,
                    description=f"Bruit/Thrill updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.bruit_thrill
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="BruitThrillLive",
                object_id=code,
                description=f"Bruit/Thrill deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class HeparinTypeLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = HeparinTypeLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = HeparinTypeLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("HEP")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = HeparinTypeLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="HeparinTypeLive",
                object_id=instance.code,
                description=f"Heparin Type created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class HeparinTypeLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return HeparinTypeLive.objects.get(code=code)
        except HeparinTypeLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = HeparinTypeLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_value = record.heparine_name

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = HeparinTypeLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="HeparinTypeLive",
                    object_id=code,
                    description=f"Heparin Type updated: {old_value} → {updated_instance.heparine_name}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.heparine_name
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="HeparinTypeLive",
                object_id=code,
                description=f"Heparin Type deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class PermanentAccessMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = PermanentAccessMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = PermanentAccessMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("PAM")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = PermanentAccessMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="PermanentAccessMasterLive",
                object_id=instance.code,
                description=f"Permanent Access created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PermanentAccessMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PermanentAccessMasterLive.objects.get(code=code)
        except PermanentAccessMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = PermanentAccessMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.name
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = PermanentAccessMasterLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="PermanentAccessMasterLive",
                    object_id=code,
                    description=f"Permanent Access updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.name
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="PermanentAccessMasterLive",
                object_id=code,
                description=f"Permanent Access deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class NursingStationCounterLiveListCreateView(APIView):
    def get(self, request):
        records = NursingStationCounterLive.objects.all()
        print("records", records)
        serializer = NursingStationCounterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("NSC")  # auto code
        data["created_by"] = request.user.id
        serializer = NursingStationCounterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NursingStationCounterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return NursingStationCounterLive.objects.get(code=code)
        except NursingStationCounterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = NursingStationCounterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = NursingStationCounterLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PreEquipPreparationMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = PreEquipPreparationMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = PreEquipPreparationMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("PEP")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = PreEquipPreparationMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="PreEquipPreparationMasterLive",
                object_id=instance.code,
                description=f"Pre-Equip Preparation created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PreEquipPreparationMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PreEquipPreparationMasterLive.objects.get(code=code)
        except PreEquipPreparationMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = PreEquipPreparationMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.name
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = PreEquipPreparationMasterLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="PreEquipPreparationMasterLive",
                    object_id=code,
                    description=f"Pre-Equip Preparation updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.name
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="PreEquipPreparationMasterLive",
                object_id=code,
                description=f"Pre-Equip Preparation deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class DialyzerLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DialyzerLive.objects.all()
        print("records", records)
        serializer = DialyzerLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("DLZ")  # auto code
        data["created_by"] = request.user.id
        serializer = DialyzerLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialyzerLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DialyzerLive.objects.get(code=code)
        except DialyzerLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DialyzerLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = DialyzerLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class SecondryDialysisTheropistLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print(
            "@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@"
        )
        branch = request.user.branch
        records = SecondryDialysisTheropistLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        print("records", records)
        serializer = SecondryDialysisTheropistLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SDT")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = SecondryDialysisTheropistLiveSerializer(data=data)
        if serializer.is_valid():
            obj = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="SecondryDialysisTheropistLive",
                object_id=obj.code,
                description=f"Secondary Dialysis Therapist created: {obj}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SecondryDialysisTheropistLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return SecondryDialysisTheropistLive.objects.get(code=code)
        except SecondryDialysisTheropistLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = SecondryDialysisTheropistLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            old_name = records

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = SecondryDialysisTheropistLiveSerializer(records, data=data)
            if serializer.is_valid():
                obj = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="SecondryDialysisTheropistLive",
                    object_id=obj.code,
                    description=f"Secondary Dialysis Therapist updated: {old_name} → {obj}",
                    user=request.user,
                )

                return Response(serializer.data)

            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            name = records.sec_dial_therop
            records.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="SecondryDialysisTheropistLive",
                object_id=code,
                description=f"Secondary Dialysis Therapist deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class PrimaryDialysisTheropistLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print(
            "@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@"
        )
        branch = request.user.branch
        records = PrimaryDialysisTheropistLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        print("records", records)
        serializer = PrimaryDialysisTheropistLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("PDT")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = PrimaryDialysisTheropistLiveSerializer(data=data)
        if serializer.is_valid():
            obj = serializer.save()

            # 🔥 AUDIT LOG - CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="PrimaryDialysisTheropistLive",
                object_id=obj.code,
                description=f"Primary Dialysis Therapist created: {obj}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PrimaryDialysisTheropistLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PrimaryDialysisTheropistLive.objects.get(code=code)
        except PrimaryDialysisTheropistLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PrimaryDialysisTheropistLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            old_name = records

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = PrimaryDialysisTheropistLiveSerializer(records, data=data)
            if serializer.is_valid():
                obj = serializer.save()

                # 🔥 AUDIT LOG - UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="PrimaryDialysisTheropistLive",
                    object_id=obj.code,
                    description=f"Primary Dialysis Therapist updated: {old_name} → {obj}",
                    user=request.user,
                )

                return Response(serializer.data)

            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            name = records.pri_dial_therop
            records.delete()

            # 🔥 AUDIT LOG - DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="PrimaryDialysisTheropistLive",
                object_id=code,
                description=f"Primary Dialysis Therapist deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class BedChargeLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = BedChargeLive.objects.all()
        print("records", records)
        serializer = BedChargeLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("BCH")  # auto code
        data["created_by"] = request.user.id
        serializer = BedChargeLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BedChargeLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return BedChargeLive.objects.get(code=code)
        except BedChargeLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BedChargeLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = BedChargeLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class DesignationLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DesignationLive.objects.all()
        serializer = DesignationLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("DES")
        data["created_by"] = request.user.id

        serializer = DesignationLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            #  AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="DesignationLive",
                object_id=instance.code,
                description=f"Designation created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DesignationLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DesignationLive.objects.get(code=code)
        except DesignationLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DesignationLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = DesignationLiveSerializer(records, data=data)
            if serializer.is_valid():
                instance = serializer.save()

                # AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="DesignationLive",
                    object_id=code,
                    description=f"Designation updated: {instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            name = records.designation
            records.delete()

            #  AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="DesignationLive",
                object_id=code,
                description=f"Designation deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class CorporateMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = CorporateMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = CorporateMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["corporate_id"] = 1
        data["code"] = generate_random_id("CORP")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = CorporateMasterLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE (same style as RelationMasterLive)
            save_audit(
                request=request,
                action="CREATE",
                model_name="CorporateMasterLive",
                object_id=instance.code,
                description=f"Corporate created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CorporateMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return CorporateMasterLive.objects.get(code=code)
        except CorporateMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = CorporateMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.corporate_name  # 🔥 capture old name

            serializer = CorporateMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT — UPDATE (same style)
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="CorporateMasterLive",
                    object_id=code,
                    description=f"Corporate updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.corporate_name  # 🔥 capture before delete
            record.delete()

            # 🔥 AUDIT — DELETE (same style)
            save_audit(
                request=request,
                action="DELETE",
                model_name="CorporateMasterLive",
                object_id=code,
                description=f"Corporate deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class BillingGroupCorporateMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = BillingGroupCorporateMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = BillingGroupCorporateMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("BGCM")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = BillingGroupCorporateMasterLiveSerializer1(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="BillingGroupCorporateMasterLive",
                object_id=instance.code,
                description=f"Corporate BillingGroup created: Corporate={instance}, BillingGroup={instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BillingGroupCorporateMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return BillingGroupCorporateMasterLive.objects.filter(
                corporate_name_id=code
            )
        except BillingGroupCorporateMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BillingGroupCorporateMasterLiveSerializer(records, many=True)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)

        if records and records.exists():
            data = request.data.copy()
            data["updated_by"] = request.user.id

            old_data = records

            serializer = BillingGroupCorporateMasterLiveSerializer(
                records, data=data, many=True
            )

            if serializer.is_valid():
                serializer.save()

                # 🔥 AUDIT — UPDATE (BULK)
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="BillingGroupCorporateMasterLive",
                    object_id=code,
                    description=f"Updated {len(records)} linked BillingGroupCorporate records. Old Values: {old_data}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)

        if records and records.exists():
            deleted_items = records

            count = records.count()
            records.delete()

            # 🔥 AUDIT — DELETE (BULK)
            save_audit(
                request=request,
                action="DELETE",
                model_name="BillingGroupCorporateMasterLive",
                object_id=code,
                description=f"Deleted {count} BillingGroupCorporate records: {deleted_items}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class SampleMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = SampleMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = SampleMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SMP")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = SampleMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="SampleMaster",
                object_id=instance.code,
                description=f"Sample created: {instance}",  # adjust field name if different
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SampleMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return SampleMasterLive.objects.get(code=code)
        except SampleMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = SampleMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = getattr(record, "sample_name", str(record))  # adjust field if needed

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = SampleMasterLiveSerializer(record, data=data)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="SampleMaster",
                object_id=code,
                description=f"Sample updated: {old_name} → {updated_instance}",
                user=request.user,
            )

            return Response(serializer.data)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = getattr(record, "sample_name", str(record))

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="SampleMaster",
            object_id=code,
            description=f"Sample deleted: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


# class SampleMasterListCreateView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         records = SampleMasterLive.objects.all()  # Use the live implementation
#         serializer = SampleMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data = request.data.copy()
#         data["code"] = generate_random_id("SMP")  # auto code
#         data["created_by"] = request.user.id
#         serializer = SampleMasterLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         print(serializer.errors)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class SampleMasterRetrieveUpdateDestroyView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get_object(self, code):
#         try:
#             return SampleMasterLive.objects.get(
#                 code=code
#             )  # Use the live implementation
#         except SampleMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = SampleMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data = request.data.copy()
#             data["updated_by"] = request.user.id
#             serializer = SampleMasterLiveSerializer(records, data=data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             print("serializer.errors", serializer.errors)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, code):
#         records = self.get_object(code)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def get_object(self, code):
#         try:
#             return SampleMasterLive.objects.get(code=code)
#         except SampleMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = SampleMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = SampleMasterLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             print("serializer.errors", serializer.errors)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, code):
#         records = self.get_object(code)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class VolumeMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch

        records = VolumeMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = VolumeMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("VOL")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = VolumeMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="VolumeMaster",
                object_id=instance.code,
                description=f"Volume created: {instance}",  # adjust field name if different
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VolumeMasterLiveRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return VolumeMasterLive.objects.get(code=code)
        except VolumeMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = VolumeMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = getattr(
            record, "volume_name", str(record)
        )  # adjust based on your field

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = VolumeMasterLiveSerializer(record, data=data)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="VolumeMaster",
                object_id=code,
                description=f"Volume updated: {old_name} → {updated_instance}",
                user=request.user,
            )

            return Response(serializer.data)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = getattr(record, "volume", str(record))

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="VolumeMaster",
            object_id=code,
            description=f"Volume deleted: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class LabTestListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = LabTest.objects.all()
        serializer = LabTestSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        # data['code'] = generate_random_id('LAB')  # auto code
        # data['created_by'] = request.user.id
        serializer = LabTestSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LabTestRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return LabTest.objects.get(pk=pk)
        except LabTest.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LabTestSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LabTestSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class BillingGroupTariffLinkLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = BillingGroupTariffLinkLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = BillingGroupTariffLinkLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("BGT")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = BillingGroupTariffLinkLiveSerializerView(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="BillingGroupTariffLinkLive",
                object_id=instance.code,
                description=f"Billing Group Tariff Link created: BGroup={instance}, Tariff={instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BillingGroupTariffLinkLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return BillingGroupTariffLinkLive.objects.get(code=code)
        except BillingGroupTariffLinkLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = BillingGroupTariffLinkLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)

        if record:
            # 🔥 Capture old data for audit
            old_bgroup = record
            old_tariff = record.tariff

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = BillingGroupTariffLinkLiveSerializerView(record, data=data)

            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="BillingGroupTariffLinkLive",
                    object_id=code,
                    description=(
                        f"Billing Group Tariff Link updated: "
                        f"BillingGroup {old_bgroup} → {updated_instance}, "
                        f"Tariff {old_tariff} → {updated_instance}"
                    ),
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            # 🔥 Capture old info
            deleted_info = f"BGroup={record}, Tariff={record.tariff}"

            record.delete()

            # 🔥 AUDIT — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="BillingGroupTariffLinkLive",
                object_id=code,
                description=f"Billing Group Tariff Link deleted: {deleted_info}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class TariffMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = TariffMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = TariffMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("TAR")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = TariffMasterLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="TariffMasterLive",
                object_id=instance.code,
                description=f"Tariff Master created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TariffMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return TariffMasterLive.objects.get(code=code)
        except TariffMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = TariffMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = record.tariff_name

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = TariffMasterLiveSerializer(record, data=data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="TariffMasterLive",
                object_id=code,
                description=f"Tariff Master updated: {old_name} → {updated_instance}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.tariff_name

        record.delete()

        # 🔥 AUDIT — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="TariffMasterLive",
            object_id=code,
            description=f"Tariff Master deleted: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)

    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = BillingGroupLive.objects.all()
        serializer = BillingGroupLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("BIL")
        data["created_by"] = request.user.id

        serializer = BillingGroupLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="BillingGroupLive",
                object_id=instance.code,
                description=f"Billing Group created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BillingGroupLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return BillingGroupLive.objects.get(code=code)
        except BillingGroupLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = BillingGroupLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)

        if record:
            old_name = record.billing_group_id  # 🔥 save old field

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = BillingGroupLiveSerializer(record, data=data)

            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="BillingGroupLive",
                    object_id=code,
                    description=f"Billing Group updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.billing_group_id  # 🔥 capture name before delete
            record.delete()

            # 🔥 AUDIT — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="BillingGroupLive",
                object_id=code,
                description=f"Billing Group deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class ShiftMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ShiftMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = ShiftMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SHF")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = ShiftMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ShiftMasterLive",
                object_id=instance.code,
                description=f"Shift created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ShiftMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ShiftMasterLive.objects.get(code=code)
        except ShiftMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ShiftMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.shift_name
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = ShiftMasterLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="ShiftMasterLive",
                    object_id=code,
                    description=f"Shift updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.shift_name
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="ShiftMasterLive",
                object_id=code,
                description=f"Shift deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class ScheduleMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ScheduleMasterLive.objects.all()
        print("records", records)
        serializer = ScheduleMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SCH")  # auto code
        data["created_by"] = request.user.id
        serializer = ScheduleMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ScheduleMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ScheduleMasterLive.objects.get(code=code)
        except ScheduleMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ScheduleMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = ScheduleMasterLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class RatingLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = RatingLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = RatingLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("RAT")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = RatingLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="RatingLive",
                object_id=instance.code,
                description=f"Rating created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RatingLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return RatingLive.objects.get(code=code)
        except RatingLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = RatingLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_value = record.rating

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = RatingLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="RatingLive",
                    object_id=code,
                    description=f"Rating updated: {old_value} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.rating
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="RatingLive",
                object_id=code,
                description=f"Rating deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class ClosingAttendentLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ClosingAttendentLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = ClosingAttendentLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("CLA")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = ClosingAttendentLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ClosingAttendentLive",
                object_id=instance.code,
                description=f"Closing Attendent created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ClosingAttendentLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ClosingAttendentLive.objects.get(code=code)
        except ClosingAttendentLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ClosingAttendentLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.closing_attendent
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = ClosingAttendentLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="ClosingAttendentLive",
                    object_id=code,
                    description=f"Closing Attendent updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.closing_attendent
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="ClosingAttendentLive",
                object_id=code,
                description=f"Closing Attendent deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class DialysisStatusMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
        branch = request.user.branch
        records = DialysisStatusMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        print("records", records)
        serializer = DialysisStatusMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("DSM")  # auto code
        data["created_by"] = request.user.id
        serializer = DialysisStatusMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialysisStatusMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DialysisStatusMasterLive.objects.get(code=code)
        except DialysisStatusMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DialysisStatusMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = DialysisStatusMasterLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class AssetTypeLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = AssetTypeLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = AssetTypeLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("AST")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = AssetTypeLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="AssetTypeLive",
                object_id=instance.code,
                description=f"Asset Type created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AssetTypeLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return AssetTypeLive.objects.get(code=code)
        except AssetTypeLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = AssetTypeLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.asset_type

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = AssetTypeLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="AssetTypeLive",
                    object_id=code,
                    description=f"Asset Type updated: {old_name} → {updated_instance.asset_type}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.asset_type
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="AssetTypeLive",
                object_id=code,
                description=f"Asset Type deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class MachineNameLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("mapla na tha da")
        branch = request.user.branch
        records = MachineNameLive.objects.filter(is_deactivate=False, branch=branch)
        print("recodddddrds", records)
        serializer = MachineNameLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("MCH")  # auto code
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = MachineNameLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()
            print("audit log data is being saved here")
            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="MachineNameLive",
                object_id=instance.code,
                description=f"Machine created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MachineNameLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return MachineNameLive.objects.get(code=code)
        except MachineNameLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = MachineNameLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = MachineNameLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class CompletionStatusMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = CompletionStatusMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = CompletionStatusMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("=========================")
        data = request.data.copy()
        data["code"] = generate_random_id("CSM")  # auto code
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = CompletionStatusMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="CompletionStatusMasterLive",
                object_id=instance.code,
                description=f"Completion Status created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompletionStatusMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return CompletionStatusMasterLive.objects.get(code=code)
        except CompletionStatusMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = CompletionStatusMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = CompletionStatusMasterLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serializer.errors", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class NeedleTypeLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = NeedleTypeLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = NeedleTypeLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("NTL")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = NeedleTypeLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="NeedleTypeLive",
                object_id=instance.code,
                description=f"Needle Type created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NeedleTypeLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return NeedleTypeLive.objects.get(code=code)
        except NeedleTypeLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = NeedleTypeLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.needle_type

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = NeedleTypeLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="NeedleTypeLive",
                    object_id=code,
                    description=f"Needle Type updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.needle_type
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="NeedleTypeLive",
                object_id=code,
                description=f"Needle Type deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class AnticoagulationLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = AnticoagulationLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = AnticoagulationLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ANT")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = AnticoagulationLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="AnticoagulationLive",
                object_id=instance.code,
                description=f"Anticoagulation created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AnticoagulationLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return AnticoagulationLive.objects.get(code=code)
        except AnticoagulationLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = AnticoagulationLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_value = record.anticoagulation_name

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = AnticoagulationLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="AnticoagulationLive",
                    object_id=code,
                    description=f"Anticoagulation updated: {old_value} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_value = record.anticoagulation_name
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="AnticoagulationLive",
                object_id=code,
                description=f"Anticoagulation deleted: {deleted_value}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class ServiceTestListCreateView(APIView):
    def get(self, request):
        records = ServiceTestLive.objects.all()
        serializer = ServiceTestLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SCT")  # auto code
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = ServiceTestLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceTestRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ServiceTest.objects.get(code=code)
        except ServiceTest.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ServiceTestLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = ServiceTestLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class ServiceRangeCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ServiceTestLive.objects.filter(
            branch=request.user.branch.id, is_deactivate=False
        )
        serializer = ServiceTestLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create."}, status=status.HTTP_403_FORBIDDEN
            )

        data = request.data.copy()
        data["code"] = generate_random_id("SERT")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        data["updated_by"] = request.user.id
        serializer = ServiceTestLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Record created successfully.", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceRangeLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ServiceTestLive.objects.get(code=code, is_deactivate=False)
        except ServiceTestLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ServiceTestLiveSerializer(record)
            return Response(serializer.data)
        return Response(
            {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(code)
        if record:
            serializer = ServiceTestLiveSerializer(record, data=request.data)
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
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can update."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(code)
        if record:
            serializer = ServiceTestLiveSerializer(
                record, data=request.data, partial=True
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

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can delete."}, status=status.HTTP_403_FORBIDDEN
            )

        record = self.get_object(code)
        if record is None:
            return Response(
                {"error": "Record not found."}, status=status.HTTP_404_NOT_FOUND
            )

        record.is_deactivate = True
        record.save()
        return Response(
            {"message": "Record deactivated successfully."}, status=status.HTTP_200_OK
        )


class DialyzerRatingMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DialyzerRatingMasterLive.objects.all()
        print("recordsjjjjsss", records)
        serializer = DialyzerRatingMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = DialyzerRatingMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialyzerRatingMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DialyzerRatingMaster.objects.get(code=code)
        except DialyzerRatingMaster.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DialyzerRatingMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = DialyzerRatingMasterLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class DialysisShiftMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DialysisShiftMasterLive.objects.all()
        print("recordskjjfa", records)
        serializer = DialysisShiftMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = DialysisShiftMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialysisShiftMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DialysisShiftMasterLive.objects.get(code=code)
        except DialysisShiftMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DialysisShiftMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(ConnectionRefusedError)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = DialysisShiftMasterLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class CompanySettingListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = CompanySetting.objects.all()
        serializer = CompanySettingLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = CompanySettingLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompanySettingRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return CompanySetting.objects.get(code=code)
        except CompanySetting.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = CompanySettingLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = CompanySettingLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


import pandas as pd
from django.db import transaction
import csv

# class ServiceCategoryUploadView(APIView):
#     def post(self, request):
#         try:
#             file = request.FILES.get('file')
#             print("--------------------",file,request.user)

#             if not file:
#                 return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

#             # Read Excel using pandas
#             df = pd.read_excel(file)
#             df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

#             required_columns = ['service_category', 'description']
#             missing = [col for col in required_columns if col not in df.columns]
#             if missing:
#                 return Response({'error': f"Excel must contain columns: {required_columns}, missing: {missing}"})
#             created_count = 0
#             updated_count = 0

#             with transaction.atomic():
#                 for _, row in df.iterrows():
#                     service_category = str(row['service_category']).strip()
#                     description = str(row['description']).strip() if pd.notna(row['description']) else ""
#                     print("ROW:", row.to_dict())
#                     print("Service Category:", service_category)
#                     if not service_category:
#                         continue  # skip empty rows

#                     obj, created = ServiceCategoryLive.objects.get_or_create(
#                         service_category=service_category,
#                         # branch=request.branch,
#                         defaults={
#                             'code': generate_random_id('ABC'),
#                             'description': description,
#                             'created_by': request.user,
#                             'updated_by': request.user
#                         }
#                     )

#                     if not created:
#                         # Update description if already exists
#                         obj.description = description
#                         obj.updated_by = request.user
#                         obj.save()
#                         updated_count += 1
#                     else:
#                         created_count += 1

#             return Response({
#                 'message': 'Upload completed successfully',
#                 'created': created_count,
#                 'updated': updated_count
#             }, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("----------------1",e)
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ServiceCategoryUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            file = request.FILES.get("file")
            print("--------------------", file, request.user)

            if not file:
                return Response(
                    {"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST
                )

            # Get file extension
            file_name = file.name.lower()
            print("Uploaded File:", file_name)

            # Read CSV or Excel
            if file_name.endswith(".csv"):
                df = pd.read_csv(file)
            elif file_name.endswith(".xls") or file_name.endswith(".xlsx"):
                df = pd.read_excel(file)
            else:
                return Response(
                    {"error": "Invalid file type. Only CSV, XLS, XLSX allowed."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Normalize column names
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

            required_columns = ["service_category", "description"]
            missing = [col for col in required_columns if col not in df.columns]

            if missing:
                return Response(
                    {
                        "error": f"File must contain columns: {required_columns}, missing: {missing}"
                    }
                )

            created_count = 0
            updated_count = 0

            with transaction.atomic():
                for _, row in df.iterrows():
                    service_category = str(row.get("service_category", "")).strip()
                    description = str(row.get("description", "")).strip()

                    print("ROW:", row.to_dict())

                    if not service_category:
                        continue  # Skip blank rows

                    obj, created = ServiceCategoryLive.objects.get_or_create(
                        service_category=service_category,
                        defaults={
                            "code": generate_random_id("ABC"),
                            "description": description,
                            "created_by": request.user,
                            "updated_by": request.user,
                        },
                    )

                    if created:
                        created_count += 1
                    else:
                        # Update existing record
                        obj.description = description
                        obj.updated_by = request.user
                        obj.save()
                        updated_count += 1

            return Response(
                {
                    "message": "Upload completed successfully",
                    "file_name": file_name,
                    "created": created_count,
                    "updated": updated_count,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            print("----------ERROR----------", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


# class ServiceCategoryUploadView(APIView):
#     def post(self, request):
#         try:
#             print("====== UPLOAD API CALLED ======")
#             print("Request User:", request.user)

#             file = request.FILES.get('file')
#             print("Uploaded File:", file)

#             if not file:
#                 print("ERROR: No file uploaded")
#                 return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

#             # Read Excel using pandas
#             print("Reading Excel File...")
#             df = pd.read_excel(file)
#             print("Raw Columns:", list(df.columns))

#             df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
#             print("Processed Columns:", list(df.columns))

#             required_columns = ['service_category', 'description']
#             print("Required Columns:", required_columns)

#             missing = [col for col in required_columns if col not in df.columns]
#             print("Missing Columns:", missing)

#             if missing:
#                 print("ERROR: Missing Required Columns:", missing)
#                 return Response({'error': f"Excel must contain columns: {required_columns}, missing: {missing}"})

#             created_count = 0
#             updated_count = 0

#             print("======= STARTING DATABASE SAVE PROCESS =======")

#             with transaction.atomic():
#                 for index, row in df.iterrows():
#                     print(f"\n----- Processing Row {index + 1} -----")
#                     print("Row Data:", row.to_dict())

#                     service_category = str(row['service_category']).strip()
#                     description = str(row['description']).strip() if pd.notna(row['description']) else ""

#                     print("Cleaned Service Category:", service_category)
#                     print("Cleaned Description:", description)

#                     if not service_category:
#                         print("SKIPPED: Empty Service Category")
#                         continue

#                     print("Checking if record exists in DB...")

#                     obj, created = ServiceCategoryLive.objects.get_or_create(
#                         service_category=service_category,
#                         defaults={
#                             'code': generate_random_id('ABC'),
#                             'description': description,
#                             'created_by': request.user,
#                             'updated_by': request.user
#                         }
#                     )

#                     if created:
#                         print("Record CREATED with Code:", obj.code)
#                         created_count += 1
#                     else:
#                         print("Record EXISTS → Updating Description...")
#                         obj.description = description
#                         obj.updated_by = request.user
#                         obj.save()
#                         updated_count += 1
#                         print("Record UPDATED Successfully")

#             print("\n======= UPLOAD COMPLETED =======")
#             print("Created Count:", created_count)
#             print("Updated Count:", updated_count)

#             return Response({
#                 'message': 'Upload completed successfully',
#                 'created': created_count,
#                 'updated': updated_count
#             }, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("===== ERROR OCCURRED =====")
#             print("ERROR MESSAGE:", str(e))
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


#                     print("Checking if record exists in DB...")

#                     obj, created = ServiceCategoryLive.objects.get_or_create(
#                         service_category=service_category,
#                         defaults={
#                             'code': generate_random_id('ABC'),
#                             'description': description,
#                             'created_by': request.user,
#                             'updated_by': request.user
#                         }
#                     )

#                     if created:
#                         print("Record CREATED with Code:", obj.code)
#                         created_count += 1
#                     else:
#                         print("Record EXISTS → Updating Description...")
#                         obj.description = description
#                         obj.updated_by = request.user
#                         obj.save()
#                         updated_count += 1
#                         print("Record UPDATED Successfully")

#             print("\n======= UPLOAD COMPLETED =======")
#             print("Created Count:", created_count)
#             print("Updated Count:", updated_count)

#             return Response({
#                 'message': 'Upload completed successfully',
#                 'created': created_count,
#                 'updated': updated_count
#             }, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("===== ERROR OCCURRED =====")
#             print("ERROR MESSAGE:", str(e))
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ServiceCategoryTemplate(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        file_name = "service_category_template.csv"

        # CSV response headers
        response = HttpResponse(
            content_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="{file_name}"'},
        )

        writer = csv.writer(response)

        # REQUIRED UPLOAD COLUMNS
        writer.writerow(["service_category", "description"])

        # Fetch dynamic data
        items = ServiceCategoryLive.objects.all().order_by("code")

        for item in items:
            writer.writerow(
                [item.service_category, item.description if item.description else ""]
            )

        return response


# class ServiceCategoryUploadView(APIView):
#     """
#     API to upload Excel/CSV and update or create records
#     """

#     def post(self, request):
#         try:
#             file = request.FILES.get('file')
#             if not file:
#                 return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

#             # Support XLSX and CSV both
#             if file.name.endswith('.csv'):
#                 df = pd.read_csv(file)
#             else:
#                 df = pd.read_excel(file)

#             df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

#             required = ['service_category', 'description']
#             missing = [c for c in required if c not in df.columns]
#             if missing:
#                 return Response({'error': f"Missing columns: {missing}"}, status=status.HTTP_400_BAD_REQUEST)

#             created_count, updated_count = 0, 0
#             with transaction.atomic():
#                 for _, row in df.iterrows():
#                     name = str(row['service_category']).strip()
#                     desc = str(row['description']).strip() if pd.notna(row['description']) else ""
#                     if not name:
#                         continue

#                     obj, created = ServiceCategoryLive.objects.get_or_create(
#                         service_category=name,
#                         defaults={
#                             'description': desc,
#                             'created_by': request.user,
#                             'updated_by': request.user,
#                         }
#                     )
#                     if created:
#                         created_count += 1
#                     else:
#                         obj.description = desc
#                         obj.updated_by = request.user
#                         obj.save()
#                         updated_count += 1

#             return Response({
#                 'message': 'Upload completed successfully',
#                 'created': created_count,
#                 'updated': updated_count,
#                 'filename': file.name
#             }, status=status.HTTP_200_OK)

#         except Exception as e:
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ServiceSubCategoryUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            print("==== Inside ServiceSubCategory POST ====")
            file = request.FILES.get("file")

            if not file:
                return Response(
                    {"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST
                )

            file_name = file.name.lower()

            # ---- Read CSV or Excel ----
            if file_name.endswith(".csv"):
                df = pd.read_csv(file)
            elif file_name.endswith(".xlsx") or file_name.endswith(".xls"):
                df = pd.read_excel(file)
            else:
                return Response(
                    {"error": "Only CSV, XLS, XLSX allowed"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # ---- Normalize Columns ----
            df.columns = [
                str(col).strip().lower().replace(" ", "_") for col in df.columns
            ]

            required = ["service_category", "service_sub_category", "description"]
            missing = [col for col in required if col not in df.columns]

            if missing:
                return Response(
                    {"error": f"Missing columns: {missing}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            created_count = 0
            updated_count = 0

            with transaction.atomic():
                for _, row in df.iterrows():

                    cat = (
                        ""
                        if pd.isna(row["service_category"])
                        else str(row["service_category"]).strip()
                    )
                    subcat = (
                        ""
                        if pd.isna(row["service_sub_category"])
                        else str(row["service_sub_category"]).strip()
                    )
                    desc = (
                        ""
                        if pd.isna(row["description"])
                        else str(row["description"]).strip()
                    )

                    # Skip Blank Lines
                    if not cat and not subcat:
                        continue

                    # ---- Category must exist ----
                    try:
                        category_obj = ServiceCategoryLive.objects.get(
                            service_category__iexact=cat
                        )
                    except ServiceCategoryLive.DoesNotExist:
                        return Response(
                            {
                                "error": f"Category '{cat}' not found. Upload Service Category first."
                            },
                            status=status.HTTP_400_BAD_REQUEST,
                        )

                    # ---- Create or update subcategory ----
                    obj = ServiceSubCategoryLive.objects.filter(
                        service_category=category_obj,
                        service_sub_category__iexact=subcat,
                    ).first()

                    if obj:
                        # Update
                        obj.description = desc
                        obj.updated_by = request.user
                        obj.save()
                        updated_count += 1
                    else:
                        # Create
                        ServiceSubCategoryLive.objects.create(
                            service_category=category_obj,
                            service_sub_category=subcat,
                            description=desc,
                            code=generate_random_id("SUB"),
                            created_by=request.user,
                            updated_by=request.user,
                            branch=getattr(request.user, "branch", None),
                        )
                        created_count += 1

            return Response(
                {
                    "message": "Upload completed successfully",
                    "created": created_count,
                    "updated": updated_count,
                    "file": file_name,
                }
            )

        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ServiceSubCategoryTemplate(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        file_name = "service_sub_category_template.csv"

        # CSV headers
        response = HttpResponse(
            content_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="{file_name}"'},
        )

        writer = csv.writer(response)

        # REQUIRED COLUMNS FOR UPLOAD
        writer.writerow(["service_category", "service_sub_category", "description"])

        # Fetch dynamic data
        subcategories = ServiceSubCategoryLive.objects.select_related(
            "service_category"
        ).order_by("code")

        for item in subcategories:
            writer.writerow(
                [
                    (
                        item.service_category.service_category
                        if item.service_category
                        else ""
                    ),
                    item.service_sub_category,
                    item.description if item.description else "",
                ]
            )

        return response


# class ServiceDepartmentUploadView(APIView):
#     def post(self, request):
#         try:
#             print("==== Inside POST ====")
#             file = request.FILES.get('file')
#             print("==== File:", file)

#             if not file:
#                 print("==== No file uploaded ====")
#                 return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

#             # Read Excel
#             df = pd.read_excel(file)
#             print("==== DataFrame Columns ====", df.columns.tolist())

#             # Normalize headers
#             df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
#             print("==== Normalized Columns ====", df.columns.tolist())

#             required_columns = ['service_department', 'description']
#             missing = [col for col in required_columns if col not in df.columns]
#             if missing:
#                 print("==== Missing Columns ====", missing)
#                 return Response({'error': f"Missing columns: {missing}"}, status=status.HTTP_400_BAD_REQUEST)

#             created_count = 0
#             updated_count = 0

#             print("==== Starting DB Transaction ====")
#             with transaction.atomic():
#                 for _, row in df.iterrows():
#                     print("ROW:", row.to_dict())  # 👈 should print each Excel row
#                     service_department = str(row['service_department']).strip()
#                     description = str(row['description']).strip() if pd.notna(row['description']) else ""

#                     if not service_department:
#                         print("---- Skipping empty row ----")
#                         continue
#                     branch_id=request.user.branch,
#                     obj, created = ServiceDepartmentLive.objects.get_or_create(
#                         service_department=service_department,

#                         defaults={
#                             'code': generate_random_id('ABC'),
#                             'description': description,
#                             'created_by': request.user,
#                             'updated_by': request.user,

#                         }
#                     )

#                     if not created:
#                         obj.description = description
#                         obj.updated_by = request.user
#                         obj.save()
#                         updated_count += 1
#                     else:
#                         created_count += 1

#             print("==== Upload Completed ====")
#             print("Created:", created_count, "Updated:", updated_count)

#             return Response({
#                 'message': 'Upload completed successfully',
#                 'created': created_count,
#                 'updated': updated_count
#             }, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("==== Exception ====", str(e))
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ServiceDepartmentUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        branch = request.user.branch
        print("bbbbbbbbbbbbbbb", branch)
        try:
            file = request.FILES.get("file")
            print("Uploaded File:", file, request.user)

            if not file:
                return Response(
                    {"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST
                )

            # Detect file type
            file_name = file.name.lower()
            if file_name.endswith(".csv"):
                df = pd.read_csv(file)
            elif file_name.endswith(".xls") or file_name.endswith(".xlsx"):
                df = pd.read_excel(file)
            else:
                return Response(
                    {"error": "Invalid file type. Only CSV, XLS, XLSX allowed."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Normalize columns
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
            print("Normalized Columns:", df.columns.tolist())

            # Required columns
            required_columns = ["service_department", "description"]
            missing = [col for col in required_columns if col not in df.columns]

            if missing:
                return Response(
                    {
                        "error": f"File must contain columns: {required_columns}, missing: {missing}"
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            created_count = 0
            updated_count = 0

            with transaction.atomic():
                for _, row in df.iterrows():
                    print("ROW:", row.to_dict())

                    service_department = str(row.get("service_department", "")).strip()
                    description = str(row.get("description", "")).strip()

                    if not service_department:
                        continue  # Skip blank

                    obj, created = ServiceDepartmentLive.objects.get_or_create(
                        service_department=service_department,
                        defaults={
                            "code": generate_random_id("ABC"),
                            "description": description,
                            "created_by": request.user,
                            "updated_by": request.user,
                            "branch": branch,
                        },
                    )

                    if created:
                        created_count += 1
                    else:
                        obj.description = description
                        obj.updated_by = request.user
                        obj.branch = request.user
                        obj.save()
                        updated_count += 1

            return Response(
                {
                    "message": "Upload completed successfully",
                    "file_name": file_name,
                    "created": created_count,
                    "updated": updated_count,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            print("ERROR:", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ServiceSubdepartmentUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            file = request.FILES.get("file")
            print("Uploaded File:", file, request.user)

            if not file:
                return Response(
                    {"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST
                )

            # detect file type and read
            file_name = file.name.lower()
            if file_name.endswith(".csv"):
                df = pd.read_csv(file)
            elif file_name.endswith(".xls") or file_name.endswith(".xlsx"):
                df = pd.read_excel(file)
            else:
                return Response(
                    {"error": "Invalid file type. Only CSV, XLS, XLSX allowed."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # normalize columns
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
            print("Normalized Columns:", df.columns.tolist())

        #             # ✅ Normalize headers
        #             df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
        #             print("==== Normalized Columns ====", df.columns.tolist())

        #             # ✅ Required columns
        #             required_columns = ['service_category', 'service_sub_category', 'description']
        #             missing = [col for col in required_columns if col not in df.columns]
        #             if missing:
        #                 print("==== Missing Columns ====", missing)
        #                 return Response({'error': f"Missing columns: {missing}"}, status=status.HTTP_400_BAD_REQUEST)

        #             created_count = 0
        #             updated_count = 0

        #             with transaction.atomic():
        #                 for _, row in df.iterrows():
        #                     print("ROW:", row.to_dict())

        #                     # Get and clean values
        #                     service_category_name = str(row['service_category']).strip()
        #                     service_sub_category_name = str(row['service_sub_category']).strip()
        #                     description = str(row['description']).strip() if pd.notna(row['description']) else ""

        #                     if not service_category_name or not service_sub_category_name:
        #                         print("---- Skipping empty row ----")
        #                         continue

        #                     # ✅ Find related category (by name)
        #                     try:
        #                         service_category_obj = ServiceCategoryLive.objects.get_or_create(service_category__iexact=service_category_name)
        #                     except ServiceCategoryLive.DoesNotExist:
        #                         print(f"==== Category not found for: {service_category_name} ====")
        #                         return Response({'error': f"Service Category '{service_category_name}' not found."},
        #                                         status=status.HTTP_400_BAD_REQUEST)

        #                     # ✅ Create or update subcategory
        #                     obj, created = ServiceSubCategoryLive.objects.get_or_create(
        #                         service_sub_category=service_sub_category_name,
        #                         service_category=service_category_obj,
        #                         defaults={
        #                             'code': generate_random_id('SUB'),
        #                             'description': description,
        #                             'created_by': request.user,
        #                             'updated_by': request.user,
        #                             'branch': request.user.branch if hasattr(request.user, 'branch') else None
        #                         }
        #                     )

        #                     if not created:
        #                         obj.description = description
        #                         obj.updated_by = request.user
        #                         obj.service_category = service_category_obj
        #                         obj.save()
        #                         updated_count += 1
        #                     else:
        #                         created_count += 1

        #             print("==== Upload Completed ====")
        #             print("Created:", created_count, "Updated:", updated_count)

        #             return Response({
        #                 'message': 'Upload completed successfully',
        #                 'created': created_count,
        #                 'updated': updated_count
        #             }, status=status.HTTP_200_OK)

        #         except Exception as e:
        #             print("==== Exception ====", str(e))
        #             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        # class ServiceSubCategoryUploadView(APIView):
        #     def post(self, request):
        #         try:
        #             print("==== Inside ServiceSubCategory POST ====")
        #             file = request.FILES.get('file')
        #             print("==== File:", file)

        #             if not file:
        #                 return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

        #             # ✅ Read Excel
        #             df = pd.read_excel(file)
        #             print("==== DataFrame Columns ====", df.columns.tolist())

        #             # ✅ Normalize headers
        #             df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
        #             print("==== Normalized Columns ====", df.columns.tolist())

        #             # ✅ Required columns
        #             required_columns = ['service_category', 'service_sub_category', 'description']
        #             missing = [col for col in required_columns if col not in df.columns]
        #             if missing:
        #                 print("==== Missing Columns ====", missing)
        #                 return Response({'error': f"Missing columns: {missing}"}, status=status.HTTP_400_BAD_REQUEST)

        #             created_count = 0
        #             updated_count = 0

        #             with transaction.atomic():
        #                 for _, row in df.iterrows():
        #                     print("ROW:", row.to_dict())

        #                     # Get and clean values
        #                     service_category_name = str(row['service_category']).strip()
        #                     service_sub_category_name = str(row['service_sub_category']).strip()
        #                     description = str(row['description']).strip() if pd.notna(row['description']) else ""

        #                     if not service_category_name or not service_sub_category_name:
        #                         print("---- Skipping empty row ----")
        #                         continue

        #                     # ✅ Find related category (by name)
        #                     try:
        #                         service_category_obj = ServiceCategoryLive.objects.get(service_category__iexact=service_category_name)
        #                     except ServiceCategoryLive.DoesNotExist:
        #                         print(f"==== Category not found for: {service_category_name} ====")
        #                         return Response({'error': f"Service sub_cat '{service_sub_category_name}' not found."},
        #                                         status=status.HTTP_400_BAD_REQUEST)

        #                     # ✅ Create or update subcategory
        #                     obj, created = ServiceSubCategoryLive.objects.get_or_create(
        #                         service_sub_category=service_sub_category_name,
        #                         service_category=service_category_obj,
        #                         defaults={
        #                             'code': generate_random_id('SUB'),
        #                             'description': description,
        #                             'created_by': request.user,
        #                             'updated_by': request.user,
        #                             'branch': request.user.branch if hasattr(request.user, 'branch') else None
        #                         }
        #                     )

        #                     if not created:
        #                         obj.description = description
        #                         obj.updated_by = request.user
        #                         obj.service_category = service_category_obj
        #                         obj.save()
        #                         updated_count += 1
        #                     else:
        #                         created_count += 1

        #             print("==== Upload Completed ====")
        #             print("Created:", created_count, "Updated:", updated_count)

        #             return Response({
        #                 'message': 'Upload completed successfully',
        #                 'created': created_count,
        #                 'updated': updated_count
        #             }, status=status.HTTP_200_OK)

        except Exception as e:
            print("==== Exception ====", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ServiceSubCategoryUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            print("==== Inside ServiceSubCategory POST ====")
            file = request.FILES.get("file")
            print("==== File:", file)

            if not file:
                return Response(
                    {"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST
                )

            # filename & extension check
            file_name = file.name.lower()
            print("==== Uploaded filename:", file_name)

            # Read CSV or Excel
            if file_name.endswith(".csv"):
                # use sensible defaults for CSV reading
                df = pd.read_csv(file, skip_blank_lines=True)
            elif file_name.endswith(".xls") or file_name.endswith(".xlsx"):
                df = pd.read_excel(file)
            else:
                return Response(
                    {"error": "Invalid file type. Only CSV, XLS, XLSX allowed."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            print("==== DataFrame Columns ====", df.columns.tolist())

            # Normalize headers
            df.columns = [
                str(col).strip().lower().replace(" ", "_") for col in df.columns
            ]
            print("==== Normalized Columns ====", df.columns.tolist())

            # Required columns
            required_columns = [
                "service_category",
                "service_sub_category",
                "description",
            ]

            missing = [col for col in required_columns if col not in df.columns]
            if missing:
                return Response(
                    {
                        "error": f"File must contain columns: {required_columns}, missing: {missing}"
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            created_count = 0
            updated_count = 0
            errors = []

            with transaction.atomic():

                for _, row in df.iterrows():
                    # convert to dict to avoid pandas scalar surprises
                    row_dict = row.to_dict()
                    print("ROW:", row_dict)

                    # Safe get and clean values
                    service_category_name = str(
                        row_dict.get("service_category", "")
                    ).strip()
                    service_sub_category_name = str(
                        row_dict.get("service_sub_category", "")
                    ).strip()
                    description = ""
                    if pd.notna(row_dict.get("description", "")):
                        description = str(row_dict.get("description", "")).strip()

                    if not service_category_name or not service_sub_category_name:
                        print("---- Skipping empty/invalid row ----")
                        continue

                    # Find related category (case-insensitive)
                    try:
                        service_category_obj = ServiceCategoryLive.objects.get(
                            service_category__iexact=service_category_name
                        )
                    except ServiceCategoryLive.DoesNotExist:
                        print(
                            f"==== Category not found for: {service_category_name} ===="
                        )
                        return Response(
                            {
                                "error": f"Service category '{service_category_name}' not found for subcategory '{service_sub_category_name}'."
                            },
                            status=status.HTTP_400_BAD_REQUEST,
                        )

                    # Create or update subcategory
                    obj, created = ServiceSubCategoryLive.objects.get_or_create(
                        service_sub_category=service_sub_category_name,
                        service_category=service_category_obj,
                        defaults={
                            "code": generate_random_id("SUB"),
                            "description": description,
                            "created_by": request.user,
                            "updated_by": request.user,
                            "branch": getattr(request.user, "branch", None),
                        },
                    )

                    if created:
                        created_count += 1
                    else:
                        # update fields if changed
                        obj.description = description
                        obj.updated_by = request.user
                        obj.service_category = service_category_obj
                        obj.save()
                        updated_count += 1

            print("==== Upload Completed ====")
            print("Created:", created_count, "Updated:", updated_count)

            return Response(
                {
                    "message": "Upload completed successfully",
                    "file_name": file_name,
                    "created": created_count,
                    "updated": updated_count,
                }
            )
            if errors:
                response_payload["errors"] = errors

            return Response(response_payload, status=status.HTTP_200_OK)

        except Exception as e:
            print("ERROR:", str(e))
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class ServiceSubCategoryTemplate(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        file_name = "service_sub_category_template.csv"

        # CSV headers
        response = HttpResponse(
            content_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="{file_name}"'},
        )

        writer = csv.writer(response)

        # REQUIRED COLUMNS FOR UPLOAD
        writer.writerow(["service_category", "service_sub_category", "description"])

        # Fetch dynamic data
        subcategories = ServiceSubCategoryLive.objects.select_related(
            "service_category"
        ).order_by("code")

        for item in subcategories:
            writer.writerow(
                [
                    (
                        item.service_category.service_category
                        if item.service_category
                        else ""
                    ),
                    item.service_sub_category,
                    item.description if item.description else "",
                ]
            )

        return response


class ServiceDepartmentUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            file = request.FILES.get("file")
            branch = request.user.branch
            print("bbbbbbbbbbbbbbb", branch)
            if not file:
                return Response(
                    {"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST
                )

            # ------------------------------
            #     Detect CSV / XLS / XLSX
            # ------------------------------
            file_name = file.name.lower()
            if file_name.endswith(".csv"):
                df = pd.read_csv(file)
            elif file_name.endswith(".xls") or file_name.endswith(".xlsx"):
                df = pd.read_excel(file)
            else:
                return Response(
                    {"error": "Invalid file type. Only CSV, XLS, XLSX are supported."},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Normalize headers
            df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

            # Required columns
            required_columns = ["code", "service_name", "charges"]
            missing = [c for c in required_columns if c not in df.columns]
            if missing:
                return Response(
                    {"error": f"Missing columns: {missing}"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            created_count = 0
            updated_count = 0
            errors = []

            # ------------------------------
            #     Main Processing Block
            # ------------------------------
            with transaction.atomic():
                for index, row in df.iterrows():
                    try:
                        code = str(row.get("code", "")).strip()
                        service_name = str(row.get("service_name", "")).strip()
                        charges = (
                            float(row.get("charges", 0))
                            if pd.notna(row.get("charges"))
                            else 0
                        )

                        if not code:
                            errors.append(f"Row {index+1}: Code is required")
                            continue

                        if not service_name:
                            errors.append(f"Row {index+1}: Service Name is required")
                            continue

                        # ------------------------------
                        #  Fetch Related Objects Safely
                        # ------------------------------
                        def get_obj(model, field, value, row_num):
                            if not value:
                                return None
                            obj = model.objects.filter(
                                **{f"{field}__iexact": value}
                            ).first()
                            if not obj:
                                errors.append(
                                    f"Row {row_num}: {model.__name__} '{value}' not found"
                                )
                            return obj

                        service_category_obj = get_obj(
                            ServiceCategoryLive,
                            "service_category",
                            str(row.get("service_category", "")).strip(),
                            index + 1,
                        )

                        service_sub_category_obj = get_obj(
                            ServiceSubCategoryLive,
                            "service_sub_category",
                            str(row.get("service_sub_category", "")).strip(),
                            index + 1,
                        )

                        service_department_obj = get_obj(
                            ServiceDepartmentLive,
                            "service_department",
                            str(row.get("service_department", "")).strip(),
                            index + 1,
                        )

                        service_sub_department_obj = get_obj(
                            ServiceSubDepartmentLive,
                            "service_sub_department",
                            str(row.get("service_sub_department", "")).strip(),
                            index + 1,
                        )

                        # If any related obj is missing, skip record
                        if any(
                            [
                                str(row.get("service_category", "")).strip()
                                and not service_category_obj,
                                str(row.get("service_sub_category", "")).strip()
                                and not service_sub_category_obj,
                                str(row.get("service_department", "")).strip()
                                and not service_department_obj,
                                str(row.get("service_sub_department", "")).strip()
                                and not service_sub_department_obj,
                            ]
                        ):
                            continue

                        # ------------------------------
                        #         Prepare defaults
                        # ------------------------------
                        defaults = {
                            "service_name": service_name,
                            "service_category": service_category_obj,
                            "service_sub_category": service_sub_category_obj,
                            "service_department": service_department_obj,
                            "service_sub_department": service_sub_department_obj,
                            "charges": charges,
                            "updated_by": request.user,
                            "branch": request.user.branch,
                        }

                        # ------------------------------
                        #   Create or Update Record
                        # ------------------------------
                        obj, created = ServiceMasterLive.objects.get_or_create(
                            code=code, defaults={"created_by": request.user, **defaults}
                        )

                        if created:
                            created_count += 1
                        else:
                            for k, v in defaults.items():
                                setattr(obj, k, v)
                            obj.save()
                            updated_count += 1

                    except Exception as e:
                        errors.append(f"Row {index+1}: {str(e)}")
                        continue

            # ------------------------------
            #          Final Response
            # ------------------------------
            final_message = "Upload completed successfully"
            if errors:
                final_message = f"Upload completed with {len(errors)} errors"

            return Response(
                {
                    "message": final_message,
                    "created": created_count,
                    "updated": updated_count,
                    "total_errors": len(errors),
                    "errors": errors[:50],  # Show only first 50 errors
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


# class ServiceMasterUploadView(APIView):
#     def post(self, request):
#         try:
#             file = request.FILES.get('file')

#             if not file:
#                 return Response({'error': 'No file uploaded'}, status=status.HTTP_400_BAD_REQUEST)

#             # Read Excel file
#             df = pd.read_excel(file)

#             # Normalize headers
#             df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

#             # Check required columns
#             required_columns = ['code', 'service_name', 'charges']
#             missing = [col for col in required_columns if col not in df.columns]
#             if missing:
#                 return Response({'error': f"Missing columns: {missing}"}, status=status.HTTP_400_BAD_REQUEST)

#             created_count, updated_count = 0, 0
#             errors = []

#             with transaction.atomic():
#                 for index, row in df.iterrows():
#                     try:
#                         code = str(row['code']).strip() if pd.notna(row.get('code')) else ''
#                         service_name = str(row['service_name']).strip() if pd.notna(row.get('service_name')) else ''
#                         if not code:
#                             errors.append(f"Row {index+1}: Code is required")
#                             continue
#                         if not service_name:
#                             errors.append(f"Row {index+1}: Service Name is required")
#                             continue

#                         # Related objects
#                         service_category_obj = None
#                         sc_name = str(row.get('service_category', '')).strip()
#                         if sc_name:
#                             service_category_obj = ServiceCategoryLive.objects.filter(service_category__iexact=sc_name).first()
#                             if not service_category_obj:
#                                 errors.append(f"Row {index+1}: Service Category '{sc_name}' not found")
#                                 continue

#                         service_sub_category_obj = None
#                         ssc_name = str(row.get('service_sub_category', '')).strip()
#                         if ssc_name:
#                             service_sub_category_obj = ServiceSubCategoryLive.objects.filter(service_sub_category__iexact=ssc_name).first()
#                             if not service_sub_category_obj:
#                                 errors.append(f"Row {index+1}: Service Sub Category '{ssc_name}' not found")
#                                 continue

#                         service_department_obj = None
#                         sd_name = str(row.get('service_department', '')).strip()
#                         if sd_name:
#                             service_department_obj = ServiceDepartmentLive.objects.filter(service_department__iexact=sd_name).first()
#                             if not service_department_obj:
#                                 errors.append(f"Row {index+1}: Service Department '{sd_name}' not found")
#                                 continue

#                         service_sub_department_obj = None
#                         ssd_name = str(row.get('service_sub_department', '')).strip()
#                         if ssd_name:
#                             service_sub_department_obj = ServiceSubDepartmentLive.objects.filter(service_sub_department__iexact=ssd_name).first()
#                             if not service_sub_department_obj:
#                                 errors.append(f"Row {index+1}: Service Sub Department '{ssd_name}' not found")
#                                 continue

#                         # Prepare defaults
#                         defaults = {
#                             'service_name': service_name,
#                             'service_category': service_category_obj,
#                             'service_sub_category': service_sub_category_obj,
#                             'service_department': service_department_obj,
#                             'service_sub_department': service_sub_department_obj,
#                             'charges': float(row.get('charges', 0)) if pd.notna(row.get('charges')) else 0,
#                             'updated_by': request.user,
#                             'branch': getattr(request.user, 'branch', None),
#                         }

#                         # Create or update record
#                         obj, created = ServiceMasterLive.objects.get_or_create(
#                             code=code,
#                             defaults={'created_by': request.user, **defaults}
#                         )

#                         if created:
#                             created_count += 1
#                         else:
#                             for key, value in defaults.items():
#                                 setattr(obj, key, value)
#                             obj.save()
#                             updated_count += 1

#                     except Exception as e:
#                         errors.append(f"Row {index+1}: {str(e)}")
#                         continue

#             response_data = {
#                 'message': 'Upload completed successfully',
#                 'created': created_count,
#                 'updated': updated_count,
#                 'total_errors': len(errors),
#                 'errors': errors[:50]
#             }
#             if errors:
#                 response_data['message'] = f"Upload completed with {len(errors)} errors"
#             return Response(response_data, status=status.HTTP_200_OK)

#         except Exception as e:
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


#     def safe_int(self, value):
#         """Safely convert to integer"""
#         try:
#             if pd.isna(value) or value == '' or value is None:
#                 return None
#             return int(float(value))
#         except (ValueError, TypeError):
#             return None

#     def safe_float(self, value, default=0.0):
#         """Safely convert to float"""
#         try:
#             if pd.isna(value) or value == '' or value is None:
#                 return default
#             return float(value)
#         except (ValueError, TypeError):
#             return default

#     def safe_bool(self, value):
#         """Safely convert to boolean"""
#         try:
#             if pd.isna(value) or value == '' or value is None:
#                 return False
#             if isinstance(value, bool):
#                 return value
#             if isinstance(value, (int, float)):
#                 return bool(value)
#             if isinstance(value, str):
#                 value_lower = value.lower().strip()
#                 if value_lower in ['true', 'yes', '1', 'y']:
#                     return True
#                 elif value_lower in ['false', 'no', '0', 'n']:
#                     return False
#             return False
#         except (ValueError, TypeError):
#             return False


class ServiceSubCategoryExportTemplate(APIView):
    def get(self, request):
        file_name = "service_sub_category_template.csv"
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{file_name}"'

        writer = csv.writer(response)
        writer.writerow(["service_category", "service_sub_category", "description"])

        for item in ServiceSubCategoryLive.objects.all():
            writer.writerow(
                [
                    (
                        item.service_category.service_category
                        if item.service_category
                        else ""
                    ),
                    item.service_sub_category,
                    item.description or "",
                ]
            )

        return response


class ServiceDepartmentExportTemplate(APIView):
    def get(self, request):
        file_name = "service_department_template.csv"
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{file_name}"'

        writer = csv.writer(response)
        writer.writerow(["service_department", "description"])

        for item in ServiceDepartmentLive.objects.all():
            writer.writerow([item.service_department, item.description or ""])

        return response


class ServiceSubDepartmentExportTemplate(APIView):
    def get(self, request):
        file_name = "service_sub_department_template.csv"
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{file_name}"'

        writer = csv.writer(response)
        writer.writerow(["service_department", "service_sub_department", "description"])

        for item in ServiceSubDepartmentLive.objects.all():
            writer.writerow(
                [
                    (
                        item.service_department.service_department
                        if item.service_department
                        else ""
                    ),
                    item.service_sub_department,
                    item.description or "",
                ]
            )

        return response


class ServiceMasterExportTemplate(APIView):
    def get(self, request):
        file_name = "service_master_template.csv"
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{file_name}"'

        writer = csv.writer(response)
        writer.writerow(
            [
                "code",
                "service_name",
                "charges",
                "service_category",
                "service_sub_category",
                "service_department",
                "service_sub_department",
            ]
        )

        for item in ServiceMasterLive.objects.all():
            writer.writerow(
                [
                    item.code,
                    item.service_name,
                    item.charges,
                    (
                        item.service_category.service_category
                        if item.service_category
                        else ""
                    ),
                    (
                        item.service_sub_category.service_sub_category
                        if item.service_sub_category
                        else ""
                    ),
                    (
                        item.service_department.service_department
                        if item.service_department
                        else ""
                    ),
                    (
                        item.service_sub_department.service_sub_department
                        if item.service_sub_department
                        else ""
                    ),
                ]
            )

        return response
