from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from mainapp.id_configure import *
from registration.script import *

from django.shortcuts import render, get_object_or_404
from rest_framework_simplejwt.tokens import AccessToken
from datetime import timedelta
from django.utils import timezone
from .serializers import *
from .models import *


class DialysisPatientListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        # Filter only patients with visit_type = 'Dialysis' and not deactivated
        records = PatientVisitMainsLive.objects.filter(
            visit_type__visit_type__iexact="Dialysis",
            is_deactivate=False,
            branch=branch,
        )
        print("===dialysisrecords==", records)
        serializer = PatientVisitMainsLiveSerializers(records, many=True)
        return Response(serializer.data)


class DialysisPatientDetailsListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        # Filter only patients with visit_type = 'Dialysis' and not deactivated
        # records = PatientVisitMainsLive.objects.filter(visit_id__visit_id=visit_id,is_deactivate=False)
        records = PatientVisitMainsLive.objects.filter(
            visit_id=visit_id, is_deactivate=False
        )

        print("===dialyecords==", records)
        serializer = PatientVisitMainsLiveSerializers(records, many=True)
        return Response(serializer.data)


class TemporaryAccessMastersListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):

        records = TemporaryAccessLive.objects.filter(visit_id__visit_id=visit_id)
        print("=fakccess Records ===", records)
        serializer = TemporaryAccessMasSerializer(records, many=True)
        print("uukkkjjjjjjjjjjuuuu", serializer.data)
        return Response(serializer.data)


