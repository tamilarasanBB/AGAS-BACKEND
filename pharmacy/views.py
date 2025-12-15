from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import ListView, UpdateView, CreateView, DetailView
from .models import *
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
from .serializers import *
from django.conf import settings
from mainapp.scripts import  *

BASE_URL = 'http://127.0.0.1:2222/'
APP_BUILDER = 'http://127.0.0.1:8000/'


class GroupMasterListCreateView(APIView):
    def get(self, request):
        records = GroupMaster.objects.all()
        serializer = GroupMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = GroupMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class GroupMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return GroupMaster.objects.get(pk=pk)
        except GroupMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = GroupMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = GroupMasterSerializer(records, data=request.data)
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
class MainStoreListCreateView(APIView):
    def get(self, request):
        records = MainStore.objects.all()
        serializer = MainStoreSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MainStoreSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MainStoreRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return MainStore.objects.get(pk=pk)
        except MainStore.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MainStoreSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MainStoreSerializer(records, data=request.data)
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
class LocationMasterListCreateView(APIView):
    def get(self, request):
        records = LocationMaster.objects.all()
        serializer = LocationMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LocationMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LocationMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return LocationMaster.objects.get(pk=pk)
        except LocationMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LocationMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = LocationMasterSerializer(records, data=request.data)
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
class ClinicalOrDepartmentListCreateView(APIView):
    def get(self, request):
        records = ClinicalOrDepartment.objects.all()
        serializer = ClinicalOrDepartmentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ClinicalOrDepartmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ClinicalOrDepartmentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ClinicalOrDepartment.objects.get(pk=pk)
        except ClinicalOrDepartment.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ClinicalOrDepartmentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ClinicalOrDepartmentSerializer(records, data=request.data)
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
class ItemBelongsToMasterListCreateView(APIView):
    def get(self, request):
        records = ItemBelongsToMaster.objects.all()
        serializer = ItemBelongsToMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ItemBelongsToMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ItemBelongsToMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ItemBelongsToMaster.objects.get(pk=pk)
        except ItemBelongsToMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemBelongsToMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemBelongsToMasterSerializer(records, data=request.data)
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
    
    
class ItemCategoryMasterListCreateView(APIView):
    def get(self, request):
        records = ItemCategoryMaster.objects.all()
        serializer = ItemCategoryMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print('datadflk',data)
        
        data['code'] = generate_random_id('ABC')
        print("gen codedkfjdsa",data['code'])
        
        # data['branch'] = request.user.branch.id
        data['created_by'] = request.user.id
        serializer = ItemCategoryMasterSerializer(data=data)
        print("Request Data:fd", request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ItemCategoryMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ItemCategoryMaster.objects.get(pk=pk)
        except ItemCategoryMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemCategoryMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemCategoryMasterSerializer(records, data=request.data)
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

    def delete(self, request, pk):
        records = self.get_object(pk)
        if records:
            records.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_404_NOT_FOUND)
    
class ServiceDepartmentListCreateView(APIView):
    def get(self, request):
        records = ServiceDepartment.objects.all()
        print('the record is ',records)
        serializer = ServiceDepartmentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ServiceDepartmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    
class ServiceDepartmentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ServiceDepartment.objects.get(pk=pk)
        except ServiceDepartment.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ServiceDepartmentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ServiceDepartmentSerializer(records, data=request.data)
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
    
class Generic_MasterListCreateView(APIView):
    def get(self, request):
        records = GenericMaster.objects.all()
        serializer = GenericMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print('datadflkdsjlks',data)
        
        data['code'] = generate_random_id('ABC')
        print("gen code",data['code'])
        
        # data['branch'] = request.user.branch.id
        data['created_by'] = request.user.id 
        serializer = GenericMastersSerializer(data=data)
        print("Request Data:fsdjkfa", request.data)  # Debugging line to check incoming data   
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("Serializer Errors:", serializer.errors)  # Debugging line to check validation errors
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class Generic_MasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return GenericMaster.objects.get(code=code)
        except GenericMaster.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = GenericMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = GenericMasterSerializer(records, data=request.data)
            print("Request Data for Update:fdsfs", request.data)  # Debugging line to check incoming data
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
    
    
class ManufacturerListCreateView(APIView):
    def get(self, request):
        records = Manufacturer.objects.all()
        serializer = ManufacturerSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ManufacturerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ManufacturerRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return Manufacturer.objects.get(pk=pk)
        except Manufacturer.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ManufacturerSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ManufacturerSerializer(records, data=request.data)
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
    
