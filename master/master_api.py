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
from .models import *
from registration.models import *
from appointment.models import *
from appointment.serializers import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from laboratory.serializers import *
from Bbhimsv2_backend.utils import save_audit


class BasicInfoListCreateView(APIView):
    def get(self, request):
        records = BasicInfo.objects.all()
        serializer = BasicInfoSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BasicInfoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BasicInfoRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return BasicInfo.objects.get(pk=pk)
        except BasicInfo.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = BasicInfoSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = BasicInfoSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# class BedChargeLiveListCreateView(APIView):
#     def get(self, request):
#         records = BedChargeLive.objects.all()
#         serializer = BedChargeLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = BedChargeLiveSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class BedChargeLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return BedChargeLive.objects.get(pk=pk)
#         except BedChargeLive.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = BedChargeLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = BedChargeLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)

# class BillingGroupLiveListCreateView(APIView):
#     def get(self, request):
#         records = BillingGroupLive.objects.all()
#         serializer = BillingGroupLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = BillingGroupLiveSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class BillingGroupLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return BillingGroupLive.objects.get(code=code)
#         except BillingGroupLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = BillingGroupLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = BillingGroupLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, code):
#         records = self.get_object(code)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class BloodMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = BloodMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = BloodMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = BloodMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG – CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="BloodMasterLive",
                object_id=instance.code,
                description=f"Blood Master Created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodMasterLiveRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return BloodMasterLive.objects.get(code=code)
        except BloodMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodMasterLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                instance = serializer.save()

                # 🔥 AUDIT LOG – UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="BloodMasterLive",
                    object_id=code,
                    description=f"Blood Master Updated: {instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:

            name = records.blood_group
            records.delete()

            # 🔥 AUDIT LOG – DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="BloodMasterLive",
                object_id=code,
                description=f"Blood Master Deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class CountryMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = CountryMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = CountryMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("CNT")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = CountryMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="CountryMasterLive",
                object_id=instance.code,
                description=f"Country created: {instance.country_name}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        print("------check-------", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CountryMasterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return CountryMasterLive.objects.get(pk=pk)
        except CountryMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = CountryMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)
        print("request.data", record)
        old_name = record  # before update

        serializer = CountryMasterLiveSerializer(
            record, data=request.data, partial=True
        )
        print("serializer", serializer)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="CountryMasterLive",
                object_id=updated_instance.code,
                description=f"Country updated",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = record
        code = record.code

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="CountryMasterLive",
            object_id=code,
            description=f"Country deleted: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


# class DesignationLiveListCreateView(APIView):
#     def get(self, request):
#         records = DesignationLive.objects.all()
#         serializer = DesignationLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = DesignationLiveSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class DesignationLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return DesignationLive.objects.get(pk=pk)
#         except DesignationLive.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = DesignationLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = DesignationLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class DietTypeMasterLiveListCreateView(APIView):
    def get(self, request):
        records = DietTypeMasterLive.objects.all()
        serializer = DietTypeMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DietTypeMasterLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DietTypeMasterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return DietTypeMasterLive.objects.get(pk=pk)
        except DietTypeMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DietTypeMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DietTypeMasterLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class GenderMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = GenderMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = GenderMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("GEN")

        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = GenderMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="GenderMasterLive",
                object_id=instance.code,
                description=f"Gender created: {instance.gender}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GenderMasterLiveRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return GenderMasterLive.objects.get(code=code)
        except GenderMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = GenderMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        print("========================", code)
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = record.gender  # For audit log

        serializer = GenderMasterLiveSerializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            updated_record = serializer.save()
            updated_record1 = record.gender
            print("updated_record1", updated_record1)
            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="GenderMasterLive",
                object_id=updated_record.code,
                description=f"Gender updated: '{old_name}' → '{record.gender}'",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.gender
        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="GenderMasterLive",
            object_id=code,
            description=f"Gender deleted: {deleted_name.gender}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class GroupMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = GroupMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = GroupMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        serializer = GroupMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GroupMasterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return GroupMasterLive.objects.get(code=code)
        except GroupMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = GroupMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = GroupMasterLiveSerializer(records, data=request.data)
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


class InventoryItemMasterLiveListCreateView(APIView):
    def get(self, request):
        records = InventoryItemMasterLive.objects.all()
        serializer = InventoryItemMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = InventoryItemMasterLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InventoryItemMasterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return InventoryItemMasterLive.objects.get(pk=pk)
        except InventoryItemMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = InventoryItemMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = InventoryItemMasterLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class LifestyleListCreateView(APIView):
    def get(self, request):
        records = Lifestyle.objects.all()
        serializer = LifestyleSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LifestyleSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LifestyleRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return Lifestyle.objects.get(pk=pk)
        except Lifestyle.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LifestyleSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LifestyleSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class LocationMasterLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = LocationMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = LocationMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = LocationMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG - CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="LocationMasterLive",
                object_id=instance.code,
                description=f"Location created: {instance.location_name}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class LocationMasterLiveListCreateView_appoinment(APIView):
    try:
        def get(self, request):
            records = LocationMasterLive.objects.filter(is_deactivate=False, branch=1)
            serializer = LocationMasterLiveSerializer(records, many=True)
            return Response(serializer.data)
    except Exception as e:
        print("Error in LocationMasterLiveListCreateView_appoinment:", str(e))


class LocationMasterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return LocationMasterLive.objects.get(code=code)
        except LocationMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = LocationMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = records.location_name  # For description before update

        serializer = LocationMasterLiveSerializer(
            records, data=request.data, partial=True
        )
        if serializer.is_valid():
            updated_instance = serializer.save()

            #  AUDIT LOG - UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="LocationMasterLive",
                object_id=updated_instance.code,
                description=f"Location updated: '{old_name}' → '{updated_instance.location_name}'",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        print("delete called", request.user, request.user.id)
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        name = records.location_name

        records.delete()

        #  AUDIT LOG - DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="LocationMasterLive",
            object_id=code,
            description=f"Location deleted: {name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


# class MachineNameLiveListCreateView(APIView):
#     def get(self, request):
#         records = MachineNameLive.objects.all()
#         serializer = MachineNameLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = MachineNameLiveSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class MachineNameLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return MachineNameLive.objects.get(pk=pk)
#         except MachineNameLive.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = MachineNameLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = MachineNameLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class MedicalHistoryListCreateView(APIView):
    def get(self, request):
        records = MedicalHistory.objects.all()
        serializer = MedicalHistorySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MedicalHistorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MedicalHistoryRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return MedicalHistory.objects.get(pk=pk)
        except MedicalHistory.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MedicalHistorySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MedicalHistorySerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class OTMasterLiveListCreateView(APIView):
    def get(self, request):
        records = OTMasterLive.objects.all()
        serializer = OTMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = OTMasterLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OTMasterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return OTMasterLive.objects.get(pk=pk)
        except OTMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = OTMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = OTMasterLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class ReproductiveHistoryListCreateView(APIView):
    def get(self, request):
        records = ReproductiveHistory.objects.all()
        serializer = ReproductiveHistorySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ReproductiveHistorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ReproductiveHistoryRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ReproductiveHistory.objects.get(pk=pk)
        except ReproductiveHistory.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ReproductiveHistorySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ReproductiveHistorySerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# class ScheduleMasterLiveListCreateView(APIView):
#     def get(self, request):
#         records = ScheduleMasterLive.objects.all()
#         serializer = ScheduleMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = ScheduleMasterLiveSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class ScheduleMasterLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return ScheduleMasterLive.objects.get(pk=pk)
#         except ScheduleMasterLive.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = ScheduleMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = ScheduleMasterLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)

# class ScreeningListCreateView(APIView):
#     def get(self, request):
#         records = Screening.objects.all()
#         serializer = ScreeningSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = ScreeningSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class ScreeningRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return Screening.objects.get(pk=pk)
#         except Screening.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = ScreeningSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = ScreeningSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class ScreeningSymptomListCreateView(APIView):
    def get(self, request):
        records = ScreeningSymptom.objects.all()
        serializer = ScreeningSymptomSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ScreeningSymptomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ScreeningSymptomRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ScreeningSymptom.objects.get(pk=pk)
        except ScreeningSymptom.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ScreeningSymptomSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ScreeningSymptomSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class SocialFactorsListCreateView(APIView):
    def get(self, request):
        records = SocialFactors.objects.all()
        serializer = SocialFactorsSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SocialFactorsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SocialFactorsRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return SocialFactors.objects.get(pk=pk)
        except SocialFactors.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = SocialFactorsSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = SocialFactorsSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class SymptomListCreateView(APIView):
    def get(self, request):
        records = Symptom.objects.all()
        serializer = SymptomSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SymptomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SymptomRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return Symptom.objects.get(pk=pk)
        except Symptom.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = SymptomSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = SymptomSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# class TariffMasterLiveListCreateView(APIView):
#     def get(self, request):
#         records = TariffMasterLive.objects.all()
#         serializer = TariffMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = TariffMasterLiveSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class TariffMasterLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return TariffMasterLive.objects.get(pk=pk)
#         except TariffMasterLive.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = TariffMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = TariffMasterLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class TitleMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = TitleMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = TitleMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = TitleMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            #  AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="TitleMasterLive",
                object_id=instance.pk,
                description=f"Title created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TitleMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return TitleMasterLive.objects.get(pk=pk)
        except TitleMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = TitleMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = TitleMasterLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                instance = serializer.save()

                # ⭐ AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="TitleMasterLive",
                    object_id=pk,
                    description=f"Title updated: {instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            name = records
            records.delete()

            # ⭐ AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="TitleMasterLive",
                object_id=pk,
                description=f"Title deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


# ========================================================


class WomenHealthScreeningListCreateView(APIView):
    def get(self, request):
        records = WomenHealthScreening.objects.all()
        serializer = WomenHealthScreeningSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = WomenHealthScreeningSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WomenHealthScreeningRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return WomenHealthScreening.objects.get(pk=pk)
        except WomenHealthScreening.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = WomenHealthScreeningSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = WomenHealthScreeningSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class ANCVisitListCreateView(APIView):
    def get(self, request):
        records = ANCVisit.objects.all()
        serializer = ANCVisitSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ANCVisitSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ANCVisitRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ANCVisit.objects.get(pk=pk)
        except ANCVisit.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ANCVisitSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ANCVisitSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class DangerSignListCreateView(APIView):
    def get(self, request):
        records = DangerSign.objects.all()
        serializer = DangerSignSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DangerSignSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DangerSignRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return DangerSign.objects.get(pk=pk)
        except DangerSign.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DangerSignSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DangerSignSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# class LabTestListCreateView(APIView):
#     def get(self, request):
#         records = LabTest.objects.all()
#         serializer = LabTestSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = LabTestSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class LabTestRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return LabTest.objects.get(pk=pk)
#         except LabTest.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = LabTestSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = LabTestSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class EducationTopicListCreateView(APIView):
    def get(self, request):
        records = EducationTopic.objects.all()
        serializer = EducationTopicSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = EducationTopicSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EducationTopicRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EducationTopic.objects.get(pk=pk)
        except EducationTopic.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EducationTopicSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EducationTopicSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# # In your Django view

# def order_tests(request):
#     if request.method == 'POST':
#         patient_id = request.POST.get('patient_id')
#         tests = request.POST.getlist('tests[]')
#         priority = request.POST.get('priority')
#         # ... other fields

#         try:
#             # patient = PatientsRegistrationsAllInOneLive.objects.get(id=patient_id)
#             # Create test orders for this patient
#             for test_name in tests:
#                 LabTestOrderLive.objects.create(
#                     patient=patient,
#                     test_name=test_name,
#                     priority=priority,
#                     # ... other fields
#                 )

#             messages.success(request, f'Successfully ordered {len(tests)} tests for {patient.get_full_name()}')
#             return redirect('lab_results_page')

#         except Patient.DoesNotExist:
#             messages.error(request, 'Patient not found')
#             return redirect('lab_results_page')


# # views.py
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework.permissions import IsAuthenticated
# from .models import LabTestOrderLive
# from .serializers import LabTestOrderLiveSerializer

# chandru

# def get_or_create_service(branch, service_name, amount, user):
#     """
#     Check if service already exists in ServiceChargeMasterLive
#     by service_service name. If not, create a new one.
#     """
#     # First check ServiceMasterLive (main service name table)
#     service_master, _ = ServiceMasterLive.objects.get_or_create(
#         service_name=service_name,
#         defaults={
#             "code": generate_random_id("SM"),
#             "created_by": user
#         }
#     )

#     # Now check ServiceChargeMasterLive
#     service_charge = ServiceChargeMasterLive.objects.filter(
#         branch_id=branch,
#         service_service=service_master,
#         inactive=False,
#         ipd_opd="OPD"
#     ).last()

#     if not service_charge:
#         service_charge = ServiceChargeMasterLive.objects.create(
#             code=generate_random_id("SCM"),
#             branch_id=branch,
#             service_service=service_master,
#             service_charge=amount,
#             applicable_date=timezone.now().date(),
#             ipd_opd="OPD",
#             desc=service_name,
#             created_by=user
#         )
#     return service_charge


class LabTestOrderLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    print("------sai-----")

    def get(self, request):
        orders = LabTestOrderLive.objects.filter(is_deactivate=False)
        print("orderspppppppp", orders)
        serializer = LabTestOrderLiveSerializer(orders, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("the data for lab is ", data)
        data["code"] = generate_random_id("ABC")

        data["branch"] = request.user.branch.id if request.user.branch else None
        data["created_by"] = request.user.id
        print("the data for lab is ", data)
        visit_id = request.data.get("patient")
        print("=patient_id==", visit_id)
        visit = PatientVisitMainsLive.objects.get(code=visit_id)
        print("the visit data is", visit)
        patients_id = visit.uhid
        print("the patient id is ", patients_id)
        test_ids = data.get("test", [])
        print("the test is ", test_ids)
        for test_id in test_ids:
            try:
                # --- Fetch test details ---
                test_obj = TestCreate.objects.get(id=test_id)
                print("Fetched test:", test_obj.name, test_obj.price)
                print("the user value is", request.user)
                print("the next value is", data["branch"])

                service_name = test_obj.name
                amount = test_obj.price
                branch = data["branch"]
                user = request.user

                # --- Step 1: Check if ServiceMaster exists ---
                service_master = ServiceMasterLive.objects.filter(
                    service_name=service_name
                ).last()

                if not service_master:
                    service_master = ServiceMasterLive.objects.create(
                        code=generate_random_id("SM"),
                        service_name=service_name,
                        service_category=None,
                        service_sub_category=None,
                        service_department=None,
                        service_sub_department=None,
                        service_title=service_name,
                        service_short_name=service_name[:10],
                        ipd=False,
                        opd=True,
                        nursing_charges=False,
                        consent=False,
                        inactive=False,
                        unit=1,
                        due_not_allowed=False,
                        is_procedure=False,
                        editable_serv_charge=True,
                        tally_ledger=False,
                        preventing_health_check_up=False,
                        discount=False,
                        outsource=False,
                        emergency=False,
                        created_by=user,
                    )
                doctor_obj = DoctorTableLive.objects.get(user_id=request.user.id)

                pending_data = {
                    "code": generate_random_id("ABC"),
                    # 'branch': request.user.branch.id if request.user.branch else None,
                    "ptid": patients_id.uhid,  # Using patient's UHID as ptid
                    "uhid": patients_id.pk,
                    # 'select_test': lab_test_order.pk,
                    "visit_id": visit_id,
                    "doctor_name": doctor_obj.pk if doctor_obj else None,
                    "investigation_status": "waiting",
                    "service_name": service_master.pk,
                    "created_by_id": request.user.id,
                }
                print("pending_datafslkajsak", pending_data)
                pending_serializer = LabPendingInvestigationLiveAPISerializer(
                    data=pending_data
                )
                if pending_serializer.is_valid():
                    pending_serializer.save()
                # --- Step 2: Check if ServiceCharge exists for this branch ---
                service_charge = ServiceChargeMasterLive.objects.filter(
                    branch_id=branch,
                    service_service=service_master,
                    ipd_opd="OPD",
                    inactive=False,
                ).last()

                if not service_charge:
                    # Create new ServiceCharge if not found
                    service_charge = ServiceChargeMasterLive.objects.create(
                        code=generate_random_id("SCM"),
                        branch_id=branch,
                        service_service=service_master,
                        service_charge=amount,
                        applicable_date=timezone.now().date(),
                        ipd_opd="OPD",
                        desc=service_name,
                        location=LocationMasterLive.objects.filter(
                            branch=branch
                        ).first(),
                        created_by=user,
                    )
                else:
                    # --- Step 3: Update price if different ---
                    if service_charge.service_charge != amount:
                        service_charge.service_charge = amount
                        service_charge.save(update_fields=["service_charge"])

                billing = OpdBillingMainLive.objects.filter(visit_no=visit_id).last()
                if not billing:
                    raise Exception(f"No billing main found for visit {visit_id}")

                # ✅ Check if this service already exists in sub-bill
                billing_sub = OpdBillingSubLive.objects.filter(
                    bill_no=billing, service_name=service_charge, service_charge=amount
                ).last()

                if billing_sub:
                    print("ℹ️ Existing billing entry found:", billing_sub.code)
                else:
                    # Create a new sub-bill if not found
                    billing_sub = OpdBillingSubLive.objects.create(
                        code=generate_random_id("OBS"),
                        branch_id=branch,
                        bill_no=billing,  # FK to main bill
                        service_name=service_charge,
                        service_charge=amount,
                        quantity=1,
                        discount=0.0,
                        payable_amount=amount,
                        net_amount=amount,
                        paid_amount=0.0,
                        outstanding_amount=amount,
                        order_id=None,
                        requisition_id=None,
                        created_by=user,
                    )
                    print("✅ New billing entry created:", billing_sub.code)
                totals = OpdBillingSubLive.objects.filter(bill_no=billing).aggregate(
                    total_service=models.Sum("service_charge"),
                    total_discount=models.Sum("discount"),
                    total_net=models.Sum("net_amount"),
                )

                billing.service_charge = totals["total_service"] or 0
                billing.discount = totals["total_discount"] or 0
                billing.net_amount = totals["total_net"] or 0
                billing.outstanding_amount = billing.net_amount
                billing.payable_amount = billing.net_amount
                billing.quantity = OpdBillingSubLive.objects.filter(
                    bill_no=billing
                ).count()
                billing.save()

                print("🔄 Billing main updated:", billing.code)
                print(
                    "Service created/linked:",
                    service_charge.service_service.service_name,
                )
                print("Billing entry created:", billing_sub.code)

            except TestCreate.DoesNotExist:
                print("Test not found:", test_id)

        print("the over all coming data is ", data)
        # patient = PatientsRegistrationsAllInOneLive.objects.get(code=patient_id)

        print("the visit id is ", visit_id)
        print("the patient id is ", patients_id)
        patient = PatientsRegistrationsAllInOneLive.objects.get(uhid=patients_id)

        print("patientoooooo", patient)
        if patient is None:
            return Response(
                {"error": "Patient not found"}, status=status.HTTP_400_BAD_REQUEST
            )

        doctor_obj = DoctorTableLive.objects.get(user_id=request.user.id)
        print("doctor_objooooo", doctor_obj)
        if doctor_obj is None:
            return Response(
                {"error": "Doctor not found"}, status=status.HTTP_400_BAD_REQUEST
            )

        serializer = LabTestOrderLiveSerializer(data=data)
        if serializer.is_valid():
            lab_test_order = serializer.save()

            # Now create LabPendingInvestigationLive record
            pending_data = {
                "code": generate_random_id("ABC"),
                # 'branch': request.user.branch.id if request.user.branch else None,
                "ptid": patient.uhid,  # Using patient's UHID as ptid
                "uhid": patient.pk,
                "select_test": lab_test_order.pk,
                "doctor_name": doctor_obj.pk if doctor_obj else None,
                "investigation_status": "waiting",
                "created_by_id": request.user.id,
            }
            print("pending_datafslkajsak", pending_data)
            pending_serializer = LabPendingInvestigationLiveAPISerializer(
                data=pending_data
            )
            if pending_serializer.is_valid():
                pending_serializer.save()
                return Response(
                    {
                        "lab_test_order": serializer.data,
                        "pending_investigation": pending_serializer.data,
                    },
                    status=status.HTTP_201_CREATED,
                )
            else:
                # If pending investigation fails, delete the created lab test order
                lab_test_order.delete()
                print("===error==", pending_serializer.errors)
                return Response(
                    pending_serializer.errors, status=status.HTTP_400_BAD_REQUEST
                )
        print("===error==", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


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

#         patient_id=PatientsRegistrationsAllInOneLive.objects.filter(patient_id=request.user.id).last()
#         data['uhid']=patient_id.pk

#         lab_pending=LabPendingInvestigationLive.objects.filter()

#         serializer = LabTestOrderLiveSerializer(data=data)
#         print('serializerppppppp',serializer)
#         if serializer.is_valid():
#             a=serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         print("serializer.errorsoooo",serializer.errors)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LabTestOrderLiveDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return LabTestOrderLive.objects.get(code=code, is_deactivate=False)
        except LabTestOrderLive.DoesNotExist:
            return None

    def get(self, request, code):
        order = self.get_object(code)
        if not order:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = LabTestOrderLiveSerializer(order)
        return Response(serializer.data)

    def put(self, request, code):
        order = self.get_object(code)
        if not order:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = LabTestOrderLiveSerializer(order, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updated_by=request.user)
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        order = self.get_object(code)
        if not order:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        order.is_deactivate = True
        order.save(update_fields=["is_deactivate", "updated_by"])
        return Response(
            {"detail": "Deactivated successfully."}, status=status.HTTP_204_NO_CONTENT
        )


# #===========Slot Booking API================
# #ChatGPT
# from rest_framework import viewsets, status
# from rest_framework.response import Response
# from datetime import datetime, timedelta

# class DoctorScheduleViewSet(APIView):
#     permission_classes = [IsAuthenticated]
#     queryset = DoctorScheduleTimeTableLive.objects.all()
#     serializer_class = DoctorScheduleSerializer

#     def post(self, request, *args, **kwargs):
#         """
#         Create a schedule + generate slots automatically
#         """
#         data = request.data
#         print('===data==',data)
#         print('===request.user.id',request.user.id)
#         doctor=DoctorTableLive.objects.get(user_id=request.user.id)
#         if not doctor:
#             doctor_id = None
#         else:
#             doctor_id=doctor.pk
#         try:
#             schedule = DoctorScheduleTimeTableLive.objects.create(
#                 code=generate_random_id('DC'),
#                 branch_id=request.user.branch.id,
#                 select_doctor_id=doctor_id,
#                 doctor_schedule_day=data["doctor_schedule_day"],
#                 doctor_schedule_date=data.get("doctor_schedule_date"),
#                 doctor_schedule_start_time=data["doctor_schedule_start_time"],
#                 doctor_schedule_end_time=data["doctor_schedule_end_time"],
#                 average_consulting_time=data["average_consulting_time"],
#                 consultation_type=data["consultation_type"],
#                 created_by_id=request.user.id
#             )

#             print('===schedule==',schedule)
#             # Convert times
#             start = datetime.strptime(data["doctor_schedule_start_time"], "%H:%M")
#             end = datetime.strptime(data["doctor_schedule_end_time"], "%H:%M")
#             consult_time = datetime.strptime(data["average_consulting_time"], "%H:%M:%S")
#             consult_minutes = consult_time.hour * 60 + consult_time.minute

#             # Breaks optional
#             breaks = data.get("breaks", [])

#             current = start
#             token_number = 1
#             while current < end:
#                 _start = current
#                 slot_end = current + timedelta(minutes=consult_minutes)
#                 if slot_end > end:
#                     break

#                 is_break = False
#                 include_break_time = False
#                 break_start_time = None
#                 break_end_time = None

#                 for b in breaks:
#                     b_start = datetime.strptime(b["start"], "%H:%M")
#                     b_end = datetime.strptime(b["end"], "%H:%M")
#                     if b_start <= slot_start < b_end:
#                         is_break = True
#                         include_break_time = True
#                         break_start_time = b_start.time()
#                         break_end_time = b_end.time()

#                 DoctorSlotTableLive.objects.create(
#                     code=generate_random_id('SL'),
#                     doctor=schedule,
#                     slot_start_time=slot_start.time(),
#                     slot_end_time=slot_end.time(),
#                     token_number=token_number,
#                     is_break=is_break,
#                     include_break_time=include_break_time,
#                     break_start_time=break_start_time,
#                     break_end_time=break_end_time,
#                     created_by_id=request.user.id
#                 )

#                 token_number += 1
#                 current = slot_end


#             serializer = DoctorScheduleSerializer(schedule)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)

#         except Exception as e:
#             print('==errror',e)
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# # @api_view(["GET"])
# # def doctor_slots(request):
# class DoctorSlotSet(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self,request,date):
#         # doctor_id = request.GET.get("doctor_id")
#         doctor_id=DoctorTableLive.objects.get(user_id=request.user.id)
#         print('===doctor_id==',doctor_id)
#         print('===date==',date)
#         if not doctor_id or not date:
#             return Response({"error": "doctor_id and date required"}, status=400)


#         try:
#             schedule = DoctorScheduleTimeTableLive.objects.filter(select_doctor_id=doctor_id.pk, doctor_schedule_date=date).last()
#         except DoctorScheduleTimeTableLive.DoesNotExist:
#             return Response([])


#         slots = DoctorSlotTableLive.objects.filter(doctor=schedule).order_by("slot_start_time")
#         data = [
#             {
#                 "code": slot.pk,
#                 "slot_start_time": slot.slot_start_time.strftime("%H:%M"),
#                 "slot_end_time": slot.slot_end_time.strftime("%H:%M"),
#                 "token_number": slot.token_number,
#                 "is_booked": slot.is_booked
#             }
#             for slot in slots
#         ]
#         return Response(data)


#         try:
#             schedule = DoctorScheduleTimeTableLive.objects.filter(select_doctor_id=doctor_id, doctor_schedule_date=date,consultation_type=consultation_type).last()
#         except DoctorScheduleTimeTableLive.DoesNotExist:
#             return Response([])


# class DoctorUnbookedSlotSet(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self,request,doctor_id,date,consultation_type):
#         # doctor_id = request.GET.get("doctor_id")
#         # doctor_id=DoctorTableLive.objects.get(code=doctor_id)
#         if not doctor_id or not date:
#             return Response({"error": "doctor_id and date required"}, status=400)

#         try:
#             schedule = DoctorScheduleTimeTableLive.objects.filter(select_doctor_id=doctor_id, doctor_schedule_date=date,consultation_type=consultation_type).last()
#         except DoctorScheduleTimeTableLive.DoesNotExist:
#             return Response([])

#         slots = DoctorSlotTableLive.objects.filter(doctor=schedule,is_booked=False).order_by("slot_start_time")
#         data = [
#             {
#                 "code": slot.pk,
#                 "slot_start_time": slot.slot_start_time.strftime("%H:%M"),
#                 "slot_end_time": slot.slot_end_time.strftime("%H:%M"),
#                 "token_number": slot.token_number,
#                 "is_booked": slot.is_booked
#             }
#             for slot in slots
#         ]
#         return Response(data)


class LabTestResultView(APIView):
    permission_classes = [IsAuthenticated]

    # this is main get api

    # def get(self, request):

    #     order = request.GET.get('order')  # get from query params
    #     if not order:
    #         return Response({"error": "order parameter is required"}, status=400)

    #     records = LabPendingInvestigationLive.objects.filter(investigation_status='completed')
    #     final=[]
    #     for record in records:
    #         print('recordssssss',record)
    #         try:
    #             lab_test_result = LabTestResultLiveVersion.objects.filter(lab_testorder_new__code=order).last()
    #             print('lab_test_result',lab_test_result)
    #             final.append({
    #             "order_code": order,
    #             "doctor": str(record.doctor_name) if record.doctor_name else None,
    #             "tests": str(lab_test_result) if lab_test_result else None
    #         })
    #         except LabTestResultLiveVersion.DoesNotExist:
    #             print('No lab test result found for this record')
    #     print('Filtered Records:', final)
    #     serializer = LabPendingInvestigationtestLiveSerializer(final, many=True)
    #     return Response(serializer.data)

    def get(self, request):

        records = LabPendingInvestigationLive.objects.filter(
            investigation_status="completed"
        )
        final = []
        for record in records:
            print("recordssssss", record.select_test)
            try:
                lab_test_result = LabTestResultLiveVersion.objects.filter(
                    lab_testorder_new=record.select_test
                ).last()
                print("lab_test_result", lab_test_result)
                final.append(
                    {
                        # "order_code": order,
                        "doctor": (
                            str(record.doctor_name.doctor_name)
                            if record.doctor_name
                            else None
                        ),
                        "patient": str(record.uhid.first_name) if record.uhid else None,
                        "tests": (
                            LabTestResultLiveVersionSerializer(lab_test_result).data
                            if lab_test_result
                            else None
                        ),
                    }
                )
            except LabTestResultLiveVersion.DoesNotExist:
                print("No lab test result found for this record")
        print("Filtered Records:", final)
        # serializer = LabPendingInvestigationtestLiveSerializer(final, many=True)
        return Response(final)

    def post(self, request):
        print("requeeeeee", type(request.data))
        print("requeeeeee", request.data)
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        order_id = request.data.get("lab_testorder_new_id")
        data["lab_testorder_new"] = order_id
        print("datadfdsfdshjh", data)
        # data['lab_testorder_new_id'] = order_id

        pending_order_id = request.data.get("pending_order_id")
        print("datadfdsfds", pending_order_id)
        # only  house wiibe
        serializer = LabTestResultLiveVersionSerializer(data=data)

        # print('datafdfsfsa',data)
        if serializer.is_valid():
            serializer.save()
            if pending_order_id is not None:
                print("order_idfjdskflksad", order_id)
                try:
                    #  PLEASE CHECK BELOW CODE
                    lab_order_instance = LabPendingInvestigationLive.objects.get(
                        code=pending_order_id
                    )
                    print("lab_order_instancendfnma", lab_order_instance)
                    # pending_investication=lab_order_instance.lab_testorder_one
                    if lab_order_instance is not None:
                        lab_order_instance.investigation_status = "completed"
                        lab_order_instance.save()
                        print("lab_order_instancedsakjfdsahj", lab_order_instance)

                except LabPendingInvestigationLive.DoesNotExist:
                    return Response(
                        {"error": "Lab order not found"}, status=status.HTTP_201_CREATED
                    )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("POST errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, lab_order_code):
        try:
            lab_order_instance = LabPendingInvestigationLive.objects.get(
                code=lab_order_code
            )
            lab_result_instance = LabTestResultLiveVersion.objects.get(
                lab_order=lab_order_instance
            )
        except LabPendingInvestigationLive.DoesNotExist:
            return Response(
                {"error": "Lab order not found"}, status=status.HTTP_404_NOT_FOUND
            )
        except LabTestResultversion_two.DoesNotExist:
            return Response(
                {"error": "Lab test result not found"}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = LabTestResultLiveVersionSerializer(
            lab_result_instance, data=request.data, partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        print("PUT errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from registration.api_serializers import *


class MedicalInformationListCreateView(APIView):
    def get(self, request):
        records = MedicalInformation.objects.all()
        serializer = MedicalInformationSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MedicalInformationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(
                created_by=request.user if request.user.is_authenticated else None
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MedicalInformationRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return MedicalInformation.objects.get(pk=pk)
        except MedicalInformation.DoesNotExist:
            return None

    # Retrieve a single record
    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = MedicalInformationSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    # Update a record
    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = MedicalInformationSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save(
                    updated_by=request.user if request.user.is_authenticated else None
                )
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    # Delete a record
    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# ----- STATE MASTER -----
class StateMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = StateMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = StateMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id if request.user.branch else None
        data["created_by"] = request.user.id
        serializer = StateMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("serializer.datkkkllll", serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("serializer.klajkae", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StateMasterLiveListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        try:
            records = StateMasterLive.objects.filter(country_id=code)
            serializer = StateMasterLiveSerializer(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            print("🚨 Error fetching states:", str(e))
            return Response(
                {"error": "Something went wrong while fetching states"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class CityMasterLiveListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        try:
            records = DistrictMasterLive.objects.filter(state_id=code)
            serializer = DistrictMasterLiveSerializer(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            print("🚨 Error fetching states:", str(e))
            return Response(
                {"error": "Something went wrong while fetching states"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class wardcategoryLiveListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        branch = request.user.branch
        try:
            print("the get is coming ", code)
            records = AdmissionWardCateLive.objects.filter(
                ward_type=code, is_deactivate=False, branch=branch
            )
            print("-----------1", records)
            serializer = AdmissionWardCateLiveSerializer(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            print("🚨 Error fetching states:", str(e))
            return Response(
                {"error": "Something went wrong while fetching states"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class BedMasterLiveListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        try:
            records = BedMasterLive.objects.filter(ward_category_id=code)
            serializer = BedMasterLiveSerializer(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            print("🚨 Error fetching states:", str(e))
            return Response(
                {"error": "Something went wrong while fetching states"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class StateMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return StateMasterLive.objects.get(code=code)
        except StateMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = StateMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = StateMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# ----- CITY MASTER -----
class CityMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = CityMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = CityMasterLiveViewSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("CITY")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = CityMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG - CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="CityMasterLive",
                object_id=instance,
                description=f"City created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CityMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return CityMasterLive.objects.get(code=code)
        except CityMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = CityMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.city  # for audit message

            serializer = CityMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG - UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="CityMasterLive",
                    object_id=code,
                    description=f"City updated: {old_name} → {record.city}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.city
            record.delete()

            # 🔥 AUDIT LOG - DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="CityMasterLive",
                object_id=code,
                description=f"City deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import RelationMasterLive
from .serializers import RelationMasterLiveSerializer


class RelationMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = RelationMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = RelationMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id if request.user.branch else None

        serializer = RelationMasterLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="RelationMasterLive",
                object_id=instance.code,
                description=f"Relation created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RelationMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return RelationMasterLive.objects.get(code=code)
        except RelationMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = RelationMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.relation_name

            serializer = RelationMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="RelationMasterLive",
                    object_id=code,
                    description=f"Relation updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.relation_name
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="RelationMasterLive",
                object_id=code,
                description=f"Relation deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class GenericMedicineListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = GenericMedicine.objects.all()
        serializer = GenericMedicineSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("GMED")  # auto code
        data["created_by"] = request.user.id
        serializer = GenericMedicineSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GenericMedicineRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return GenericMedicine.objects.get(pk=code)
        except GenericMedicine.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = GenericMedicineSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = GenericMedicineSerializer(
                record, data=request.data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# ---------------------- PrescriptionMedication ----------------------
# class PrescriptionMedicationListCreateView(APIView):
#     def get(self, request):
#         records = PrescriptionMedication.objects.all()
#         serializer = PrescriptionMedicationSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data = request.data
#         print('=data=',data)
#         # data['code'] = generate_random_id('PMED')   # auto code
#         # data['created_by'] = request.user.id
#         # print('=data=',data)

#         data_record=data.get('medications')
#         print('=data_record==',data_record)

#         doctor_obj = DoctorTableLive.objects.filter(user=request.user, is_deactivate=False).first()
#         print("doctor_objuuuuuu",doctor_obj)
#         if not doctor_obj:
#             return Response(
#                 {"error": "Doctor profile not found for this user"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         record={}
#         for data in data_record:
#             record['code'] = generate_random_id('PMED')
#             record['uhid']=data.get('patient_id')
#             record['doctor']=doctor_obj.code,
#             record['medication']=data.get('name')
#             record['dosage']=data.get('dosage')
#             record['frequency']=data.get('frequency')
#             record['duration']=data.get('duration')
#             record['food_relations']=data.get('food_relations')
#             record['instructions']=data.get('instructions')
#             serializer = PrescriptionMedicationSerializer(data=record)
#             if serializer.is_valid():
#                 serializer.save()

#             def get_or_create_service(service_name, amount):
#                 print(f"Getting or creating service: {service_name} Amount: {amount}")
#                 service_master, created = ServiceMasterLive.objects.get_or_create(
#                     service_title=service_name,
#                     # defaults={
#                     #     "code": generate_random_id("SM"),
#                     #     "branch_id": branch,
#                     #     "charges": amount,
#                     #     "opd": True,
#                     #     "ipd": False,
#                     #     "is_procedure": False,
#                     # }
#                     defaults={ "code": generate_random_id("SM"),
#                             #   "branch_id": branch,
#                               "charges": amount,
#                               "service_category": None,
#            "service_sub_category": None,
#              "service_department": None,
#              "service_sub_department": None,
#                "service_title": service_name,
#                "service_short_name": service_name[:10],
#                "ipd": False, "opd": True,
#                "nursing_charges": False,
#                "consent": False, "inactive": False,
#                "unit": 1, "due_not_allowed": False,
#                "is_procedure": False, "editable_serv_charge": True,
#                  "tally_ledger": False, "preventing_health_check_up": False,
#                    "discount": False, "outsource": False, "emergency": False, }
#                 )

#         return Response(serializer.data, status=status.HTTP_201_CREATED)
#         # return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


from django.db.models import Sum
from django.db import transaction

# class PrescriptionMedicationListCreateView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         records = PrescriptionMedication.objects.all()
#         serializer = PrescriptionMedicationSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         try:
#             with transaction.atomic():  # Use transaction to ensure data consistency
#                 data = request.data
#                 print("=data=", data)
#                 patient_id = data.get("patient_id")
#                 data_record = data.get("medications", [])
#                 print("=data_record=", data_record)
#                 uhid = data.get('patient_id')
#                 saved_records = []

#                 # ✅ Doctor from logged in user
#                 doctor_obj = DoctorTableLive.objects.filter(user=request.user, is_deactivate=False).first()
#                 print("doctor_obj11",doctor_obj)
#                 if not doctor_obj:
#                     return Response(
#                         {"error": "Doctor profile not found for this user"},
#                         status=status.HTTP_400_BAD_REQUEST,
#                     )

#                 # ✅ Visit linked to patient
#                 visit = PatientVisitMainsLive.objects.filter(code=patient_id, is_deactivate=False).last()
#                 print("visit77777",visit)
#                 if not visit:
#                     return Response({"error": "No visit found for this patient"}, status=400)

#                 # ✅ Existing bill for this visit
#                 bill = OpdBillingMainLive.objects.filter(visit_no=visit, is_deactivate=False).last()
#                 print("billde",bill)
#                 if not bill:
#                     return Response({"error": "No bill found for this visit"}, status=400)

#                 # ✅ Process each medication
#                 for med in data_record:
#                     print("medddddddd",med)
#                     print("Processing medication:", med)

#                     # ✅ Get medicine object
#                     medicine_obj = GenericMedicine.objects.filter(id=med.get("name")).first()
#                     print("medicine ",medicine_obj)
#                     if not medicine_obj:
#                         continue

#                     medicine_amount = medicine_obj.price if medicine_obj.price else 0
#                     print("==medicine_amount==",medicine_amount)
#                     service_name = medicine_obj.Medicine_name
#                     print("--service_name--",service_name)
#                     amount = medicine_amount
#                     print("==amount==",amount)
#                     branch = request.user.branch
#                     user = request.user

#                     # ✅ Create or get ServiceMaster
#                     service_master = ServiceMasterLive.objects.filter(
#                         service_title=service_name
#                     ).last()
#                     print("777service_master88", service_master.code if service_master else None)

#                     if not service_master:
#                         service_master = ServiceMasterLive.objects.create(
#                             code=generate_random_id("SM"),
#                             service_title=service_name,
#                             branch=branch,
#                             charges=amount,
#                             service_category=None,
#                             service_sub_category=None,
#                             service_department=None,
#                             service_sub_department=None,
#                             service_short_name=service_name[:10],
#                             ipd=False,
#                             opd=True,
#                             nursing_charges=False,
#                             consent=False,
#                             inactive=False,
#                             unit=1,
#                             due_not_allowed=False,
#                             is_procedure=False,
#                             editable_serv_charge=True,
#                             tally_ledger=False,
#                             preventing_health_check_up=False,
#                             discount=False,
#                             outsource=False,
#                             emergency=False,
#                             created_by=user,
#                         )
#                         print("Created new service:", service_master.code)
#                     else:
#                         print("Found existing service:", service_master.code)

#                     # ✅ Create or get ServiceChargeMaster
#                     service_charge_master = ServiceChargeMasterLive.objects.filter(
#                         service_service=service_master,
#                         branch=branch
#                     ).first()
#                     print("service_charge_masterlll",service_charge_master)

#                     if not service_charge_master:
#                         service_charge_master = ServiceChargeMasterLive.objects.create(
#                             code=generate_random_id("SCM"),
#                             branch=branch,
#                             service_service=service_master,
#                             service_charge=amount,
#                             applicable_date=timezone.now().date(),
#                             ipd_opd='OPD',
#                             inactive=False,
#                             created_by=user,
#                         )
#                         print("Created new service charge master:", service_charge_master.code)
#                     else:
#                         print("Found existing service charge master:", service_charge_master.code)

#                     # ✅ Create PrescriptionMedication record
#                     presc_record = {
#                         "code": generate_random_id("PMED"),
#                         "uhid": uhid,
#                         "doctor": doctor_obj.code,
#                         "medication": med.get("name"),
#                         "dosage": med.get("dosage"),
#                         "frequency": med.get("frequency"),
#                         "duration": med.get("duration"),
#                         "food_relations": med.get("food_relations"),
#                         "instructions": med.get("instructions"),
#                         "created_by": user.id,
#                     }
#                     print("kkkkk")

#                     presc_serializer = PrescriptionMedicationSerializer(data=presc_record)
#                     if presc_serializer.is_valid():
#                         presc_instance = presc_serializer.save()
#                         saved_records.append(presc_serializer.data)
#                         print("Prescription saved successfully")
#                     else:
#                         print("PrescriptionMedicationSerializer error:", presc_serializer.errors)
#                         return Response(presc_serializer.errors, status=400)

#                     # ✅ Create OpdBillingSubLive record
#                     try:
#                         sub_bill = OpdBillingSubLive.objects.create(
#                             code=generate_random_id("BS"),
#                             branch=branch,  # Pass branch instance, not ID
#                             bill_no=bill,   # Pass bill instance, not code
#                             service_name=service_charge_master,  # Pass ServiceChargeMasterLive instance
#                             service_charge=amount,
#                             quantity=1,
#                             discount=0,
#                             payable_amount=amount,
#                             net_amount=amount,
#                             paid_amount=0,
#                             outstanding_amount=amount,
#                             created_by=user,
#                         )
#                         print("Sub bill created successfully:", sub_bill.code)
#                     except Exception as e:
#                         print("Error creating sub bill:", str(e))
#                         raise e

#                 # ✅ Update main bill totals
#                 totals = OpdBillingSubLive.objects.filter(bill_no=bill).aggregate(
#                     total_service=Sum("service_charge"),
#                     total_discount=Sum("discount"),
#                     total_net=Sum("net_amount"),
#                 )

#                 bill.service_charge = totals["total_service"] or 0
#                 bill.discount = totals["total_discount"] or 0
#                 bill.net_amount = totals["total_net"] or 0
#                 bill.outstanding_amount = bill.net_amount - (bill.paid_amount or 0)
#                 bill.payable_amount = bill.net_amount
#                 bill.quantity = OpdBillingSubLive.objects.filter(bill_no=bill).count()
#                 bill.save()

#                 print("🔄 Billing main updated:", bill.code)

#                 return Response(
#                     {
#                         "message": "Prescriptions and billing updated successfully",
#                         "data": saved_records
#                     },
#                     status=201,
#                 )

#         except Exception as e:
#             import traceback
#             print("===== ERROR =====")
#             print(traceback.format_exc())
#             return Response({"error": str(e)}, status=500)


# workinggg


from django.db.models import Sum


class PrescriptionMedicationListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PrescriptionMedication.objects.all()
        serializer = PrescriptionMedicationSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        try:
            data = request.data
            print("=data=", data)
            patient_id = data.get("patient_id")
            data_record = data.get("medications")
            print("=data_record=", data_record)
            uhid = data.get("patient_id")
            saved_records = []

            # ✅ Doctor from logged in user
            doctor_obj = DoctorTableLive.objects.filter(
                user=request.user, is_deactivate=False
            ).first()
            if not doctor_obj:
                return Response(
                    {"error": "Doctor profile not found for this user"},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            print("----000009999999888", doctor_obj)

            record = {}
            record["code"] = generate_random_id("PMED")
            record["uhid"] = (uhid,)
            record["doctor"] = (doctor_obj,)
            record = data.copy()
            print("4567898745898", record)

            datas = {}

            # ❗ Updated Loop — iterate over medications properly
            for med in data_record:
                print("Processing medication:", med)

                medicine_obj = GenericMedicine.objects.filter(
                    id=med.get("name")
                ).first()
                if not medicine_obj:
                    continue

                medicine_amount = medicine_obj.price if medicine_obj.price else 0
                print("==medicine_amount==", medicine_amount)
                service_name = medicine_obj.Medicine_name
                print("--service_name--", service_name)
                amount = medicine_amount
                print("==amount==", amount)
                branch = request.user.branch.id
                user = request.user

                visit = PatientVisitMainsLive.objects.filter(
                    code=uhid, is_deactivate=False
                ).last()

                datas["code"] = generate_random_id("PMED")
                datas["uhid"] = visit.uhid.pk
                datas["doctor"] = doctor_obj.pk
                datas["medication"] = med.get("name")
                datas["dosage"] = med.get("dosage")
                datas["frequency"] = med.get("frequency")
                datas["duration"] = med.get("duration")
                datas["food_relations"] = med.get("food_relations")
                datas["instructions"] = med.get("instructions")
                print("record1kdaksj", datas)
                serializer = PrescriptionMedicationdetailsSerializer(data=datas)
                if serializer.is_valid():
                    serializer.save()
                print("chekinggggg", serializer.errors)

                # --- Step 1: Check if ServiceMaster exists ---
                service_master = ServiceMasterLive.objects.filter(
                    service_title=service_name
                ).last()
                print(
                    "777service_master88",
                    service_master.code if service_master else None,
                )
                print("Service Title:", getattr(service_master, "service_title", None))
                print("Service Code:", getattr(service_master, "code", None))

                if not service_master:
                    service_master = ServiceMasterLive.objects.create(
                        code=generate_random_id("SM"),
                        service_title=service_name,
                        branch_id=branch,
                        charges=amount,
                        service_category=None,
                        service_sub_category=None,
                        service_department=None,
                        service_sub_department=None,
                        service_short_name=service_name[:10],
                        ipd=False,
                        opd=True,
                        nursing_charges=False,
                        consent=False,
                        inactive=False,
                        unit=1,
                        due_not_allowed=False,
                        is_procedure=False,
                        editable_serv_charge=True,
                        tally_ledger=False,
                        preventing_health_check_up=False,
                        discount=False,
                        outsource=False,
                        emergency=False,
                        created_by=user,
                    )
                    print("Created new service:", service_master.code)
                else:
                    print("Found existing service:")

                # ✅ Visit linked to patient
                visit = PatientVisitMainsLive.objects.filter(
                    code=patient_id, is_deactivate=False
                ).last()
                print("visit888", visit)
                if not visit:
                    return Response(
                        {"error": "No visit found for this patient"}, status=400
                    )

                # ✅ Existing bill for this visit
                bill = OpdBillingMainLive.objects.filter(
                    visit_no=visit, is_deactivate=False
                ).last()
                print("bill666", bill)
                if not bill:
                    return Response(
                        {"error": "No bill found for this visit"}, status=400
                    )

                # --- Step 2: Check or create ServiceChargeMaster ---
                service_charge = ServiceChargeMasterLive.objects.filter(
                    branch_id=branch,
                    service_service=service_master,
                    ipd_opd="OPD",
                    inactive=False,
                ).last()
                print("serviiiii", service_charge)

                if not service_charge:
                    service_charge = ServiceChargeMasterLive.objects.create(
                        code=generate_random_id("SCM"),
                        branch_id=branch,
                        service_service=service_master,
                        service_charge=amount,
                        applicable_date=timezone.now().date(),
                        ipd_opd="OPD",
                        desc=service_name,
                        location=LocationMasterLive.objects.filter(
                            branch=branch
                        ).first(),
                    )
                    print("ServiceChargeMaster created:", service_charge.code)
                else:
                    print("ServiceChargeMaster fetched:", service_charge.code)

                bill_obj = bill
                service_obj = service_charge  # ✅ Correct FK

                # --- Step 3: Create Sub-bill for this medication ---
                sub_bill_data = {
                    "code": generate_random_id("BS"),
                    "branch": branch,
                    "bill_no": bill_obj.pk,  # Must be PK
                    "service_name": service_obj.pk,  # Must be PK
                    "service_charge": amount,
                    "quantity": 1,
                    "discount": 0,
                    "payable_amount": amount,
                    "net_amount": amount,
                    "paid_amount": 0,
                    "outstanding_amount": amount,
                    "created_by": request.user.pk,
                }

                print("Sub bill created:", sub_bill_data)
                serializer = OpdBillingSubLiveSerializer1(data=sub_bill_data)
                print("serializer------", serializer)
                if serializer.is_valid():
                    serializer.save()
                    saved_records.append(serializer.data)
                else:
                    print(serializer.errors)

            # --- Step 4: Update bill totals after all meds processed ---
            totals = OpdBillingSubLive.objects.filter(bill_no=bill).aggregate(
                total_service=models.Sum("service_charge"),
                total_discount=models.Sum("discount"),
                total_net=models.Sum("net_amount"),
            )

            bill.service_charge = totals["total_service"] or 0
            bill.discount = totals["total_discount"] or 0
            bill.net_amount = totals["total_net"] or 0
            bill.outstanding_amount = bill.net_amount
            bill.payable_amount = bill.net_amount
            bill.quantity = OpdBillingSubLive.objects.filter(bill_no=bill).count()
            bill.save()

            return Response(
                {
                    "message": "Prescriptions and billing updated successfully",
                    "data": saved_records,
                },
                status=201,
            )

        except Exception as e:
            import traceback

            print("===== ERROR =====")
            print(traceback.format_exc())
            return Response({"error": str(e)}, status=500)


# not working

# class PrescriptionMedicationListCreateView(APIView):
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         records = PrescriptionMedication.objects.all()
#         serializer = PrescriptionMedicationSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         try:
#             data = request.data
#             print("=data=", data)

#             patient_id = data.get("patient_id")
#             data_record = data.get("medications", [])
#             print("=data_record=", data_record)
# uhid=data.get('patient_id')
# saved_records = []

#             if not data_record:
#                 return Response({"error": "No medications provided"}, status=400)

#             uhid = patient_id
#             saved_records = []

#             # ✅ Doctor from logged in user
#              # ✅ Doctor from logged in user
#             doctor_obj = DoctorTableLive.objects.filter(user=request.user, is_deactivate=False).first()
#             if not doctor_obj:
#                 return Response(
#                     {"error": "Doctor profile not found for this user"},
#                     status=status.HTTP_400_BAD_REQUEST,
#                 )
#             print('----000009999999888',doctor_obj)
#             # ✅ Visit linked to patient
#             visit = PatientVisitMainsLive.objects.filter(code=patient_id, is_deactivate=False).last()
#             if not visit:
#                 return Response({"error": "No visit found for this patient"}, status=400)

#             # ✅ Existing bill for this visit
#             bill = OpdBillingMainLive.objects.filter(visit_no=visit, is_deactivate=False).last()
#             if not bill:
#                 return Response({"error": "No bill found for this visit"}, status=400)

#             for med in data_record:
#                 print("Processing medication:", med)

#                 medicine_obj = GenericMedicine.objects.filter(id=med.get("name")).first()
#                 if not medicine_obj:
#                     continue

#                 medicine_amount = medicine_obj.price if medicine_obj.price else 0
#                 service_name = medicine_obj.Medicine_name
#                 amount = medicine_amount
#                 branch = request.user.branch.id
#                 user = request.user

#                 # --- Step 1: Check if ServiceMaster exists ---
#                 service_master = ServiceMasterLive.objects.filter(service_title=service_name).last()

#                 if not service_master:
#                     service_master = ServiceMasterLive.objects.create(
#                         code=generate_random_id("SM"),
#                         service_title=service_name,
#                         branch_id=branch,
#                         charges=amount,
#                         service_category=None,
#                         service_sub_category=None,
#                         service_department=None,
#                         service_sub_department=None,
#                         service_short_name=service_name[:10],
#                         ipd=False,
#                         opd=True,
#                         nursing_charges=False,
#                         consent=False,
#                         inactive=False,
#                         unit=1,
#                         due_not_allowed=False,
#                         is_procedure=False,
#                         editable_serv_charge=True,
#                         tally_ledger=False,
#                         preventing_health_check_up=False,
#                         discount=False,
#                         outsource=False,
#                         emergency=False,
#                         created_by=user,
#                     )
#                     print("Created new service:", service_master.code)
#                 else:
#                     print("Found existing service:", service_master.code)

#                 # ✅ Save PrescriptionMedication
#                 presc_record = {
#                     "code": generate_random_id("PMED"),
#                     "uhid": uhid,
#                     "doctor": doctor_obj.code,
#                     "medication": med.get("name"),
#                     "dosage": med.get("dosage"),
#                     "frequency": med.get("frequency"),
#                     "duration": med.get("duration"),
#                     "food_relations": med.get("food_relations"),
#                     "instructions": med.get("instructions"),
#                     "created_by": user.id,
#                 }
#                 print("presc_record",presc_record)
#                 serializer = PrescriptionMedicationSerializer(data=presc_record)
#                 if serializer.is_valid():
#                     serializer.save()
#                     saved_records.append(serializer.data)
#                 else:
#                     print("PrescriptionMedicationSerializer error:", serializer.errors)
#                     return Response(serializer.errors, status=400)

#                 # ✅ Add new sub-bill entry
#                 OpdBillingSubLive.objects.create(
#                     code=generate_random_id("BS"),
#                     branch_id=branch,
#                     bill_no=bill,
#                     service_name=service_master,
#                     service_charge=amount,
#                     quantity=1,
#                     discount=0,
#                     payable_amount=amount,
#                     net_amount=amount,
#                     paid_amount=0,
#                     outstanding_amount=amount,
#                     created_by=user,
#                 )
#                 print("======")

#             # ✅ Update main bill totals
#             totals = OpdBillingSubLive.objects.filter(bill_no=bill).aggregate(
#                 total_service=models.Sum("service_charge"),
#                 total_discount=models.Sum("discount"),
#                 total_net=models.Sum("net_amount"),
#             )
#             bill.service_charge = totals["total_service"] or 0
#             bill.discount = totals["total_discount"] or 0
#             bill.net_amount = totals["total_net"] or 0
#             bill.outstanding_amount = bill.net_amount
#             bill.payable_amount = bill.net_amount
#             bill.quantity = OpdBillingSubLive.objects.filter(bill_no=bill).count()
#             bill.save()

#             return Response(
#                 {"message": "Prescriptions and billing updated successfully", "data": saved_records},
#                 status=201,
#             )

#         except Exception as e:
#             import traceback
#             print("===== ERROR =====")
#             print(traceback.format_exc())
#             return Response({"error": str(e)}, status=500)


class PrescriptionMedicationRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return PrescriptionMedication.objects.get(pk=pk)
        except PrescriptionMedication.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PrescriptionMedicationSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PrescriptionMedicationSerializer(
                record, data=request.data, partial=True
            )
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


# MANIIIIIIIIIIIIIIIIIIIIIIII
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime, timedelta, time


# 1. Doctor & Date Range → Get Available Dates
# 1. Get Available Dates + Day Name
@api_view(["POST"])
def get_available_dates(request):
    try:
        doctor_id = request.data.get("doctor_id")
        from_date = datetime.strptime(request.data.get("from_date"), "%Y-%m-%d").date()
        to_date = datetime.strptime(request.data.get("to_date"), "%Y-%m-%d").date()

        available_dates = [
            {
                "date": (from_date + timedelta(days=i)).isoformat(),
                "day": (from_date + timedelta(days=i)).strftime("%A"),
            }
            for i in range((to_date - from_date).days + 1)
        ]

        return Response({"status": "success", "available_dates": available_dates})
    except Exception as e:
        return Response(
            {"status": "error", "message": str(e)}, status=status.HTTP_400_BAD_REQUEST
        )


# 2. Select Date (Temp Save)
@api_view(["POST"])
def select_schedule_date(request):
    try:
        doctor_id = request.data.get("doctor_id")
        selected_dates = request.data.get("selected_dates")  # This should be a list
        # Validate input
        if not doctor_id or not selected_dates:
            return Response(
                {"status": "error", "message": "Doctor ID and dates are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        temp_ids = []
        # Process all selected dates
        for date in selected_dates:
            temp = DoctorScheduleTemp.objects.create(
                doctor_id=doctor_id, selected_date=date
            )
            temp_ids.append(temp.id)

        return Response(
            {
                "status": "success",
                "temp_ids": temp_ids,
                "selected_dates": selected_dates,
                "message": f"Successfully saved {len(selected_dates)} dates",
            }
        )

    except Exception as e:
        return Response(
            {"status": "error", "message": str(e)}, status=status.HTTP_400_BAD_REQUEST
        )


# 3. Generate Slots (Filter already existing)
@api_view(["POST"])
def generate_slots(request):
    try:
        doctor_id = request.data.get("doctor_id")
        schedule_date = request.data.get("schedule_date")
        start_time = datetime.strptime(request.data.get("start_time"), "%H:%M")
        end_time = datetime.strptime(request.data.get("end_time"), "%H:%M")
        avg_minutes = int(request.data.get("avg_duration"))

        # Get existing slots for this doctor & date
        existing_slots = DoctorSlotTableLive.objects.filter(
            doctor__select_doctor_id=doctor_id,
            doctor__doctor_schedule_date=schedule_date[0],
        ).values_list("slot_start_time", "slot_end_time")

        existing_set = {(s[0], s[1]) for s in existing_slots}

        slots = []
        token = 1
        current_time = start_time

        while current_time + timedelta(minutes=avg_minutes) <= end_time:
            slot_start = current_time.strftime("%H:%M")
            slot_end = (current_time + timedelta(minutes=avg_minutes)).strftime("%H:%M")

            slot_start_time = datetime.strptime(slot_start, "%H:%M").time()
            slot_end_time = datetime.strptime(slot_end, "%H:%M").time()

            # Add only if not already existing
            if (slot_start_time, slot_end_time) not in existing_set:
                slots.append(
                    {
                        "token_number": token,
                        "slot_start": slot_start,
                        "slot_end": slot_end,
                    }
                )

            token += 1
            current_time += timedelta(minutes=avg_minutes)

        return Response({"status": "success", "slots": slots})
    except Exception as e:
        return Response(
            {"status": "error", "message": str(e)}, status=status.HTTP_400_BAD_REQUEST
        )


# 4. Save Slots (Block if full day already exists)
@api_view(["POST"])
def save_selected_slots(request):
    try:
        doctor_id = request.data.get("doctor_id")
        selected_dates = request.data.get(
            "selected_dates", []
        )  # 👈 multiple dates list
        slots = request.data.get("slots", [])
        avg_duration = request.data.get("avg_duration")
        user = request.user

        doctor = DoctorTableLive.objects.get(code=doctor_id)

        if not selected_dates:
            return Response(
                {"status": "error", "message": "No dates selected"}, status=400
            )

        for schedule_date in selected_dates:
            schedule_date_obj = datetime.strptime(schedule_date, "%Y-%m-%d").date()

            # 1. Check if schedule already exists
            schedule = DoctorScheduleTimeTableLive.objects.filter(
                select_doctor_id=doctor_id, doctor_schedule_date=schedule_date_obj
            ).last()

            # ❌ If full day schedule already exists, skip this date
            if (
                schedule
                and schedule.doctor_schedule_start_time == time(0, 0)
                and schedule.doctor_schedule_end_time == time(23, 59)
            ):
                continue  # skip full day

            # 2. If no schedule → create one
            if not schedule and slots:
                first_slot_time = datetime.strptime(
                    slots[0]["slot_start"], "%H:%M"
                ).time()
                last_slot_time = datetime.strptime(
                    slots[-1]["slot_end"], "%H:%M"
                ).time()

                avg_time = None
                if avg_duration:
                    minutes = int(avg_duration)
                    # If your model field is IntegerField → store directly
                    avg_time = minutes
                else:
                    avg_time = None

                schedule = DoctorScheduleTimeTableLive.objects.create(
                    code=generate_random_id("DST"),
                    branch_id=request.user.branch.id,
                    select_doctor=doctor,
                    doctor_schedule_day=schedule_date_obj.strftime("%A"),
                    doctor_schedule_date=schedule_date_obj,
                    doctor_schedule_start_time=first_slot_time,
                    doctor_schedule_end_time=last_slot_time,
                    average_consulting_time=avg_time,
                    consultation_type="In-Person",
                    created_by=user,
                )

            # 3. Save slots for this date
            for s in slots:
                slot_start_time = datetime.strptime(s["slot_start"], "%H:%M").time()
                slot_end_time = datetime.strptime(s["slot_end"], "%H:%M").time()

                # skip if already exists
                exists = DoctorSlotTableLive.objects.filter(
                    doctor=schedule,
                    slot_start_time=slot_start_time,
                    slot_end_time=slot_end_time,
                ).exists()
                if exists:
                    continue

                DoctorSlotTableLive.objects.create(
                    code=generate_random_id("DSL"),
                    doctor=schedule,
                    slot_start_time=slot_start_time,
                    slot_end_time=slot_end_time,
                    token_number=s["token_number"],
                    created_by=user,
                )

        return Response(
            {"status": "success", "message": "Slots saved for all selected dates"}
        )

    except Exception as e:
        return Response({"status": "error", "message": str(e)}, status=400)


@api_view(["GET"])
def get_doctor_schedule(request, doctor_code):
    try:
        # Get all schedules for this doctor
        schedules = DoctorScheduleTimeTableLive.objects.filter(
            select_doctor__code=doctor_code, is_deactivate=False
        )
        print("===schedules===", schedules)
        data = []

        for schedule in schedules:
            # Get all slots for this schedule
            slots = DoctorSlotTableLive.objects.filter(
                doctor=schedule, is_deactivate=False
            )
            slot_list = []
            for slot in slots:
                slot_list.append(
                    {
                        "token_number": slot.token_number,
                        "slot_start_time": slot.slot_start_time,
                        "slot_end_time": slot.slot_end_time,
                        "is_booked": slot.is_booked,
                        "is_break": slot.is_break,
                        "break_start_time": slot.break_start_time,
                        "break_end_time": slot.break_end_time,
                    }
                )

            data.append(
                {
                    "schedule_code": schedule.code,
                    "schedule_day": schedule.doctor_schedule_day,
                    "schedule_date": schedule.doctor_schedule_date,
                    "start_time": schedule.doctor_schedule_start_time,
                    "end_time": schedule.doctor_schedule_end_time,
                    "average_consulting_time": schedule.average_consulting_time,
                    "consultation_type": schedule.consultation_type,
                    "slots": slot_list,
                }
            )

        return Response({"doctor_code": doctor_code, "schedules": data})

    except DoctorScheduleTimeTableLive.DoesNotExist:
        return Response(
            {"error": "Doctor not found or no schedules available"}, status=404
        )


##########################################


# ASHWIN
class SampleMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = SampleMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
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
                user=request.user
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
                user=request.user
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
            user=request.user
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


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
                user=request.user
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

        old_name = getattr(record, "volume_name", str(record))  # adjust based on your field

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
                user=request.user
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
            user=request.user
        )

        return Response(status=status.HTTP_204_NO_CONTENT)



class LabTestListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch=request.user.branch
        records = LabTest.objects.filter(is_deactivate=False,branch=branch)
        serializer = LabTestSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        # data['code'] = generate_random_id('LAB')  # Uncomment if needed
        # data['created_by'] = request.user.id      # Uncomment if needed

        serializer = LabTestSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="LabTest",
                object_id=instance.pk,
                description=f"LabTest created: {instance}",  # adjust field if needed
                user=request.user,
            )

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
        record = self.get_object(pk)
        if record:
            serializer = LabTestSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = getattr(record, "test_name", str(record))  # Adjust field if needed
        serializer = LabTestSerializer(record, data=request.data)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="LabTest",
                object_id=pk,
                description=f"LabTest updated: {old_name} → {updated_instance}",
                user=request.user,
            )

            return Response(serializer.data)

        print("serializer.errors", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = getattr(record, "test_name", str(record))  # Adjust field if needed
        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="LabTest",
            object_id=pk,
            description=f"LabTest deleted: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)



# class BillingGroupTariffLinkListCreateView(APIView):
#     def get(self, request):
#         records = BillingGroupTariffLink.objects.all()
#         serializer = BillingGroupTariffLinkLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = BillingGroupTariffLinkLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class BillingGroupTariffLinkRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return BillingGroupTariffLink.objects.get(pk=pk)
#         except BillingGroupTariffLink.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = BillingGroupTariffLinkLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = BillingGroupTariffLinkLiveSerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class BillingGroupTariffLinkLiveList(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = BillingGroupTariffLinkLive.objects.all()
        print("records", records)
        serializer = BillingGroupTariffLinkLiveSerializerView(records, many=True)
        return Response(serializer.data)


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


class TariffMasterLiveListCreateView1(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = TariffMasterLive.objects.filter(is_deactivate=False, branch=branch)
        print("records", records)
        serializer = TariffMasterLiveSerializer1(records, many=True)
        return Response(serializer.data)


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



class BillingGroupLiveListCreateView(APIView):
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
            old_name = record.billing_group_id   # 🔥 save old field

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
        print("records", records)
        serializer = ShiftMasterLiveSerializer(records, many=True)


class ShiftMasterLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ShiftMasterLive.objects.get(code=code)
        except ShiftMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ShiftMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)


class ShiftMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ShiftMasterLive.objects.get(code=code)
        except ShiftMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        data = request.data.copy()
        if records:
            serializer = ShiftMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = ShiftMasterLiveSerializer(records, data=data)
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


class MaritalStatusMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = MaritalStatusMasterLive.objects.all()
        serializer = MaritalStatusMasterLiveSerializer(records, many=True)
        return Response(serializer.data)


class MaritalStatusMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = MaritalStatusMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = MaritalStatusMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SHF")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = MaritalStatusMasterLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG - CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="MaritalStatusMasterLive",
                object_id=instance.code,
                description=f"Marital Status created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class MaritalStatusMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return MaritalStatusMasterLive.objects.get(code=code)
        except MaritalStatusMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = MaritalStatusMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.marital_status  # Before update

            serializer = MaritalStatusMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG - UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="MaritalStatusMasterLive",
                    object_id=code,
                    description=f"Marital Status updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.marital_status
            record.delete()

            # 🔥 AUDIT LOG - DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="MaritalStatusMasterLive",
                object_id=code,
                description=f"Marital Status deleted: {deleted_name}",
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


class HolidayMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = HolidayMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = HolidayMasterAPISerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("HOL")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = HolidayMasterAPISerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="HolidayMasterLive",
                object_id=instance.code,
                description=f"Holiday created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class HolidayMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return HolidayMasterLive.objects.get(code=code)
        except HolidayMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = HolidayMasterAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = HolidayMasterAPISerializer(records, data=data)
            if serializer.is_valid():
                instance = serializer.save()

                # AUDIT — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="HolidayMasterLive",
                    object_id=code,
                    description=f"Holiday updated: {instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            holiday_name = records.holiday_type
            records.delete()

            # ⭐ AUDIT — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="HolidayMasterLive",
                object_id=code,
                description=f"Holiday deleted: {holiday_name}",
                user=request.user,
            )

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
        records = ClosingAttendentLive.objects.filter(is_deactivate=False, branch=branch)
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
            deleted_name = record.atteclosing_attendentndent_name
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
        branch = request.user.branch
        records = DialysisStatusMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = DialysisStatusMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("DSM")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = DialysisStatusMasterLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="DialysisStatusMasterLive",
                object_id=instance.code,
                description=f"Dialysis status created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialysisStatusMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DialysisStatusMasterLive.objects.get(code=code)
        except DialysisStatusMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = DialysisStatusMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = DialysisStatusMasterLiveSerializer(record, data=data)

            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="DialysisStatusMasterLive",
                    object_id=code,
                    description=f"Dialysis status updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.dialysis_status
            record.delete()

            # 🔥 AUDIT — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="DialysisStatusMasterLive",
                object_id=code,
                description=f"Dialysis status deleted: {deleted_name}",
                user=request.user,
            )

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
        print("coming to get method")
        branch = request.user.branch
        records = MachineNameLive.objects.filter(is_deactivate=False, branch=branch)
        print("records", records)
        serializer = MachineNameLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("coming to post method  ")
        data = request.data.copy()
        data["code"] = generate_random_id("MCH")  # auto code
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = MachineNameLiveSerializer(data=data)
        if serializer.is_valid():
            obj = serializer.save()
            print("audit log page is coming.............")
            # 🔥 AUDIT LOG — CREATE ONLY
            save_audit(
                request=request,
                action="CREATE",
                model_name="MachineNameLive",
                object_id=obj.code,
                description=f"Machine created: {obj}",
                user=request.user,
            )
            print("audit log saved successfully.............")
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


class DistrictMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = DistrictMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = DistrictMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("DIST")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        serializer = DistrictMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        records = DistrictMasterLive.objects.all()
        serializer = DistrictMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = DistrictMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# chandru


class RoomNumberMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("the get is working")
        records = RoomNumberMasterLive.objects.all()
        serializer = RoomNumberMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        """
        Creates a RoomNumberMaster instance with the provided data.
        """
        print("the post is working")
        try:
            print("the try function is working")
            if not request.user.is_authenticated:
                return Response(
                    {"error": "Login required"}, status=status.HTTP_401_UNAUTHORIZED
                )

            # Extract data from request
            code = request.data.get("code")
            branch = request.data.get("branch")
            room_no = request.data.get("room_no")
            description = request.data.get("description")

            # Prepare data
            data = {
                "code": code,
                "room_no": room_no,
                "branch": branch,
                "description": description,
                "branch": request.user.branch.id,
            }
            print("the data is ", data)
            # Initialize serializer
            serializer = RoomNumberMasterLiveSerializer(data=data)
            print("the serializer is ", serializer.is_valid())
            # Validate and save
            if serializer.is_valid():
                instance = serializer.save()
                return Response(
                    {
                        "message": "Successfully created RoomNumberMaster",
                        "data": serializer.data,
                    },
                    status=status.HTTP_201_CREATED,
                )
            else:
                return Response(
                    {"error": "Validation failed", "details": serializer.errors},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        except ValidationError as e:
            return Response(
                {"error": f"Validation Error: {e}"}, status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {"error": f"An error occurred: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class RoomNumberMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return RoomNumberMasterLive.objects.get(pk=pk)
        except RoomNumberMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = RoomNumberMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(
            {"error": "RoomNumberMaster not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        """
        Update RoomNumberMaster
        """
        try:
            if not request.user.is_authenticated:
                return Response(
                    {"error": "Login required"}, status=status.HTTP_401_UNAUTHORIZED
                )

            record = self.get_object(pk)
            if not record:
                return Response(
                    {"error": "RoomNumberMaster not found"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            # Prepare data
            data = request.data.copy()

            # Initialize serializer
            serializer = RoomNumberMasterLiveSerializer(record, data=data, partial=True)

            # Validate and save
            if serializer.is_valid():
                instance = serializer.save()
                return Response(
                    {
                        "message": "Successfully updated RoomNumberMaster",
                        "data": serializer.data,
                    },
                    status=status.HTTP_200_OK,
                )
            else:
                return Response(
                    {"error": "Validation failed", "details": serializer.errors},
                    status=status.HTTP_400_BAD_REQUEST,
                )

        except ValidationError as e:
            return Response(
                {"error": f"Validation Error: {e}"}, status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {"error": f"An error occurred: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"message": "RoomNumberMaster deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"error": "RoomNumberMaster not found"}, status=status.HTTP_404_NOT_FOUND
        )


class BookedAppointmentsListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Get all active booked appointments"""
        branch = request.user.branch
        records = BookedAppointmentsLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = BookedAppointmentsLiveSerializer(records, many=True)
        print("Booked Appointments:", serializer.data)
        return Response(serializer.data)

    def post(self, request):
        """Create a new booked appointment"""
        print("Request data:", request.data)

        if not request.user.is_admin:
            return Response(
                {"error": "Only admin can create appointments"},
                status=status.HTTP_403_FORBIDDEN,
            )

        data = request.data.copy()
        data["code"] = generate_random_id("BAP")  # Example prefix: Booked Appointment
        data["branch"] = request.user.branch.id
        data["admin"] = (
            request.user.username
        )  # optional, if you want to capture admin username

        print("Final Data:", data)

        serializer = BookedAppointmentsLiveSerializer(data=data)
        print("Is Serializer Valid:", serializer.is_valid())

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DistrictMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DistrictMasterLive.objects.get(code=code)
        except DistrictMasterLive.DoesNotExist:

            return None

    def get(self, request, code):
        records = self.get_object(code)
        serializer = DistrictMasterLiveSerializer(records)
        return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            # data= request.data.copy()
            # data['updated_by'] = request.user.id  # Assuming you want to set the user
            serializer = DistrictMasterLiveSerializer(records, data=request.data)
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


class CompletionStatusMasterLiveListCreateView(APIView):
    def get(self, request):
        print("the get is working")
        branch = request.user.branch
        records = CompletionStatusMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = CompletionStatusMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("the post is working")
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
    def get_object(self, code):
        try:
            return CompletionStatusMasterLive.objects.get(code=code)
        except CompletionStatusMasterLive.DoesNotExist:
            return CompletionStatusMasterLive.objects.get(code=code)


class ServiceCategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ServiceCategoryLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = ServiceCategoryLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id

        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = ServiceCategoryLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceCategoryRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ServiceCategoryLive.objects.get(code=code)
        except ServiceCategoryLive.DoesNotExist:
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


class ServiceSubCategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ServiceSubCategory.objects.filter(is_deactivate=False, branch=branch)
        serializer = ServiceSubCategoryLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id  # Assuming you want to set the user
        data["branch"] = request.user.branch.id
        serializer = ServiceSubCategoryLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceSubCategoryRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return ServiceSubCategory.objects.get(pk=pk)
        except ServiceSubCategory.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ServiceSubCategoryLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = ServiceSubCategoryLiveSerializer(records, data=request.data)


class TimeTakenListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = TimeTaken.objects.all()
        serializer = TimeTakenSerializer(records, many=True)

        return Response(serializer.data)

    def post(self, request):
        print("the post is wokeing")
        data = request.data.copy()
        data["created_by"] = request.user.id
        print("the data is ", data)
        # If user has branch, set it
        if hasattr(request.user, "branch"):
            data["branch"] = request.user.branch.id

        serializer = TimeTakenSerializer(data=data)
        print("the serializer is ", serializer.is_valid())
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TimeTakenRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, doctor_name, patient_id):
        try:
            return TimeTaken.objects.get(doctor_name=doctor_name, patient_id=patient_id)
        except TimeTaken.DoesNotExist:
            return None

    def get(self, request):
        doctor_name = request.query_params.get("doctor_name")
        patient_id = request.query_params.get("patient_id")

        if not doctor_name or not patient_id:
            return Response(
                {"error": "doctor_name and patient_id are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        record = self.get_object(doctor_name, patient_id)
        if record:
            serializer = TimeTakenSerializer(record)
            return Response(serializer.data)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request):
        doctor_name = request.data.get("doctor_name")
        patient_id = request.data.get("patient_id")
        print("the put is workng ", doctor_name, patient_id)
        if not doctor_name or not patient_id:
            return Response(
                {"error": "doctor_name and patient_id are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        record = self.get_object(doctor_name, patient_id)
        print("the reqyest data is ", request.data)
        if record:
            serializer = TimeTakenSerializer(record, data=request.data, partial=True)

            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request):
        doctor_name = request.data.get("doctor_name")
        patient_id = request.data.get("patient_id")

        if not doctor_name or not patient_id:
            return Response(
                {"error": "doctor_name and patient_id are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        record = self.get_object(doctor_name, patient_id)
        if record:
            record.delete()
            return Response(
                {"message": "Record deleted"}, status=status.HTTP_204_NO_CONTENT
            )
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)


# chandru


class ReferredByMasterCreateLive(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ReferredByMasterLive.objects.all()
        serializer = ReferredByMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ReferredByMasterLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NationalityMasterCreateLive(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = NationalityLive.objects.all()
        serializer = NationalityLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = NationalityLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Tamilllll


class ServiceCategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ServiceCategoryLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = ServiceCategoryLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = ServiceCategoryLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ServiceCategoryLive",
                object_id=instance.code,
                description=f"Service Category created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceCategoryRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ServiceCategoryLive.objects.get(code=code)
        except ServiceCategoryLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ServiceCategoryLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.service_category
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = ServiceCategoryLiveSerializer(record, data=data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="ServiceCategoryLive",
                    object_id=code,
                    description=f"Service Category updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            deleted_name = record.service_category
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="ServiceCategoryLive",
                object_id=code,
                description=f"Service Category deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)



class ServiceSubCategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ServiceSubCategoryLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = ServiceSubCategorySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SSC")   # sub category prefix
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = ServiceSubCategoryAPISerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🚀 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ServiceSubCategoryLive",
                object_id=instance.code,
                description=f"Created Service Sub Category: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class ServiceSubCategoryRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ServiceSubCategoryLive.objects.get(code=code)
        except ServiceSubCategoryLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ServiceSubCategoryAPISerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_value = record.service_sub_category

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = ServiceSubCategoryAPISerializer(record, data=data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🚀 AUDIT — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ServiceSubCategoryLive",
                object_id=code,
                description=(
                    f"Updated Service Sub Category: {old_value} → "
                    f"{updated_instance}"
                ),
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.service_sub_category

        record.delete()

        # 🚀 AUDIT — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ServiceSubCategoryLive",
            object_id=code,
            description=f"Deleted Service Sub Category: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)



class ServiceDepartmentLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ServiceDepartmentLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = ServiceDepartmentLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("SDP")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = ServiceDepartmentLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ServiceDepartmentLive",
                object_id=instance.code,
                description=f"Service Department created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class ServiceDepartmentLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ServiceDepartmentLive.objects.get(code=code)
        except ServiceDepartmentLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ServiceDepartmentLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = record.service_department

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = ServiceDepartmentLiveSerializer(record, data=data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ServiceDepartmentLive",
                object_id=code,
                description=f"Service Department updated: {old_name} → {updated_instance.service_department}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.service_department

        record.delete()

        # 🔥 AUDIT — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ServiceDepartmentLive",
            object_id=code,
            description=f"Service Department deleted: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)



class ServiceSubDepartmentLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ServiceSubDepartmentLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = ServiceSubDepartmentLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = ServiceSubDepartmentLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ServiceSubDepartmentLive",
                object_id=instance.code,
                description=f"Created Sub Department: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ServiceSubDepartmentLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ServiceSubDepartmentLive.objects.get(code=code)
        except ServiceSubDepartmentLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ServiceSubDepartmentLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = record.service_sub_department

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = ServiceSubDepartmentLiveSerializer(record, data=data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ServiceSubDepartmentLive",
                object_id=code,
                description=f"Sub Department updated: {old_name} → {updated_instance}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.service_sub_department

        record.delete()

        # 🔥 AUDIT — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ServiceSubDepartmentLive",
            object_id=code,
            description=f"Sub Department deleted: {deleted_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)





class WardTypeListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = WardTypeLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = WardTypeExportLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = WardTypeExportLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="WardTypeLive",
                object_id=instance.code,
                description=f"Ward Type created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WardTypeRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return WardTypeLive.objects.get(code=code)
        except WardTypeLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = WardTypeExportLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.ward_type  # before update

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = WardTypeExportLiveSerializer(record, data=data)

            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="WardTypeLive",
                    object_id=code,
                    description=f"Ward Type updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            name = record.ward_type

            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="WardTypeLive",
                object_id=code,
                description=f"Ward Type deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class WardCategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = WardCategoryLive.objects.all()
        serializer = WardCategoryLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = WardCategoryLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG – CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="WardCategoryLive",
                object_id=instance,
                description=f"Ward Category created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WardCategoryRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return WardCategoryLive.objects.get(code=code)
        except WardCategoryLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = WardCategoryLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = WardCategoryLiveSerializerView(records, data=data)
            if serializer.is_valid():
                instance = serializer.save()

                # 🔥 AUDIT LOG – UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="WardCategoryLive",
                    object_id=code,
                    description=f"Ward Category updated: {instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            name = records.category
            records.delete()

            # 🔥 AUDIT LOG – DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="WardCategoryLive",
                object_id=code,
                description=f"Ward Category deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class DesignationLiveListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = DesignationLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = DesignationLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = DesignationLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG – CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="DesignationLive",
                object_id=instance.code,
                description=f"Designation Created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DesignationLiveRetrieveUpdateDestroyView(APIView):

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
            serializer = DesignationLiveSerializer(records, data=request.data)
            if serializer.is_valid():
                instance = serializer.save()

                # 🔥 AUDIT LOG – UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="DesignationLive",
                    object_id=code,
                    description=f"Designation Updated: {instance}",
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

            # 🔥 AUDIT LOG – DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="DesignationLive",
                object_id=code,
                description=f"Designation Deleted: {name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class BankMasterListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = BankMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = BankMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("BANK")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = BankMasterLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="BankMasterLive",
                object_id=instance.code,
                description=f"Bank created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BankMasterRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return BankMasterLive.objects.get(code=code)
        except BankMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BankMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = BankMasterLiveSerializerView(records, data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="BankMasterLive",
                object_id=code,
                description=f"Bank updated: {instance}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        name = records.bank_name
        records.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="BankMasterLive",
            object_id=code,
            description=f"Bank deleted: {name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class DiagnosisMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = DiagnosisMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = DiagnosisMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("DGN")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = DiagnosisMasterLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="DiagnosisMasterLive",
                object_id=instance.code,
                description=f"Diagnosis created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DiagnosisMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DiagnosisMasterLive.objects.get(code=code)
        except DiagnosisMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DiagnosisMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = DiagnosisMasterLiveSerializerView(records, data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="DiagnosisMasterLive",
                object_id=code,
                description=f"Diagnosis updated: {instance}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        name = records.diagnosis_name
        records.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="DiagnosisMasterLive",
            object_id=code,
            description=f"Diagnosis deleted: {name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class InsDocumentListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = InsDocumentLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = InsDocumentLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("INDOC")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id
        print("the data for ins document is ", request.user.branch.id)
        serializer = InsDocumentLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="InsDocumentLive",
                object_id=instance.code,
                description=f"Insurance Document created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InsDocumentRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return InsDocumentLive.objects.get(code=code)
        except InsDocumentLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = InsDocumentLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = InsDocumentLiveSerializerView(records, data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="InsDocumentLive",
                object_id=code,
                description=f"Insurance Document updated: {instance}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        doc_name = records.doc_name
        records.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="InsDocumentLive",
            object_id=code,
            description=f"Insurance Document deleted: {doc_name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class ReferredByMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ReferredByMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = ReferredByMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("REF")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id
        print("============================", request.user.branch.id)
        serializer = ReferredByMasterLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ReferredByMasterLive",
                object_id=instance.code,
                description=f"Referred By created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ReferredByMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ReferredByMasterLive.objects.get(code=code)
        except ReferredByMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ReferredByMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = ReferredByMasterLiveSerializerView(records, data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ReferredByMasterLive",
                object_id=code,
                description=f"Referred By updated: {instance}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        name = records.staff_name
        records.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ReferredByMasterLive",
            object_id=code,
            description=f"Referred By deleted: {name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class PatientTypeMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = PatientTypeMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = PatientTypeMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id if request.user.branch else None

        serializer = PatientTypeMasterLiveSerializerView(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="PatientTypeMasterLive",
                object_id=instance.code,
                description=f"Patient Type created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PatientTypeMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PatientTypeMasterLive.objects.get(code=code)
        except PatientTypeMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = PatientTypeMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.patient_type

            serializer = PatientTypeMasterLiveSerializerView(record, data=request.data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="PatientTypeMasterLive",
                    object_id=code,
                    description=f"Patient Type updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.patient_type
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="PatientTypeMasterLive",
                object_id=code,
                description=f"Patient Type deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class TPAMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = TPAMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = TPAMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = TPAMasterLiveSerializerView(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="TPAMasterLive",
                object_id=instance.code,
                description=f"TPA created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TPAMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return TPAMasterLive.objects.get(code=code)
        except TPAMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = TPAMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.tpa_name

            serializer = TPAMasterLiveSerializerView(record, data=request.data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="TPAMasterLive",
                    object_id=code,
                    description=f"TPA updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.tpa_name
            record.delete()

            # 🔥 AUDIT — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="TPAMasterLive",
                object_id=code,
                description=f"TPA deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class NursingStationCounterListCreateView(APIView):
    def get(self, request):
        records = NursingStationCounterLive.objects.all()
        serializer = NursingStationCounterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = NursingStationCounterLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NursingStationCounterRetrieveUpdateDestroyView(APIView):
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
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = NursingStationCounterLiveSerializerView(
                records, data=request.data
            )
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


# class DepartmentMasterListCreateView(APIView):
#     def get(self, request):
#         records = DepartmentMaster.objects.all()
#         serializer = DepartmentMasterSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = DepartmentMasterAPISerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class DepartmentMasterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, pk):
#         try:
#             return DepartmentMaster.objects.get(pk=pk)
#         except DepartmentMaster.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             serializer = DepartmentMasterAPISerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = DepartmentMasterAPISerializer(records, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         records = self.get_object(pk)
#         if records:
#             records.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
#         return Response(status=status.HTTP_404_NOT_FOUND)


class CoPayMasterLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = CoPayMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = CoPayMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("CO")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id

        serializer = CoPayMasterLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="CoPayMasterLive",
                object_id=instance.code,
                description=f"CoPay created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CoPayMasterLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return CoPayMasterLive.objects.get(code=code)
        except CoPayMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = CoPayMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            old_name = record.copay_name

            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = CoPayMasterLiveSerializer(record, data=data)

            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="CoPayMasterLive",
                    object_id=code,
                    description=f"CoPay updated: {old_name} → {updated_instance}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)

        if record:
            deleted_name = record.co_pay
            record.delete()

            # 🔥 AUDIT — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="CoPayMasterLive",
                object_id=code,
                description=f"CoPay deleted: {deleted_name}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class PaymentModeLiveListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = PaymentModeLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = PaymentModeLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id
        data["branch"] = request.user.branch.id

        serializer = PaymentModeLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG - CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="PaymentModeLive",
                object_id=instance.code,
                description=f"Payment Mode created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PaymentModeLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PaymentModeLive.objects.get(code=code)
        except PaymentModeLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PaymentModeLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = PaymentModeLiveSerializer(records, data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG - UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="PaymentModeLive",
                object_id=code,
                description=f"Payment Mode updated: {instance}",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        name = records.payment_mode

        records.delete()

        # 🔥 AUDIT LOG - DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="PaymentModeLive",
            object_id=code,
            description=f"Payment Mode deleted: {name}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class ClinicalDepartmentListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ClinicalDepartmentLive.objects.all()
        serializer = ClinicalDepartmentLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user

        serializer = ClinicalDepartmentLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ClinicalDepartmentLive",
                object_id=instance.code,
                description=f"Clinical Department created: {instance}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ClinicalDepartmentRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ClinicalDepartmentLive.objects.get(code=code)
        except ClinicalDepartmentLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ClinicalDepartmentLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    # ==========================
    # 🔥 UPDATE (PUT)
    # ==========================
    def put(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = records  # before update

        data = request.data.copy()
        data["updated_by"] = request.user.id

        serializer = ClinicalDepartmentLiveSerializerView(
            records, data=data, partial=False
        )
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ClinicalDepartmentLive",
                object_id=updated_instance.code,
                description=f"Clinical Department updated: '{old_name}' → '{updated_instance}'",
                user=request.user,
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # ==========================
    # 🔥 DELETE
    # ==========================
    def delete(self, request, code):
        records = self.get_object(code)
        if not records:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = records
        print("=deleted_name=", deleted_name.clinical_department)
        record_code = records.code
        print("=record_code=", record_code)
        records.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ClinicalDepartmentLive",
            object_id=record_code,
            description=f"Clinical Department deleted:  {deleted_name.clinical_department}",
            user=request.user,
        )

        return Response(status=status.HTTP_204_NO_CONTENT)


class ClinicalDepartmentListCreateView11(APIView):
    # authentication_classes = [JWTAuthentication]
    def get(self, request):
        records = ClinicalDepartmentLive.objects.all()
        serializer = ClinicalDepartmentLiveSerializer(records, many=True)
        return Response(serializer.data)


# 22/09/tamilsai


class IpdPackageMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = IpdPackageMasterLive.objects.all()
        serializer = IpdPackageMasterLiveApiSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = IpdPackageMasterLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IpdPackageMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return IpdPackageMasterLive.objects.get(code=code)
        except IpdPackageMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = IpdPackageMasterLiveApiSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = IpdPackageMasterLiveSerializerView(records, data=request.data)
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


class AdmissionWardTypeListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = AdmissionWardTypeLive.objects.all()
        serializer = AdmissionWardTypeLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("=datmnnmma=", data)
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = AdmissionWardTypeLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdmissionWardTypeRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return AdmissionWardTypeLive.objects.get(code=code)
        except AdmissionWardTypeLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = AdmissionWardTypeLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = AdmissionWardTypeLiveSerializerView(records, data=request.data)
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


class AdmissionWardCategoryListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = AdmissionWardCateLive.objects.all()
        serializer = AdmissionWardCateLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("=datmnnmma=", data)
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = AdmissionWardCateLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdmissionWardCategoryRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return AdmissionWardCategoryLive.objects.get(code=code)
        except AdmissionWardCategoryLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = AdmissionWardCategoryLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = AdmissionWardCategoryLiveSerializerView(
                records, data=request.data
            )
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


class OpdPackageMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = OpdPackageMasterLive.objects.all()
        serializer = OpdPackageMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user

        serializer = OpdPackageMastersLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OpdPackageMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return OpdPackageMasterLive.objects.get(code=code)
        except OpdPackageMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = OpdPackageMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = OpdPackageMastersLiveSerializerView(records, data=request.data)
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


class RadiologyTemplateMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = RadiologyTemplateMasterLive.objects.all()
        serializer = RadiologyTemplateMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("=datmnnjjjjjmma=", data)
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = RadiologyTemplateMasterLiveSerializerView(data=data)

        if serializer.is_valid():
            serializer.save()
            print("=serializer.errors=", serializer.errors)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class RadiologyTemplateMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return RadiologyTemplateMasterLive.objects.get(code=code)
        except RadiologyTemplateMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = RadiologyTemplateMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = RadiologyTemplateMasterLiveSerializerView(
                records, data=request.data
            )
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


class LabTemplateMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = LabTemplateMasterLive.objects.all()
        serializer = LabTemplateMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = LabTemplateMasterLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LabTemplateMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return LabTemplateMasterLive.objects.get(code=code)
        except LabTemplateMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = LabTemplateMasterLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = LabTemplateMasterLiveSerializerView(records, data=request.data)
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


class PrescriptionListCreateView(APIView):

    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = AppointmentPrescriptionLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = AppointmentPrescriptionLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["prescrib_id"] = generate_random_id("PRE")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        data["branch"] = (
            request.user.branch.id
        )  # Assuming you want to set the user branch
        print("the reqyuets data is ", request.data)
        print("the  data is ", data)
        serializer = AppointmentPrescriptionLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("the reeor was in the serializer is ", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PrescriptionRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return AppointmentPrescriptionLive.objects.get(appoint_id=code)
        except AppointmentPrescriptionLive.DoesNotExist:
            return None

    def get(self, request, code):
        print("the code is ", code)
        records = self.get_object(code)
        if records:
            serializer = AppointmentPrescriptionLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = AppointmentPrescriptionLiveSerializerView(
                records, data=request.data
            )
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


class PrescriptionMedicationPatientlistsListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PatientsRegistrationsAllInOneLive.objects.filter(is_deactivate=False)
        patient = []
        for record in records:
            data = PrescriptionMedication.objects.filter(uhid_id=record.code).last()
            datas = PatientVisitMainsLive.objects.filter(uhid_id=record.code).last()
            if data and datas:
                json_data = {
                    "uhid": record.uhid,
                    "code": record.code,
                    # 'patient_name':record.first_name,
                    "first_name": record.first_name,
                    "doctor": data.doctor.doctor_name,
                    "patient_phone": record.patient_phone,
                    "visit_id": datas.visit_id,
                }
                patient.append(json_data)

        # serializer=PatientsRegistrationsAllInOneSerializer(patient,many=True)
        # serializer = PrescriptionMedicationSerializer(records, many=True)
        print("===patient==", patient)
        return Response(patient)


class PrescriptionMedicationlistsListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        print("-pk-", pk)
        records = PrescriptionMedication.objects.filter(uhid_id=pk)
        print("=records==", records)
        serializer = PrescriptionMedicationviewSerializer(records, many=True)
        return Response(serializer.data)


class VisitTypeMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = VisitTypeMasterLive.objects.all()
        serializer = VisitTypeMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = VisitTypeMasterAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VisitTypeMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return VisitTypeMasterLive.objects.get(code=code)
        except VisitTypeMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = VisitTypeMasterAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = VisitTypeMasterAPISerializer(records, data=request.data)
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


# views_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import CannulationNurseLive
from .serializers import (
    CannulationNurseLiveSerializer,
    CannulationNurseLiveSerializerView,
)
from rest_framework.permissions import IsAuthenticated


class CannulationNurseListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = CannulationNurseLive.objects.all()
        serializer = CannulationNurseLiveSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("CNL")  # prefix for Cannulation Nurse
        data["created_by"] = request.user.id
        data["branch"] = (
            request.user.branch.id
            if hasattr(request.user, "branch") and request.user.branch
            else None
        )

        serializer = CannulationNurseLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CannulationNurseRetrieveUpdateDestroyView(APIView):
    # permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return CannulationNurseLive.objects.get(code=code)
        except CannulationNurseLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = CannulationNurseLiveSerializer(record)
            return Response(serializer.data)
        return Response({"error": "Not Found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id
            serializer = CannulationNurseLiveSerializerView(record, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Not Found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({"error": "Not Found"}, status=status.HTTP_404_NOT_FOUND)


class DialysisMembraneMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DialysisMembraneMasterLive.objects.all()
        serializer = DialysisMembraneMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = DialysisMembraneMasterAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialysisMembraneMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DialysisMembraneMasterLive.objects.get(code=code)
        except DialysisMembraneMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DialysisMembraneMasterAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = DialysisMembraneMasterAPISerializer(records, data=request.data)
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


class DialysisDayMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DialysisDayMasterLive.objects.all()
        print("kkkjdkja", records)
        serializer = DialysisDayMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = DialysisDayMasterAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialysisDayMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return DialysisDayMasterLive.objects.get(code=code)
        except DialysisDayMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DialysisDayMasterAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = DialysisDayMasterAPISerializer(records, data=request.data)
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


class AccessSiteListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = AccessSiteLive.objects.all()
        serializer = AccessSiteSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = AccessSiteAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AccessSiteRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return AccessSiteLive.objects.get(pk=pk)
        except AccessSiteLive.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = AccessSiteAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = AccessSiteAPISerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class TemporaryAccessMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = TemporaryAccessMasterLive.objects.all()
        serializer = TemporaryAccessMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kjdslkajlk")
        data = request.data.copy()
        print("=datmnnjjjjjmma=", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = TemporaryAccessMasterAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("=serializer.errors=", serializer.errors)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TemporaryAccessMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return TemporaryAccessMasterLive.objects.get(pk=pk)
        except TemporaryAccessMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = TemporaryAccessMasterAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = TemporaryAccessMasterAPISerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class DialysisDurationListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DialysisDurationLive.objects.all()
        print("kdkalllk", records)
        serializer = DialysisDurationSerializer(records, many=True)
        return Response(serializer.data)


class WeeklyFrequencyListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = WeeklyFrequencyLive.objects.all()
        print("kdkallllllk", records)
        serializer = WeeklyFrequencySerializer(records, many=True)
        return Response(serializer.data)


class DialysateTypeList(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DialysateTypeLive.objects.all()
        print("kdkalllk", records)
        serializer = DialysateTypeLiveSerializer(records, many=True)
        return Response(serializer.data)


class IsoUfListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = IsoUf.objects.all()
        serializer = IsoUfSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = IsoUfAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IsoUfRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return IsoUf.objects.get(pk=pk)
        except IsoUf.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = IsoUfAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = IsoUfAPISerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


# master_api/temporaryaccessmaster/
# master/accesssite/
# master_api/permanentaccessmasterlive/
# master_api/heparintypelive/
# master/dialysatetype_list/
# pharmacy/clinicalordepartment/
# pharmacy/visittyoemaster/


# maniii


# List and Create ICD10 records
class ICD10MasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = ICD10Master.objects.filter(is_deactivate=False, branch=branch)
        serializer = ICD10MasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id  # Set logged-in user
        data["branch_id"] = request.user.branch

        serializer = ICD10MasterSerializer(data=data)
        if serializer.is_valid():
            obj = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ICD10Master",
                object_id=obj.id,
                description=f"ICD10 Created: {obj.code} - {obj.description}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Retrieve, Update, Delete ICD10 record
class ICD10MasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return ICD10Master.objects.get(pk=pk)
        except ICD10Master.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = ICD10MasterSerializer(record)
            return Response(serializer.data)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data["updated_by"] = request.user.id

            serializer = ICD10MasterSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                obj = serializer.save()
                print("===obj===", obj)
                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="ICD10Master",
                    object_id=obj.id,
                    description=f"ICD10 Updated:",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            code = record.code
            desc = record.description

            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="ICD10Master",
                object_id=pk,
                description=f"ICD10 Deleted: {code} - {desc}",
                user=request.user,
            )

            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)


from django.utils.dateparse import parse_date


class VisitDiagnosisReportView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from_date = request.query_params.get("from_date")
        to_date = request.query_params.get("to_date")
        diagnosis_type = request.query_params.get("diagnosis_type")
        icd_code = request.query_params.get("icd_code")
        title = request.query_params.get("title")
        print(
            "00000000------",
            title,
            from_date,
            to_date,
            diagnosis_type,
            icd_code,
        )

        records = VisitDiagnosis.objects.all()
        if from_date:
            parsed_from = parse_date(from_date)
            if parsed_from:
                records = records.filter(diagnosed_on__date__gte=parsed_from)
        if to_date:
            parsed_to = parse_date(to_date)
            if parsed_to:
                records = records.filter(diagnosed_on__date__lte=parsed_to)
        if diagnosis_type:
            records = records.filter(diagnosis_type__iexact=diagnosis_type)
        if icd_code:
            records = records.filter(icd_code__code__icontains=icd_code)
        if title:
            records = records.filter(icd_code__title__icontains=title)

        serializer = VisitDiagnosisReportSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class DialysisDischargeMedicineListCreateView(APIView):
    """
    GET: list all discharge medicines for a visit_id (visit_id in URL)
    POST: create a new discharge medicine (expects JSON or form-data)
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("🔎 list discharge meds for visit_id:", visit_id)
        records = DialysisDishchargeMedicine.objects.filter(visit_id_id=visit_id)
        print("➡️ records:", records)
        serializer = DialysisDishchargeMedicineSerializerview(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("📥 Received discharge medicine data:", request.data)
        data = request.data.copy()
        serializer = DialysisDishchargeMedicineSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("✅ Saved discharge medicine:", serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("❌ Serializer errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialysisDischargeMedicineDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        print("🔎 list the discharge meds for visit_id:", pk)
        records = DialysisDishchargeMedicine.objects.filter(visit_id_id=pk)
        print("➡️ records:", records)
        serializer = DialysisDishchargeMedicineSerializerview(records, many=True)
        return Response(serializer.data)


class DialysisDischargeMedicineRetrieveUpdateDestroyView(APIView):
    """
    GET/PUT/DELETE for a single discharge medicine by pk (id)
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return DialysisDishchargeMedicine.objects.get(pk=pk)
        except DialysisDishchargeMedicine.DoesNotExist:
            return None

    def get(self, request, pk):
        print("🔎 retrieve discharge medicine pk:", pk)
        obj = self.get_object(pk)
        if obj:
            serializer = DialysisDishchargeMedicineSerializer(obj)
            print("📤 Retrieved:", serializer.data)
            return Response(serializer.data)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        print("=record==", record)
        if record:
            data = request.data.copy()
            print("==record==", data)
            # data['updated_by'] = request.user.id

            # print("📝 update discharge medicine pk:", pk, "payload:", request.data)
            # obj = get_object_or_404(DialysisDishchargeMedicine, pk=pk)
            serializer = DialysisDishchargeMedicineUpdateSerializer(record, data=data)
            if serializer.is_valid():
                serializer.save()
                print("✅ Updated:", serializer.data)
                return Response(serializer.data)
            print("❌ Update errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        print("🗑 delete discharge medicine pk:", pk)
        obj = self.get_object(pk)
        if obj:
            obj.delete()
            print("✅ Deleted.")
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)


class DialysisPrescriptionListCreateView(APIView):
    """
    GET: List all prescriptions for a visit_id (URL)
    POST: Create a new prescription (expects JSON or form-data)
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("🔎 list prescriptions for visit_id:", visit_id)
        records = DialysisPrescription.objects.filter(
            visit_id_id=visit_id,
        )
        print("➡️ records:", records)
        serializer = DialysisPrescriptionSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("📥 Received prescription data:", request.data)
        data = request.data.copy()
        serializer = DialysisPrescriptionSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("✅ Saved prescription:", serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("❌ Serializer errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DialysisPrescriptionDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        print("🔎 list the prescriptions for visit_id:", pk)
        records = DialysisPrescription.objects.filter(visit_id_id=pk)
        print("➡️ records:", records)
        serializer = DialysisPrescriptionSerializer(records, many=True)
        return Response(serializer.data)


class DialysisPrescriptionRetrieveUpdateDestroyView(APIView):
    """
    GET/PUT/DELETE a single prescription by pk
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return DialysisPrescription.objects.get(pk=pk)
        except DialysisPrescription.DoesNotExist:
            return None

    def get(self, request, pk):
        print("🔎 retrieve pkkkkrescription pk:", pk)
        obj = self.get_object(pk)
        if obj:
            serializer = DialysisPrescriptionSerializer(obj)
            print("📤 Retriekkkkved:", serializer.data)
            return Response(serializer.data)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        print("📝 update prescllllription pk:", pk, "payload:", request.data)
        record = self.get_object(pk)
        print("=recllllord==", record)
        if record:
            data = request.data.copy()
            # data['updated_by'] = request.user.id  # Assuming you want to set the user
            # obj = get_object_or_404(DialysisPrescription, pk=pk)
            serializer = DialysisPrescriptionSerializerUpdate(record, data=data)
            if serializer.is_valid():
                serializer.save()
                print("✅ Updatelllld:", serializer.data)
                return Response(serializer.data)
            print("❌ Update errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        print("🗑 delete prescription pk:", pk)
        obj = self.get_object(pk)
        if obj:
            obj.delete()
            print("✅ Deleted.")
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)


class PostDischargeMedicineListCreateView(APIView):
    """
    GET: list all post discharge meds for a visit_id (visit_id in URL)
    POST: create a new post discharge medicine (expects JSON or form-data)
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("🔎 list post discharge meds for visit_id:", visit_id)
        records = PostDialysisDishchargeMedicine.objects.filter(visit_id_id=visit_id)
        print("➡️ records:", records)
        serializer = PostDialysisDishchargeMedicineSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("📥 Received post discharge medicine data:", request.data)
        data = request.data.copy()
        serializer = PostDialysisDishchargeMedicineSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("✅ Saved post discharge medicine:", serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("❌ Serializer errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostDischargeMedicineRetrieveDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        print("🔎 list the post discharge meds for visit_id:", pk)
        records = PostDialysisDishchargeMedicine.objects.filter(visit_id_id=pk)
        print("➡️ records:", records)
        serializer = PostDialysisDishchargeMedicineSerializerview(records, many=True)
        return Response(serializer.data)


class PostDischargeMedicineRetrieveUpdateDestroyView(APIView):
    """
    GET/PUT/DELETE a single post discharge medicine by pk
    """

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            print("🔍 Fetching records for visit_id:", pk)
            return PostDialysisDishchargeMedicine.objects.get(pk=pk)
        except PostDialysisDishchargeMedicine.DoesNotExist:
            return None

    # def get_object(self, pk):
    #     return PostDialysisDishchargeMedicine.objects.filter(pk=pk).first()

    def get(self, request, pk):
        print("🔎 retrieve post discharge med pk:", pk)
        obj = self.get_object(pk)
        if obj:
            serializer = PostDialysisDishchargeMedicineSerializer(obj)
            print("📤 Retrieved:", serializer.data)
            return Response(serializer.data)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        print("📝 update post discharge med pk:", pk, "payload:", request.data)
        record = self.get_object(pk)
        print("=recllllord==", record)
        if record:
            data = request.data.copy()
            serializer = PostDialysisDishchargeMedicineSerializerUpdate(
                record, data=data
            )
            if serializer.is_valid():
                serializer.save()
                print("✅ Updated:", serializer.data)
                return Response(serializer.data)
            print("❌ Update errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        print("🗑 delete post discharge med pk:", pk)
        obj = self.get_object(pk)
        if obj:
            obj.delete()
            print("✅ Deleted.")
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
