from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import ListView, UpdateView, CreateView, DetailView
from .models import *
from master.models import *
import requests
import json
from django.contrib import messages
from django.urls import resolve, reverse
import jwt
from django.contrib.auth import logout
from django.http.request import HttpRequest
from django.http.response import HttpResponseRedirect
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .api_serializers import *
from master.serializers import *
from django.conf import settings
from mainapp.scripts import *
from rest_framework.permissions import IsAuthenticated






class FileTitleMasterListCreateView(APIView):
    def get(self, request):
        branch=request.user.branch
        records = FileTitleMaster.objects.filter(is_deactivate=False,branch=branch)
        serializer = FileTitleMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id
        
        serializer = FileTitleMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class FileTitleMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return FileTitleMaster.objects.get(pk=pk)
        except FileTitleMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = FileTitleMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = FileTitleMasterSerializer(records, data=request.data)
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
    
class HRShiftMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        records = HRShiftMasterLive.objects.all()
        print('the all data is coming ')
        serializer = HRShiftMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print('the post is not working ')
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by'] = request.user.id
        if data.get("start_time") and len(data["start_time"]) == 5:
            data["start_time"] += ":00"
        if data.get("end_time") and len(data["end_time"]) == 5:
            data["end_time"] += ":00"

        print('the request data is ',data )
        serializer = HRShiftMasterSerializer(data=data)
        print('the serializer is valid or not ',serializer.is_valid())
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class HRShiftMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return HRShiftMaster.objects.get(pk=pk)
        except HRShiftMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = HRShiftMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            
            serializer = HRShiftMasterSerializer(records, data=request.data)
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
class LeaveMasterListCreateView(APIView):
    def get(self, request):
        records = LeaveMaster.objects.all()
        serializer = LeaveMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id
        
        serializer = LeaveMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LeaveMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return LeaveMaster.objects.get(pk=pk)
        except LeaveMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LeaveMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = LeaveMasterSerializer(records, data=request.data)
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
class EmployeeAttendanceListCreateView(APIView):
    def get(self, request):
        records = EmployeeAttendance.objects.all()
        serializer = EmployeeAttendanceSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id
        
        serializer = EmployeeAttendanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeAttendanceRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EmployeeAttendance.objects.get(pk=pk)
        except EmployeeAttendance.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EmployeeAttendanceSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmployeeAttendanceSerializer(records, data=request.data)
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
class EmployeeBankDetailListCreateView(APIView):
    def get(self, request):
        records = EmployeeBankDetail.objects.all()
        serializer = EmployeeBankDetailSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id
        
        
        serializer = EmployeeBankDetailSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeBankDetailRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EmployeeBankDetail.objects.get(pk=pk)
        except EmployeeBankDetail.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EmployeeBankDetailSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmployeeBankDetailSerializer(records, data=request.data)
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
class EmployeePermissionListCreateView(APIView):
    def get(self, request):
        records = EmployeePermission.objects.all()
        serializer = EmployeePermissionSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id
        
        serializer = EmployeePermissionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeePermissionRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EmployeePermission.objects.get(pk=pk)
        except EmployeePermission.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EmployeePermissionSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmployeePermissionSerializer(records, data=request.data)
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
class UploadDocumentListCreateView(APIView):
    def get(self, request):
        records = UploadDocument.objects.all()
        serializer = UploadDocumentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id

        serializer = UploadDocumentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UploadDocumentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return UploadDocument.objects.get(pk=pk)
        except UploadDocument.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = UploadDocumentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = UploadDocumentSerializer(records, data=request.data)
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
class EmployeePaymentDetailListCreateView(APIView):
    def get(self, request):
        records = EmployeePaymentDetail.objects.all()
        serializer = EmployeePaymentDetailSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id
        
        serializer = EmployeePaymentDetailSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeePaymentDetailRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EmployeePaymentDetail.objects.get(pk=pk)
        except EmployeePaymentDetail.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EmployeePaymentDetailSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmployeePaymentDetailSerializer(records, data=request.data)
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
class EmployeeSalaryStructureListCreateView(APIView):
    def get(self, request):
        records = EmployeeSalaryStructure.objects.all()
        serializer = EmployeeSalaryStructureSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id
        
        serializer = EmployeeSalaryStructureSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeSalaryStructureRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EmployeeSalaryStructure.objects.get(pk=pk)
        except EmployeeSalaryStructure.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EmployeeSalaryStructureSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmployeeSalaryStructureSerializer(records, data=request.data)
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
class TrainingEvaluationListCreateView(APIView):
    def get(self, request):
        records = TrainingEvaluation.objects.all()
        serializer = TrainingEvaluationSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id

        serializer = TrainingEvaluationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TrainingEvaluationRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return TrainingEvaluation.objects.get(pk=pk)
        except TrainingEvaluation.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = TrainingEvaluationSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = TrainingEvaluationSerializer(records, data=request.data)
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
class ShiftAssignListCreateView(APIView):
    def get(self, request):
        print('the get woring good ')
        records = ShiftAssignLive.objects.all()
        print('the record is ',records)
        serializer = ShiftAssignLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id

        serializer = ShiftAssignLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ShiftAssignRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ShiftAssign.objects.get(pk=pk)
        except ShiftAssign.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ShiftAssignLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ShiftAssignLiveSerializer(records, data=request.data)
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
        

class DepartmentMasterListCreateView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        records = DepartmentMasterLive.objects.filter(is_deactivate=False).order_by("-created_at")
        serializer = DepartmentMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data["created_by"] = request.user.id
        data["updated_by"] = request.user.id

        serializer = DepartmentMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save(created_by=request.user, updated_by=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeDetailListCreateView(APIView):
    def get(self, request):
        records = EmployeeDetail.objects.all()
        serializer = EmployeeDetailSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id

        serializer = EmployeeDetailSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeDetailRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EmployeeDetail.objects.get(pk=pk)
        except EmployeeDetail.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EmployeeDetailSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmployeeDetailSerializer(records, data=request.data)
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
class EmployeeLeavesListCreateView(APIView):
    def get(self, request):
        records = EmployeeLeaves.objects.all()
        serializer = EmployeeLeavesSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['branch'] = request.user.branch.id
        data['created_by_id'] = request.user.id

        serializer = EmployeeLeavesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmployeeLeavesRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return EmployeeLeaves.objects.get(pk=pk)
        except EmployeeLeaves.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = EmployeeLeavesSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            data = request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmployeeLeavesSerializer(records, data=request.data)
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