class VisitTyoeMasterListCreateView(APIView):
    def get(self, request):
        records = VisitTyoeMaster.objects.all()
        serializer = VisitTyoeMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = VisitTyoeMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VisitTyoeMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return VisitTyoeMaster.objects.get(pk=pk)
        except VisitTyoeMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = VisitTyoeMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = VisitTyoeMasterSerializer(records, data=request.data)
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
class BillingGroupListCreateView(APIView):
    def get(self, request):
        records = BillingGroup.objects.all()
        serializer = BillingGroupSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BillingGroupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BillingGroupRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return BillingGroup.objects.get(pk=pk)
        except BillingGroup.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = BillingGroupSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = BillingGroupSerializer(records, data=request.data)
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
class VendorMasterListCreateView(APIView):
    def get(self, request):
        records = VendorMaster.objects.all()
        serializer = VendorMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = VendorMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VendorMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return VendorMaster.objects.get(pk=pk)
        except VendorMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = VendorMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = VendorMasterSerializer(records, data=request.data)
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
class BranchMasterListCreateView(APIView):
    def get(self, request):
        records = BranchMaster.objects.all()
        serializer = BranchMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BranchMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class BranchMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return BranchMaster.objects.get(pk=pk)
        except BranchMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = BranchMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = BranchMasterSerializer(records, data=request.data)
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
class SubStoreListCreateView(APIView):
    def get(self, request):
        records = SubStore.objects.all()
        serializer = SubStoreSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SubStoreSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SubStoreRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return SubStore.objects.get(pk=pk)
        except SubStore.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = SubStoreSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = SubStoreSerializer(records, data=request.data)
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
class PatientsRegistrationsAllInOneListCreateView(APIView):
    def get(self, request):
        records = PatientsRegistrationsAllInOne.objects.all()
        serializer = PatientsRegistrationsAllInOneSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PatientsRegistrationsAllInOneSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PatientsRegistrationsAllInOneRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PatientsRegistrationsAllInOne.objects.get(pk=pk)
        except PatientsRegistrationsAllInOne.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PatientsRegistrationsAllInOneSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PatientsRegistrationsAllInOneSerializer(records, data=request.data)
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
    
    
class ItemsubcategoryMasterListCreateView(APIView):
    def get(self, request):
        records = ItemsubcategoryMaster.objects.all()
        print("recordsjgklsaj",records)
        serializer = ItemsubcategoryMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        # data['branch'] = request.user.branch.id
        data['created_by'] = request.user.id
        serializer = ItemsubcategoryAPIMasterSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ItemsubcategoryMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ItemsubcategoryMaster.objects.get(pk=pk)
        except ItemsubcategoryMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemsubcategoryMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemsubcategoryAPIMasterSerializer(records, data=request.data)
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
    
