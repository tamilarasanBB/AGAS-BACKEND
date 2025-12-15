from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, UpdateView, CreateView, DetailView
from .models import *
import requests
import json
from datetime import datetime, timedelta
from django.contrib import messages
from django.urls import resolve, reverse
import jwt
from django.contrib.auth import logout
from django.http.request import HttpRequest
from django.http.response import HttpResponseRedirect
from .api_serializers import *
from django.conf import settings
from Bbhimsv2_backend.utils import save_audit

class BloodComponentsDaysChoicesListCreateView(APIView):
    def get(self, request):
        records = BloodComponentsDaysChoices.objects.all()
        serializer = BloodComponentsDaysChoicesSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        serializer = BloodComponentsDaysChoicesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodComponentsDaysChoicesRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return BloodComponentsDaysChoices.objects.get(code=code)
        except BloodComponentsDaysChoices.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodComponentsDaysChoicesSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodComponentsDaysChoicesSerializer(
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


class BloodServiceMasterListCreateView(APIView):
    def get(self, request):
        branch = request.user.branch
        records = BloodServiceMasterLive.objects.filter(
            is_deactivate=False, branch=branch
        )
        serializer = BloodServiceMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        serializer = BloodServiceMasterLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodServiceMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return BloodServiceMaster.objects.get(code=code)
        except BloodServiceMaster.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodServiceMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodServiceMasterSerializer(records, data=request.data)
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


class DonorTypeMasterListCreateView(APIView):
    def get(self, request):
        records = DonorTypeMasterLive.objects.all()
        serializer = DonorTypeMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        serializer = DonorTypeMasterLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DonorTypeMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return DonorTypeMaster.objects.get(code=code)
        except DonorTypeMaster.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DonorTypeMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DonorTypeMasterSerializer(records, data=request.data)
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


class BloodComponentListCreateView(APIView):
    def get(self, request):
        records = BloodComponent.objects.all()
        serializer = BloodComponentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = BloodComponentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodComponentRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return BloodComponent.objects.get(code=code)
        except BloodComponent.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodComponentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodComponentSerializer(records, data=request.data)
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


class BloodComponentsMasterListCreateView(APIView):
    def get(self, request):
        records = BloodComponentsMaster.objects.all()
        serializer = BloodComponentsMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = BloodComponentsMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodComponentsMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return BloodComponentsMaster.objects.get(code=code)
        except BloodComponentsMaster.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodComponentsMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodComponentsMasterSerializer(records, data=request.data)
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



from datetime import datetime, timedelta


class BloodStockListCreateView(APIView):

    def get(self, request):
        branch=request.user.branch
        records = BloodStockLive.objects.filter(is_deactivate=False,branch=branch)
        serializer = BloodStockLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id
        data["expiry_date"] = (datetime.now() + timedelta(days=45)).date()

        serializer = BloodStockLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="BloodStock",
                object_id=instance.code,
                description=f"Blood stock created: {instance}",
                user=request.user
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodStockRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return BloodStockLive.objects.get(code=code)
        except BloodStockLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = BloodStockLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_data = str(record)  # customize if required

        serializer = BloodStockLiveSerializer(record, data=request.data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="BloodStock",
                object_id=code,
                description=f"Blood stock updated: {old_data} → {updated_instance}",
                user=request.user
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = str(record)

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="BloodStock",
            object_id=code,
            description=f"Blood stock deleted: {deleted_name}",
            user=request.user
        )

        return Response(status=status.HTTP_204_NO_CONTENT)



class CollectBloodEntryListCreateView(APIView):
    def get(self, request):
        records = CollectBloodEntry.objects.all()
        serializer = CollectBloodEntrySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = CollectBloodEntrySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CollectBloodEntryRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return CollectBloodEntry.objects.get(code=code)
        except CollectBloodEntry.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = CollectBloodEntrySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = CollectBloodEntrySerializer(records, data=request.data)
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


class CollectPlateletEntryListCreateView(APIView):
    def get(self, request):
        records = CollectPlateletEntry.objects.all()
        serializer = CollectPlateletEntrySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = CollectPlateletEntrySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CollectPlateletEntryRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return CollectPlateletEntry.objects.get(code=code)
        except CollectPlateletEntry.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = CollectPlateletEntrySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = CollectPlateletEntrySerializer(records, data=request.data)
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





class DonorResultDetailListCreateView(APIView):

    def get(self, request):
        branch = request.user.branch
        records = DonorResultDetailLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = DonorResultDetailLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["branch"] = request.user.branch.id

        serializer = DonorResultDetailLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="DonorResultDetail",
                object_id=instance.code,
                description=f"Donor result detail created: {instance}",
                user=request.user
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DonorResultDetailRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return DonorResultDetailLive.objects.get(code=code)
        except DonorResultDetailLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = DonorResultDetailLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_data = str(record)  # You can change to field name if needed

        data = request.data.copy()
        data["code"] = code

        serializer = DonorResultDetailLiveSerializer(record, data=data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="DonorResultDetail",
                object_id=code,
                description=f"Donor result detail updated: {old_data} → {updated_instance}",
                user=request.user
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = str(record)

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="DonorResultDetail",
            object_id=code,
            description=f"Donor result detail deleted: {deleted_name}",
            user=request.user
        )

        return Response(status=status.HTTP_204_NO_CONTENT)



class BloodDiscardListCreateView(APIView):
    def get(self, request):
        records = BloodDiscard.objects.all()
        serializer = BloodDiscardSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = BloodDiscardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodDiscardRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return BloodDiscard.objects.get(code=code)
        except BloodDiscard.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodDiscardSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodDiscardSerializer(records, data=request.data)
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


class ComponentSeparationChildListCreateView(APIView):
    def get(self, request):
        records = ComponentSeparationChild.objects.all()
        serializer = ComponentSeparationChildSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = ComponentSeparationChildSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ComponentSeparationChildRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ComponentSeparationChild.objects.get(code=code)
        except ComponentSeparationChild.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ComponentSeparationChildSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ComponentSeparationChildSerializer(records, data=request.data)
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


class ComponentsStockListCreateView(APIView):
    def get(self, request):
        records = ComponentsStock.objects.all()
        serializer = ComponentsStockSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = ComponentsStockSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ComponentsStockRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ComponentsStock.objects.get(code=code)
        except ComponentsStock.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ComponentsStockSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ComponentsStockSerializer(records, data=request.data)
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


class ExternalBloodIssueListCreateView(APIView):
    def get(self, request):
        records = ExternalBloodIssue.objects.all()
        serializer = ExternalBloodIssueSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = ExternalBloodIssueSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ExternalBloodIssueRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ExternalBloodIssue.objects.get(code=code)
        except ExternalBloodIssue.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ExternalBloodIssueSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ExternalBloodIssueSerializer(records, data=request.data)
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


class BloodIssueMainListCreateView(APIView):
    def get(self, request):
        records = BloodIssueMain.objects.all()
        serializer = BloodIssueMainSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = BloodIssueMainSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodIssueMainRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return BloodIssueMain.objects.get(code=code)
        except BloodIssueMain.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodIssueMainSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodIssueMainSerializer(records, data=request.data)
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


class InternalBloodIssueListCreateView(APIView):
    def get(self, request):
        records = InternalBloodIssue.objects.all()
        serializer = InternalBloodIssueSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = InternalBloodIssueSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InternalBloodIssueRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return InternalBloodIssue.objects.get(code=code)
        except InternalBloodIssue.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = InternalBloodIssueSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = InternalBloodIssueSerializer(records, data=request.data)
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


class BloodRequestWardListCreateView(APIView):
    def get(self, request):
        records = BloodRequestWard.objects.all()
        serializer = BloodRequestWardSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = BloodRequestWardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class BloodRequestWardRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return BloodRequestWard.objects.get(code=code)
        except BloodRequestWard.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodRequestWardSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = BloodRequestWardSerializer(records, data=request.data)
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


class ComponentSeparationParentListCreateView(APIView):
    def get(self, request):
        records = ComponentSeparationParent.objects.all()
        serializer = ComponentSeparationParentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = ComponentSeparationParentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ComponentSeparationParentRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ComponentSeparationParent.objects.get(code=code)
        except ComponentSeparationParent.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ComponentSeparationParentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ComponentSeparationParentSerializer(records, data=request.data)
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


class ExternalBloodRequestListCreateView(APIView):
    def get(self, request):
        records = ExternalBloodRequest.objects.all()
        serializer = ExternalBloodRequestSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")

        serializer = ExternalBloodRequestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ExternalBloodRequestRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ExternalBloodRequest.objects.get(code=code)
        except ExternalBloodRequest.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ExternalBloodRequestSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ExternalBloodRequestSerializer(records, data=request.data)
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


# from mainapp.utils import save_audit


class DonorRegistrationsListCreateView(APIView):

    def get(self, request):
        branch = request.user.branch

        records = DonorRegistrationsLive.objects.filter(
            is_deactivate=False, 
            branch=branch
        )
        serializer = DonorRegistrationsLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("DON")
        data["branch"] = request.user.branch.id

        serializer = DonorRegistrationsLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="DonorRegistration",
                object_id=instance.code,
                description=f"Donor created: {instance}", 
                user=request.user
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DonorRegistrationsRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return DonorRegistrations.objects.get(code=code)
        except DonorRegistrations.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = DonorRegistrationsSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_name = getattr(record, "first_name", str(record))  # adjust if your field name is different

        serializer = DonorRegistrationsSerializer(record, data=request.data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="DonorRegistration",
                object_id=code,
                description=f"Donor updated: {old_name} → {updated_instance}",
                user=request.user
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = getattr(record, "first_name", str(record))

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="DonorRegistration",
            object_id=code,
            description=f"Donor deleted: {deleted_name}",
            user=request.user
        )

        return Response(status=status.HTTP_204_NO_CONTENT)




class DonorVisitListCreateView(APIView):

    def get(self, request):
        branch = request.user.branch
        records = DonorVisitLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = DonorVisitLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["code"] = generate_random_id("ABC")
        data["branch"] = request.user.branch.id

        serializer = DonorVisitLiveSerializer(data=data)

        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="DonorVisit",
                object_id=instance.code,
                description=f"Donor visit created: {instance}",
                user=request.user
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DonorVisitRetrieveUpdateDestroyView(APIView):

    def get_object(self, code):
        try:
            return DonorVisitLive.objects.get(code=code)
        except DonorVisitLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = DonorVisitLiveSerializer(record)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        old_data = str(record)  # customize if you want specific field

        data = request.data.copy()
        data["code"] = code  # ensure code remains unchanged

        serializer = DonorVisitLiveSerializer(record, data=data)

        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="DonorVisit",
                object_id=code,
                description=f"Donor visit updated: {old_data} → {updated_instance}",
                user=request.user
            )

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response(status=status.HTTP_404_NOT_FOUND)

        deleted_name = str(record)

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="DonorVisit",
            object_id=code,
            description=f"Donor visit deleted: {deleted_name}",
            user=request.user
        )

        return Response(status=status.HTTP_204_NO_CONTENT)