class PermanentAccessList1FinalCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("thefdjlks ", visit_id)
        records = PermanentAccessLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        )
        print("===Permanentsklajlkd==", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = PermanentAccessLivesSerializer(records, many=True)
        print("uukkkuuuu", serializer.data)
        return Response(serializer.data)


class TemporaryAccessMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):

        records = TemporaryAccessLive.objects.filter(visit_id=visit_id)
        print("=== Temporary Access Records ===", records)
        serializer = TemporaryAccessMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kjdslkajlk")
        data = request.data.copy()
        print("=datmnnjjjjjmma=", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = TemporaryAccessMasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("=serializer.errors=", serializer.errors)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TemporaryAccessMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            print("hhhhhhsuhdsu", code)
            return TemporaryAccessLive.objects.filter(visit_id_id=code)
        except TemporaryAccessLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        print("rtyuio", records)
        if records:
            serializer = TemporaryAccessMasterSerializer(records, many=True)
            print("dfghjklsuh", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = TemporaryAccessMasterSerializer(records, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        print("==code=check=", code)
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class TemporaryAccessMasterRetrieveUpdateDestroyViews(APIView):
    permission_classes = [IsAuthenticated]

    # GET all records for a visit
    def get_records(self, code):
        try:
            data = TemporaryAccessLive.objects.get(code=code)
            return data
        except TemporaryAccessLive.DoesNotExist:
            return None

    # DELETE single record by code
    def get_object(self, code):
        return TemporaryAccessLive.objects.filter(code=code).first()

    def get(self, request, code):
        records = self.get_records(code)
        print("==data==", records)
        if records:
            serializer = TemporaryAccessMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            data = request.data.copy()
            print("datakjalkja", data)
            data["updated_by"] = request.user.id
            serializer = TemporaryAccessMasterSerializer(
                record, data=data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("sklaklsajk", serializer.error)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        print("kdjkaljka")
        record = self.get_object(code)
        print("recorddeltete", record)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


class PermanentAccessList1CreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("the code ois ", visit_id)
        records = PermanentAccessLive.objects.filter(
            visit_id_id=visit_id, is_deactivate=False
        )
        print("===PermanentAccessLivedsklajlkd==", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        serializer = PermanentAccessLivesSerializer(records, many=True)
        print("uukkkuuuu", serializer.data)
        return Response(serializer.data)


class TemporaryAccessList1CreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("theakjdkjsakc ", visit_id)
        # records = TemporaryAccessLive.objects.all()
        # print('===temporaorkkkdsklajlkd==',records)
        records = TemporaryAccessLive.objects.filter(
            visit_id_id=visit_id, is_deactivate=False
        )
        print("===temporarckkds==", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = TemporaryAccessMasterSerializer(records, many=True)
        print("uuuuuuuuu", serializer.data)
        return Response(serializer.data)


class PermanentAccessListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PermanentAccessLive.objects.all()
        print("===PermanentAccessLive==", records)
        serializer = PermanentAccessLivesSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kjdslkajlk")
        data = request.data.copy()
        print("=datmnmma=", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = PermanentAccessLivesapiSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("=serzer.errors=", serializer.errors)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serizer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PermanentAccessRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            print("hhiiiisu", code)
            return PermanentAccessLive.objects.filter(visit_id_id=code)
        except PermanentAccessLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        print("rtyusakaskio", records)
        if records:
            serializer = PermanentAccessLivesSerializer(records, many=True)
            print("dfghjdsakjkaklsuh", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = PermanentAccessLivesSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        print("==codelede==", code)
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PermanentAccessRetrieveUpdateDestroyViews(APIView):
    permission_classes = [IsAuthenticated]

    # ✅ Common function to get records
    def get_records(self, code):
        try:
            data = PermanentAccessLive.objects.get(code=code)
            # visit_id_id based filter (returns queryset)
            return data
        except PermanentAccessLive.DoesNotExist:
            return None

    def get_object(self, code):
        return PermanentAccessLive.objects.filter(code=code).first()

    # ✅ GET - all records for visit_id
    def get(self, request, code):
        records = self.get_records(code)
        print("==datakjkj==", records)
        if records:
            serializer = PermanentAccessLivesSerializer(records)
            return Response(serializer.data)
        return Response(
            {"detail": "No records found"}, status=status.HTTP_404_NOT_FOUND
        )

    # ✅ PUT - update single record (based on record code)
    def put(self, request, code):
        print("dajlkajdksljk")
        record = self.get_object(code)
        if record:
            data = request.data.copy()
            print("datakjallllkja", data)
            data["updated_by"] = request.user.id
            serializer = PermanentAccessLivesSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("sklaklkkkksajk", serializer.error)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    # ✅ DELETE - delete single record by its code
    def delete(self, request, code):
        try:
            record = PermanentAccessLive.objects.get(code=code)
            record.delete()
            return Response(
                {"detail": "Record deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        except PermanentAccessLive.DoesNotExist:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            print("Error:", e)
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class PrescriptionDialysisdetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        try:
            print("code", code)
            # Fetch data from all related models by visit_id
            visit_main = PatientVisitMainsLive.objects.filter(
                code=code, is_deactivate=False
            ).last()
            print("visit_main", visit_main)
            print("visit_main", type(visit_main))
            if visit_main:
                uhid = visit_main.uhid
                print("uhid:", uhid)

            visit_info = PatientsRegistrationsAllInOneLive.objects.filter(
                uhid=uhid, is_deactivate=False
            )
            print("visit_info", visit_info)

            # Serialize each dataset
            visit_main_ser = PatientVisitMainsLiveSerializers(visit_main).data
            print("visit_main_ser", visit_main_ser)

            visit_info_ser = PatientsRegistrationsAllInOneLiveSerializer(
                visit_info, many=True
            ).data
            print("visit_info_ser", visit_info_ser)

            # infra_ser = IntraDialysisPerHourInputLiveSerializer(infra, many=True).data
            # print("infra_ser",infra_ser)
            # pre_ser = PreDialysisDetailsLiveSerializer(pre, many=True).data
            # print("pre_ser",pre_ser)

            # Group all data by visit_id
            response_data = {
                "visit_id": code,
                "patient_registration": visit_info_ser,
                "visit_main": visit_main_ser,
                # "intra_dialysis": infra_ser,
                # "pre_dialysis": pre_ser,
            }

            return Response(response_data, status=status.HTTP_200_OK)

        except Exception as e:
            print("Error in PrescriptionDialysisdetailView:", e)
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class PrescriptionDialysisView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        print("kjdslkajlk")
        data = request.data.copy()
        print("=datmnmma=", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user

        value = PatientVisitMainsLive.objects.filter(code=data["visit_id"]).update(
            dialysis_status="Prepared"
        )
        print("the value of the avlie is ", value)
        serializer = PrescriptionDialysisLivesSerializerFully(data=data)
        if serializer.is_valid():
            print("Serializer validated data:", serializer.validated_data)
            instance = serializer.save()
            print("=serzer.errors=", serializer.errors)
            print("=instance.errors=", instance)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serizer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PrescriptionDialysisUpdate(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return TemporaryAccessLive.objects.get(code=code)
        except TemporaryAccessLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = TemporaryAccessMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        print("codellllllllll", code)
        records = self.get_object(code)
        print("recordskkkkkkkkkkkkk", records)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PrescriptionPermanantDialysisView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PermanentAccessLive.objects.get(code=code)
        except PermanentAccessLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PermanentAccessLivesSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        print("codellllllllll", code)
        records = self.get_object(code)
        print("recorddddddiiii", records)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PreDialysisAssessmentListCreateShow(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        print("djkajkaj")
        visit_id = code
        print("visit_idkkkkk", visit_id)
        records = PreDialysisAssessmentLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        )
        print("recordsajkjkjlk", records)
        serializer = PreDialysisAssessmentLiveSerializer(records, many=True)
        return Response(serializer.data)


class PreDialysisAssessmentListCreateUpdate(APIView):

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return PreDialysisAssessmentLive.objects.get(pk=pk)
        except PreDialysisAssessmentLive.DoesNotExist:
            return None

    def put(self, request, pk):
        data = request.data.copy()
        data["branch"] = request.user.branch.id
        record = self.get_object(pk)
        print("recordkkkkk", record)
        if record:
            serializer = PreDialysisAssessmentLiveSerializer(record, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print(serializer.errors)
            print
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PreDialysisAssessmentListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PreDialysisAssessmentLive.objects.filter(is_deactivate=False)
        serializer = PreDialysisAssessmentLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kjdslkaj", request.data)
        data = request.data.copy()
        # if not data.get('code'):
        data["code"] = generate_random_id("PDA")
        data["branch"] = request.user.branch.id
        serializer = PreDialysisAssessmentLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializer.errors=", serializer.errors)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PreDialysisAssessmentRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return PreDialysisAssessmentLive.objects.get(pk=pk)
        except PreDialysisAssessmentLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PreDialysisAssessmentLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):

        record = self.get_object(pk)

        if record:
            serializer = PreDialysisAssessmentLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print(serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PreEquipPreparationPreDialysisListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PreEquipPreparationPreDialysisLive.objects.filter(is_deactivate=False)
        serializer = PreEquipPreparaPreDialysisLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data  # this is a list now
        print("===data===", data)

        # ✅ Ensure data is a list
        if not isinstance(data, list):
            return Response(
                {"error": "Expected a list of objects"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # ✅ Add code for each item if missing
        for item in data:
            if not item.get("code"):
                item["code"] = generate_random_id("PEPD")

        # ✅ Pass list to serializer with many=True
        serializer = PreEquipPreparaPreDialysisLiveSerializer(data=data, many=True)

        if serializer.is_valid():
            instances = serializer.save()
            return Response(
                PreEquipPreparaPreDialysisLiveSerializer(instances, many=True).data,
                status=status.HTTP_201_CREATED,
            )

        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PreEquipPreparationPreDialysisRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return PreEquipPreparationPreDialysisLive.objects.get(pk=pk)
        except PreEquipPreparationPreDialysisLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PreEquipPreparaPreDialysisLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PreEquipPreparaPreDialysisLiveSerializer(
                record, data=request.data
            )
            if serializer.is_valid():
                instance = serializer.save()
                if "pre_equip_name" in request.data:
                    instance.pre_equip_name.set(request.data["pre_equip_name"])
                return Response(serializer.data)
            print(serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PreDialysisDetailsListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PreDialysisDetailsLive.objects.filter(is_deactivate=False)
        serializer = PreDialysisDetailsLivesSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()
        print("=== Incoming Data ===", data)

        # Auto generate code
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id
        value = PatientVisitMainsLive.objects.filter(code=data["visit_id"]).update(
            dialysis_status="In Progress"
        )
        print("the value of the avlie is ", value)

        serializer = PreDialysisDetailsLivesSerializer(data=data)
        # print("=== Serializer iiiiInitialized ===", serializer)
        if serializer.is_valid():
            serializer.save()
            print("=== Serializer Saved ===")
            return Response(
                {"status": "success", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )

        else:
            print("=== Serializer Errors ===", serializer.errors)

            return Response(
                {"status": "error", "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )


class PreDialysisDetailsRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PreDialysisDetailsLive.objects.get(code=code, is_deactivate=False)
        except PreDialysisDetailsLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = PreDialysisDetailsLivesSerializer(record)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if record:
            data = request.data.copy()
            serializer = PreDialysisDetailsLivesSerializer(
                record, data=data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        record = self.get_object(code)
        if record:
            # Soft delete (recommended)
            record.is_deactivate = True
            record.save()
            return Response(
                {"message": "Record deactivated successfully"},
                status=status.HTTP_200_OK,
            )
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import AccessSiteInfectionLive
from .serializers import AccessSiteInfectionLiveSerializer
from rest_framework.permissions import IsAuthenticated


class AccessSiteInfectionListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]  # admin can be added if needed

    def get(self, request):
        records = AccessSiteInfectionLive.objects.filter(is_deactivate=False)
        serializer = AccessSiteInfectionLiveSerializer(records, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data.copy()
        serializer = AccessSiteInfectionLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"status": "success", "data": serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {"status": "error", "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class AccessSiteInfectionRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return AccessSiteInfectionLive.objects.get(code=code)
        except AccessSiteInfectionLive.DoesNotExist:
            return None

    def get(self, request, code):
        obj = self.get_object(code)
        if not obj:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = AccessSiteInfectionLiveSerializer(obj)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, code):
        obj = self.get_object(code)
        if not obj:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = AccessSiteInfectionLiveSerializer(
            obj, data=request.data, partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"status": "success", "data": serializer.data},
                status=status.HTTP_200_OK,
            )
        return Response(
            {"status": "error", "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, code):
        obj = self.get_object(code)
        if not obj:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        obj.is_deactivate = True
        obj.save()
        return Response(
            {"status": "success", "message": "Deleted successfully"},
            status=status.HTTP_200_OK,
        )


class PostDialysisDischargeSheetListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PostDialysisDischargeSheetLive.objects.all()
        print("recordsklajkllslka", records)
        serializer = PostDialysisDischargeSheetsSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("dataaklsajk", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = PostDialysisDischargeSheetsSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostDialysisDischargeSheetRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, visit_id):
        try:
            return PostDialysisDischargeSheetLive.objects.filter(
                visit_id_id=visit_id
            ).last()
        except PostDialysisDischargeSheetLive.DoesNotExist:
            return None

    def get(self, request, visit_id):
        records = self.get_object(visit_id)
        print("recordskaklsajk", records)
        if records:
            serializer = PostDialysisDischargeSheetsSerializer(records)
            print("checksheeet", serializer)
            return Response(serializer.data)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, visit_id):
        records = self.get_object(visit_id)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = PostDialysisDischargeSheetsSerializer(
                records, data=request.data
            )
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, visit_id):
        records = self.get_object(visit_id)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PrescriptionDialysisFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("prekc ", visit_id)

        records = PrescriptionDialysisLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        ).last()
        print("prekrecords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = PrescriptionDialysisLivesSerializer(records)
        print("uuuuuuuuu", serializer.data)
        return Response(serializer.data)


# class PresAssesmentFinalView(APIView):
#     def get(self, request ,visit_id):
#         print('prekkkkkc ',visit_id)

#         records = PreDialysisAssessmentLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         print('precords',records)
#         if records is None:
#             return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
#         serializer = PreDialysisAssessmentLiveSerializer(records)
#         print('ucheckuu',serializer.data)
#         return Response(serializer.data)


class PresDialysisFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("preidakc ", visit_id)

        records = PreDialysisDetailsLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        ).last()
        print("prediacords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = PreDialysisDetailsLiSerializer(records)
        print("prediakuu", serializer.data)
        return Response(serializer.data)


class AddDrugsDialysisListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        """List all Add Drugs records by visit ID"""
        records = AddDrugsDialysisLive.objects.filter(
            visit_id=visit_id, is_deactivate=False
        )
        print("=== Add Drugs Records ===", records)
        serializer = AddDrugsDialysisSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        """Create a new Add Drug record"""
        print("📥 Received Add Drugs Data:", request.data)
        data = request.data.copy()

        # Generate unique code prefix DRG
        data["code"] = generate_random_id("DRG")
        print("🔹 Generated Code:", data["code"])

        serializer = AddDrugsDialysisSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print("✅ Drug Record Saved:", serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("❌ Serializer Errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AddDrugsDialysisRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_records(self, code):
        try:
            print("🔍 Fetching records for visit_id:", code)
            return AddDrugsDialysisLive.objects.filter(visit_id_id=code)
        except AddDrugsDialysisLive.DoesNotExist:
            return None

    def get_object(self, code):
        return AddDrugsDialysisLive.objects.filter(code=code).first()

    def get(self, request, code):
        """Retrieve records by visit_id"""
        records = self.get_records(code)
        print("📋 Retrieved Records for code", code, ":", records)
        if records:
            serializer = AddDrugsDialysisSerializer(records, many=True)
            print("📤 Retrieved Records:", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        """Update an Add Drug record"""
        print("📝 Updating Add Drugs for:", code)
        try:
            record = AddDrugsDialysisLive.objects.get(code=code)
        except AddDrugsDialysisLive.DoesNotExist:
            return Response(
                {"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = AddDrugsDialysisSerializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            print("✅ Updated Successfully:", serializer.data)
            return Response(serializer.data)
        print("❌ Update Errors:", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        print("kdjkaljka")
        record = self.get_object(code)
        print("recorddeltete", record)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)

    # def delete(self, request, code):
    #     """Soft delete (set is_deactivate=True)"""
    #     print('🗑️ Deactivating Add Drug with code:', code)
    #     try:
    #         record = AddDrugsDialysisLive.objects.get(code=code)
    #     except AddDrugsDialysisLive.DoesNotExist:
    #         return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    #     record.is_deactivate = True
    #     record.save()
    #     print('✅ Record deactivated successfully')
    #     return Response({"message": "Record deactivated successfully"}, status=status.HTTP_204_NO_CONTENT)


class AddDrugsDialysisRetrieveUpdatesDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return AddDrugsDialysisLive.objects.get(code=code)

    def get(self, request, code):
        """Retrieve records by visit_id"""
        records = self.get_object(code)
        print("📋 Retrieved Records for code", code, ":", records)
        if records:
            serializer = AddDrugsDialysisSerializer(records)
            print("📤 Retrieved Records:", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        print("📝 Updating Add Drugs for:", code)
        record = self.get_object(code)
        print("recordllllllll", record)
        if record:
            data = request.data.copy()
            print("datakjalkja", data)
            data["updated_by"] = request.user.id
            serializer = AddDrugsDialysisSerializer(record, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                print("✅ Updated Successfully:", serializer.data)
                return Response(serializer.data)
            print("❌ Update Errors:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        print("kdjkaljka")
        record = self.get_object(code)
        print("recorddeltete", record)
        if record:
            record.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

        return Response(status=status.HTTP_404_NOT_FOUND)


def get_pre_dialysis_assessment(request, visit_id):

    try:
        assessment = PreDialysisAssessmentLive.objects.filter(visit_id=visit_id).first()
        if assessment:
            serializer = PreDialysisAssessmentLiveSerializer(assessment)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(
                {"message": "No data found"}, status=status.HTTP_404_NOT_FOUND
            )
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PostEquipPreparationMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("dkkkkkkk", request.data)
        records = PostEquipPreparationMasterLive.objects.all()
        print("recordsklajkllslka", records)
        serializer = PostEquipPreparationMasterAPISerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = PostEquipPreparationMasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostEquipPreparationMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return PreEquipPreparationMasterLive.objects.get(pk=pk)
        except PreEquipPreparationMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PostEquipPreparationMasterAPISerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = PostEquipPreparationMasterSerializer(records, data=data)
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


class PostEquipPreparationListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print("dkkkkkkkkkk", request.data)
        records = PostEquip_preparationLive.objects.all()
        print("recordsklajkllslka", records)
        serializer = PostEquipPreparationSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kjdjjjppjsjlk")
        data = request.data.copy()
        print("=jjjjmppma=ooo", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = PostEquipPreparationAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serialttizkkkkerkkkk.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostEquipPreparationRetrieveDestroyView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, code):
        print("djkajkaj")
        visit_id = code
        print("visit_idkkkkk", visit_id)
        records = PostEquip_preparationLive.objects.filter(
            visit_id=visit_id, is_deactivate=False
        )
        print("recordsajkjkjlk", records)
        serializer = PostEquipPreparationSerializer(records, many=True)
        return Response(serializer.data)


class PostEquipPreparationRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return PostEquip_preparationLive.objects.get(code=code)
        except PostEquip_preparationLive.DoesNotExist:
            return None

    def put(self, request, code):
        data = request.data.copy()
        data["code"] = code
        data["branch"] = request.user.branch.id
        record = self.get_object(code)
        print("recordkkkkk", record)
        if record:

            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = PostEquipPreparationAPISerializer(record, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            print("serilkjlkjlk", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class SessionNoteListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = SessionNoteLive.objects.all()
        serializer = SessionNoteSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kjdsjlk")
        data = request.data.copy()
        print("=datmnnjjjjjmma=ooo", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = SessionNoteAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SessionNoteRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, visit_id):
        try:
            print("kdjkdka", visit_id)
            return SessionNoteLive.objects.filter(visit_id_id=visit_id)
        except SessionNoteLive.DoesNotExist:
            return None

    def get(self, request, visit_id):
        records = self.get_object(visit_id)
        print("dkklllak", records)
        if records:
            serializer = SessionNoteSerializer(records, many=True)
            print("checkbox", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = SessionNoteAPISerializer(records, data=data)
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


class IntraDialysisPerHourInputListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = IntraDialysisPerHourInputLive.objects.all()
        serializer = IntraDialysisPerHourInputLivesSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("kjdjjjjsjlk")
        data = request.data.copy()
        print("=jjjjmma=ooo", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id

        serializer = IntraDialysisPerHourInputLivesSerializerviews(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializerkkkk.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IntraDialysisPerHourInputRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, visit_id):
        try:
            print("kdjkdka", visit_id)
            return IntraDialysisPerHourInputLive.objects.filter(visit_id_id=visit_id)
        except IntraDialysisPerHourInputLive.DoesNotExist:
            return None

    def get(self, request, visit_id):
        records = self.get_object(visit_id)
        print("dkkllld33333ak", records)
        if records:
            serializer = IntraDialysisPerHourInputLivesSerializer(records, many=True)
            print("checkkkkbox", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        """
        pk here is the visit_id (matching your existing pattern).
        This will attempt to update all records in the queryset.
        If you want to update a single instance by primary key, change logic accordingly.
        """
        qs = self.get_object(pk)
        if not qs.exists():
            return Response(status=status.HTTP_404_NOT_FOUND)

        # If updating a specific hourly-record you should supply 'code' or use detail endpoint.
        # Here we handle bulk-update only if you intend to update one object: take the first.
        instance = qs.first()

        data = request.data.copy()
        serializer = IntraDialysisPerHourInputLivesSerializerviews(
            instance, data=data, partial=False
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        qs = self.get_object(pk)
        if qs.exists():
            qs.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)


class PostDialysisDischargeSheetSingleView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        record = PostDialysisDischargeSheetLive.objects.filter(visit_id=visit_id).last()
        print("djlkakljsalkrecord", record)
        if not record:
            return Response(
                {"detail": "No discharge record found for visit."}, status=404
            )

        serializer = PostDialysisDischargeSheetLiveSerializer(record)
        return Response(serializer.data)


class PostDialysisDischargeSheetCreateLive(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = PostDialysisDischargeSheetLive.objects.all()
        serializer = PostDialysisDischargeSheetLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("sessippppppppppponjlk")
        data = request.data.copy()
        print("=dreqmmjjjja=ooo", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user

        value = PatientVisitMainsLive.objects.filter(code=data["visit_id"]).update(
            dialysis_status="Discharged"
        )
        print("the value of the avlie is ", value)
        serializer = PostDialysisDischargeSheetLiveViewSerializer(data=data)
        if serializer.is_valid():
            data = serializer.save()
            visit_id = data.visit_id

            dialysis_med = DialysisDishchargeMedicine.objects.filter(visit_id=visit_id)
            for record in dialysis_med:
                record.main_id_id = data.pk
                record.save()

            prescription_med = DialysisPrescription.objects.filter(visit_id=visit_id)
            for record in prescription_med:
                record.main_id_id = data.pk
                record.save()

            post_med = PostDialysisDishchargeMedicine.objects.filter(visit_id=visit_id)
            for record in post_med:
                record.main_id_id = data.pk
                record.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializeppppr.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostDialysisDischargeSheetLiveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            print("suhdsu", code)
            return PostDialysisDischargeSheetLive.objects.filter(visit=code)
        except PostDialysisDischargeSheetLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        print("ruuuuio", records)
        if records:
            serializer = PostDialysisDischargeSheetLiveSerializer(records, many=True)
            print("dluh", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = PostDialysisDischargeSheetLiveViewSerializer(
                records, data=data
            )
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


class IncidentListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = IncidentLive.objects.all()
        serializer = IncidentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("sessionjlk")
        data = request.data.copy()
        print("=dreqmma=ooo", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user
        serializer = IncidentAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializer.errors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IncidentRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            print("suhdsu", code)
            return IncidentLive.objects.filter(visit=code)
        except IncidentLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        print("ruuuuio", records)
        if records:
            serializer = IncidentSerializer(records, many=True)
            print("dluh", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = IncidentAPISerializer(records, data=data)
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


class IntraDialysisLiveCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = IntraDialysisNewLive.objects.all()
        serializer = IntraDialysisNewSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("sessikkkonjlk")
        data = request.data.copy()
        print("=dreqppppmma=ooo", data)
        data["code"] = generate_random_id("ABC")
        data["created_by"] = request.user.id  # Assuming you want to set the user

        value = PatientVisitMainsLive.objects.filter(code=data["visit_id"]).update(
            dialysis_status="Completed"
        )
        print("the value of the avlie is ", value)
        serializer = IntraDialysisNewAPISerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("=serializer.kkkkerrors=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IntraDialysisLiveRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            print("suhdsu", code)
            return IntraDialysisNewLive.objects.filter(visit=code)
        except IntraDialysisNewLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        print("ruuuuio", records)
        if records:
            serializer = IntraDialysisNewSerializer(records, many=True)
            print("dluh", serializer.data)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data["updated_by"] = request.user.id  # Assuming you want to set the user
            serializer = IntraDialysisNewAPISerializer(records, data=data)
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


class IntraDialysisFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("prekc ", visit_id)

        records = IntraDialysisNewLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        ).last()
        print("prekrecords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = IntraDialysisNewSerializer(records)
        print("uuuuuuuuu", serializer.data)
        return Response(serializer.data)


class SessionNotesFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("prekc ", visit_id)

        records = SessionNoteLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        )
        print("sessionkrecords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = SessionNoteSerializer(records, many=True)
        print("uuuusessionuuuuu", serializer.data)
        return Response(serializer.data)


class IncidentFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("prekc ", visit_id)

        records = IncidentLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        )
        print("incidentrecords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = IncidentSerializer(records, many=True)
        print("uuuuincidentuuuuu", serializer.data)
        return Response(serializer.data)


class dialysismoniterFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("prekc ", visit_id)

        records = IntraDialysisPerHourInputLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        )
        print("dialysismoniterrecords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = IntraDialysisPerHourInputLivesSerializer(records, many=True)
        print("uuuuinciddialysismoniterrecordsentuuuuu", serializer.data)
        return Response(serializer.data)


class PostDialysisFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("dkpostakc ", visit_id)

        records = PostDialysisDetailsLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        ).last()
        print("ypostords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = PostDialysisDetailsLivesSerializer(records)
        print("postiakuu", serializer.data)
        return Response(serializer.data)


class drugFinalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("dkdrugtakc ", visit_id)

        records = AddDrugsDialysisLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        )
        print("ydrugords", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = AddDrugsDialysisSerializersview(records, many=True)
        print("drugakuu", serializer.data)
        return Response(serializer.data)


class dialysismoniter_view(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("dkmonitertakc ", visit_id)

        records = IntraDialysisPerHourInputLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        ).last()
        print("ymoniterrds", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = IntraDialysisPerHourInputLivesSerializer(records)
        print("dmoniterkuu", serializer.data)
        return Response(serializer.data)


# class postequipment_view(APIView):
#     def get(self, request ,visit_id):
#         print('dkmtakc ',visit_id)

#         records = PostEquip_preparationLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         print('yequiprrds',records)
#         if records is None:
#             return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
#         serializer = PostEquipPreparationAPISerializer(records)
#         print('dmoooookuu',serializer.data)
#         return Response(serializer.data)


class postequipmentmaster_view(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("dkmasterakc ", visit_id)

        records = PostEquipPreparationMasterLive.objects.all()
        print("masteruiprrds", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = PostEquipPreparationMasterLiveSerializerView(records, many=True)
        print("dmasterokuu", serializer.data)
        return Response(serializer.data)


class adddrugsdialysis_view(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        print("dkdrugserakc ", visit_id)

        records = AddDrugsDialysisLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        )
        print("mastedrugsprrds", records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = AddDrugsDialysisSerializer(records, many=True)
        print("dmasterdrugsokuu", serializer.data)
        return Response(serializer.data)


class postequipment_view(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, visit_id):
        master_items = PostEquipPreparationMasterLive.objects.all()

        selected_record = PostEquip_preparationLive.objects.filter(
            visit_id__visit_id=visit_id, is_deactivate=False
        ).last()

        if selected_record is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        # Selected M2M values (assuming many-to-many field = post_equips)
        selected_items = selected_record.post_preparation.all()

        selected_ids = set(selected_items.values_list("code", flat=True))
        print("selected_idskkkkk", selected_ids)

        final_response = []

        for master in master_items:
            final_response.append(
                {
                    "code": master.code,
                    "name": master.post_equip_name,
                    "selected": "Yes" if master.code in selected_ids else "No",
                }
            )
        print("dinalk", final_response)

        return Response(final_response)


# def get(self, request):
#         print('dkkkkkkk',request.data)
#         records = PostEquipPreparationMasterLive.objects.all()
#         print('recordsklajkllslka',records)
#         serializer = PostEquipPreparationMasterAPISerializer(records, many=True)
#         return Response(serializer.data)

# class DialysisEntireReport(APIView):
#     def get(self, request, visit_id):
#         # Fetch single-record objects (last) or querysets (list)
#         record_pre_assessment        = PreDialysisAssessmentLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_prescription_dialysis = PrescriptionDialysisLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_pre_details           = PreDialysisDetailsLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_add_drugs_single      = AddDrugsDialysisLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_intradialysis         = IntraDialysisNewLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_post_details          = PostDialysisDetailsLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_per_hour_input        = IntraDialysisPerHourInputLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_session_note          = SessionNoteLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_incident              = IncidentLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
#         record_discharge_sheet       = PostDialysisDischargeSheetLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()

#         # These are lists / multiple medicines/prescriptions
#         record_add_drugs_list        = AddDrugsDialysisLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False)
#         record_disharge_medicines    = DialysisDishchargeMedicine.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False)
#         record_prescriptions         = DialysisPrescription.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False)
#         record_post_disharge_meds    = PostDialysisDishchargeMedicine.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False)

#         # If *all* records are empty, return 404 (optional)
#         if not any([
#             record_pre_assessment,
#             record_prescription_dialysis,
#             record_pre_details,
#             record_add_drugs_single,
#             record_intradialysis,
#             record_post_details,
#             record_per_hour_input,
#             record_session_note,
#             record_incident,
#             record_discharge_sheet,
#             record_add_drugs_list.exists(),
#             record_disharge_medicines.exists(),
#             record_prescriptions.exists(),
#             record_post_disharge_meds.exists(),
#         ]):
#             return Response({"detail": "No records found for visit_id."}, status=status.HTTP_404_NOT_FOUND)

#         # Serialize (use many=True for querysets)
#         data = {
#             "pre_assessment": PreDialysisAssessmentLiveSerializer(record_pre_assessment).data if record_pre_assessment else None,
#             "prescription_dialysis": PrescriptionDialysisLivesSerializer(record_prescription_dialysis).data if record_prescription_dialysis else None,
#             "pre_details": PreDialysisDetailsLivesSerializer(record_pre_details).data if record_pre_details else None,
#             "add_drugs_single": AddDrugsDialysisSerializer(record_add_drugs_single).data if record_add_drugs_single else None,
#             "add_drugs_list": AddDrugsDialysisSerializer(record_add_drugs_list, many=True).data,
#             "intra_dialysis": IntraDialysisNewSerializer(record_intradialysis).data if record_intradialysis else None,
#             "post_details": PostDialysisDetailsLivesSerializer(record_post_details).data if record_post_details else None,
#             "per_hour_input": IntraDialysisPerHourInputLivesSerializer(record_per_hour_input).data if record_per_hour_input else None,
#             "session_note": SessionNoteSerializer(record_session_note).data if record_session_note else None,
#             "incident": IncidentSerializer(record_incident).data if record_incident else None,
#             "discharge_sheet": PostDialysisDischargeSheetSerializer(record_discharge_sheet).data if record_discharge_sheet else None,
#             "prescriptions": DialysisPrescriptionSerializer(record_prescriptions, many=True).data,
#             # "post_discharge_meds": PostDialysisDischargeMedicineSerializer(record_post_disharge_meds, many=True).data,
#         }
#         print("\n====== FINAL RESPONSE DATA ======")
#         print(data)
#         print("=================================\n")

#         return Response(data, status=status.HTTP_200_OK)