class PharmacySaleOTC_ParentListCreateView(APIView):
    def get(self, request):
        records = PharmacySaleOTCParent.objects.all()
        serializer = PharmacySaleOTCParentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PharmacySaleOTCParentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PharmacySaleOTC_ParentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PharmacySaleOTCParent.objects.get(pk=pk)
        except PharmacySaleOTCParent.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOTCParentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOTCParentSerializer(records, data=request.data)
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
class StockOrderParentListCreateView(APIView):
    def get(self, request):
        records = StockOrderParent.objects.all()
        serializer = StockOrderParentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockOrderParentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StockOrderParentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return StockOrderParent.objects.get(pk=pk)
        except StockOrderParent.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockOrderParentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockOrderParentSerializer(records, data=request.data)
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
class DoctorTableListCreateView(APIView):
    def get(self, request):
        records = DoctorTable.objects.all()
        serializer = DoctorTableSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DoctorTableSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DoctorTableRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return DoctorTable.objects.get(pk=pk)
        except DoctorTable.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DoctorTableSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DoctorTableSerializer(records, data=request.data)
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
class Inventory_ItemMasterListCreateView(APIView):
    def get(self, request):
        records = InventoryItemMaster.objects.all()
        serializer = InventoryItemMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = InventoryItemMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class Inventory_ItemMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return InventoryItemMaster.objects.get(pk=pk)
        except InventoryItemMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = InventoryItemMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = InventoryItemMasterSerializer(records, data=request.data)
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
class OTCSale_PayementsListCreateView(APIView):
    def get(self, request):
        records = OTCSalePayements.objects.all()
        serializer = OTCSalePayementsSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = OTCSalePayementsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class OTCSale_PayementsRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return OTCSalePayements.objects.get(pk=pk)
        except OTCSalePayements.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = OTCSalePayementsSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = OTCSalePayementsSerializer(records, data=request.data)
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
class StockReceiveParentListCreateView(APIView):
    def get(self, request):
        records = StockReceiveParent.objects.all()
        serializer = StockReceiveParentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockReceiveParentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StockReceiveParentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return StockReceiveParent.objects.get(pk=pk)
        except StockReceiveParent.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockReceiveParentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockReceiveParentSerializer(records, data=request.data)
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
class PatientVisitMainsListCreateView(APIView):
    def get(self, request):
        records = PatientVisitMains.objects.all()
        serializer = PatientVisitMainsSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PatientVisitMainsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PatientVisitMainsRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PatientVisitMains.objects.get(pk=pk)
        except PatientVisitMains.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PatientVisitMainsSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PatientVisitMainsSerializer(records, data=request.data)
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
class ItemPackSizeMasterListCreateView(APIView):
    def get(self, request):
        records = ItemPackSizeMaster.objects.all()
        serializer = ItemPackSizeMasterSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ItemPackSizeMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ItemPackSizeMasterRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ItemPackSizeMaster.objects.get(pk=pk)
        except ItemPackSizeMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemPackSizeMasterSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ItemPackSizeMasterSerializer(records, data=request.data)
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
class MainstoreStocksListCreateView(APIView):
    def get(self, request):
        records = MainstoreStocks.objects.all()
        serializer = MainstoreStocksSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MainstoreStocksSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MainstoreStocksRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return MainstoreStocks.objects.get(pk=pk)
        except MainstoreStocks.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MainstoreStocksSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MainstoreStocksSerializer(records, data=request.data)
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
class VendorPaymentListCreateView(APIView):
    def get(self, request):
        records = VendorPayment.objects.all()
        serializer = VendorPaymentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = VendorPaymentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VendorPaymentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return VendorPayment.objects.get(pk=pk)
        except VendorPayment.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = VendorPaymentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = VendorPaymentSerializer(records, data=request.data)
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
class PharmacySaleOPD_ParentListCreateView(APIView):
    def get(self, request):
        records = PharmacySaleOPDParent.objects.all()
        serializer = PharmacySaleOPDParentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PharmacySaleOPDParentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PharmacySaleOPD_ParentRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PharmacySaleOPDParent.objects.get(pk=pk)
        except PharmacySaleOPDParent.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOPDParentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOPDParentSerializer(records, data=request.data)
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
class ClientStockTakeListCreateView(APIView):
    def get(self, request):
        records = ClientStockTake.objects.all()
        serializer = ClientStockTakeSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ClientStockTakeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ClientStockTakeRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return ClientStockTake.objects.get(pk=pk)
        except ClientStockTake.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ClientStockTakeSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = ClientStockTakeSerializer(records, data=request.data)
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
class MainstoreBatchwiseListCreateView(APIView):
    def get(self, request):
        records = MainstoreBatchwise.objects.all()
        serializer = MainstoreBatchwiseSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MainstoreBatchwiseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MainstoreBatchwiseRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return MainstoreBatchwise.objects.get(pk=pk)
        except MainstoreBatchwise.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MainstoreBatchwiseSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = MainstoreBatchwiseSerializer(records, data=request.data)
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
class PharmacySaleOPD_TempListCreateView(APIView):
    def get(self, request):
        records = PharmacySaleOPDTemp.objects.all()
        serializer = PharmacySaleOPDTempSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PharmacySaleOPDTempSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PharmacySaleOPD_TempRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PharmacySaleOPDTemp.objects.get(pk=pk)
        except PharmacySaleOPDTemp.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOPDTempSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOPDTempSerializer(records, data=request.data)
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
class PharmacySaleOTC_childListCreateView(APIView):
    def get(self, request):
        records = PharmacySaleOTCchild.objects.all()
        serializer = PharmacySaleOTCchildSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PharmacySaleOTCchildSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PharmacySaleOTC_childRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PharmacySaleOTCchild.objects.get(pk=pk)
        except PharmacySaleOTCchild.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOTCchildSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOTCchildSerializer(records, data=request.data)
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
class PharmacySaleOTC_TempListCreateView(APIView):
    def get(self, request):
        records = PharmacySaleOTCTemp.objects.all()
        serializer = PharmacySaleOTCTempSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PharmacySaleOTCTempSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PharmacySaleOTC_TempRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PharmacySaleOTCTemp.objects.get(pk=pk)
        except PharmacySaleOTCTemp.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOTCTempSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOTCTempSerializer(records, data=request.data)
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
class StockOrderChildListCreateView(APIView):
    def get(self, request):
        records = StockOrderChild.objects.all()
        serializer = StockOrderChildSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockOrderChildSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StockOrderChildRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return StockOrderChild.objects.get(pk=pk)
        except StockOrderChild.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockOrderChildSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockOrderChildSerializer(records, data=request.data)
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
class StockOrderTempListCreateView(APIView):
    def get(self, request):
        records = StockOrderTemp.objects.all()
        serializer = StockOrderTempSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockOrderTempSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StockOrderTempRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return StockOrderTemp.objects.get(pk=pk)
        except StockOrderTemp.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockOrderTempSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockOrderTempSerializer(records, data=request.data)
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
class StockReceiveChildListCreateView(APIView):
    def get(self, request):
        records = StockReceiveChild.objects.all()
        serializer = StockReceiveChildSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockReceiveChildSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class StockReceiveChildRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return StockReceiveChild.objects.get(pk=pk)
        except StockReceiveChild.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockReceiveChildSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = StockReceiveChildSerializer(records, data=request.data)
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
class OPDSale_PayementsListCreateView(APIView):
    def get(self, request):
        records = OPDSalePayements.objects.all()
        serializer = OPDSalePayementsSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = OPDSalePayementsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class OPDSale_PayementsRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return OPDSalePayements.objects.get(pk=pk)
        except OPDSalePayements.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = OPDSalePayementsSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = OPDSalePayementsSerializer(records, data=request.data)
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
class PharmacySaleOPD_childListCreateView(APIView):
    def get(self, request):
        records = PharmacySaleOPDchild.objects.all()
        serializer = PharmacySaleOPDchildSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PharmacySaleOPDchildSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PharmacySaleOPD_childRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return PharmacySaleOPDchild.objects.get(pk=pk)
        except PharmacySaleOPDchild.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOPDchildSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = PharmacySaleOPDchildSerializer(records, data=request.data)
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
class DummyTableListCreateView(APIView):
    def get(self, request):
        records = DummyTable.objects.all()
        serializer = DummyTableSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DummyTableSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DummyTableRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return DummyTable.objects.get(pk=pk)
        except DummyTable.DoesNotExist:
            return None

    def get(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DummyTableSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        records = self.get_object(pk)
        if records:
            serializer = DummyTableSerializer(records, data=request.data)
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



# class Generic(APIView):
#     def get(self, request):
        
#         GenericMaster.objects.all().delete()
#         return Response({"message": "All GenericMaster records deleted successfully."},
#                         status=status.HTTP_200_OK)
        