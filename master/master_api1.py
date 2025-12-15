
# from .models import *
# from registration.models import *
# from appointment.models import *
# from appointment.serializers import *
# from .serializers import *
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework.permissions import IsAuthenticated
# from laboratory.serializers import *

# class ServiceCategoryListCreateView(APIView):
#     def get(self, request):
#         records = ServiceCategoryLive.objects.all()
#         serializer = ServiceCategoryLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = ServiceCategoryLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class ServiceCategoryRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return ServiceCategoryLive.objects.get(code=code)
#         except ServiceCategoryLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = ServiceCategoryLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = ServiceCategoryLiveSerializer(records, data=request.data)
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



# class ServiceSubCategoryListCreateView(APIView):
#     def get(self, request):
#         records = ServiceSubCategoryLive.objects.all()
#         serializer = ServiceSubCategorySerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC')
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = ServiceSubCategoryAPISerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class ServiceSubCategoryRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return ServiceSubCategoryLive.objects.get(code=code)
#         except ServiceSubCategoryLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = ServiceSubCategoryAPISerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = ServiceSubCategoryAPISerializer(records, data=request.data)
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
    
    

# class ServiceDepartmentLiveListCreateView(APIView):
#     def get(self, request):
#         records = ServiceDepartmentLive.objects.all()
#         serializer = ServiceDepartmentLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id 
#         serializer = ServiceDepartmentLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class ServiceDepartmentLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return ServiceDepartmentLive.objects.get(code=code)
#         except ServiceDepartmentLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = ServiceDepartmentLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = ServiceDepartmentLiveSerializer(records, data=request.data)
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



# class ServiceSubDepartmentLiveListCreateView(APIView):
#     def get(self, request):
#         records = ServiceSubDepartmentLive.objects.all()
#         serializer = ServiceSubDepartmentLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id 
#         serializer = ServiceSubDepartmentLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class ServiceSubDepartmentLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return ServiceSubDepartmentLive.objects.get(code=code)
#         except ServiceSubDepartmentLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = ServiceSubDepartmentLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = ServiceSubDepartmentLiveSerializer(records, data=request.data)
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





# class WardTypeListCreateView(APIView):
#     def get(self, request):
#         records = WardTypeLive.objects.all()
#         serializer = WardTypeExportLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = WardTypeExportLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class WardTypeRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return WardTypeLive.objects.get(code=code)
#         except WardTypeLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = WardTypeExportLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = WardTypeExportLiveSerializer(records, data=request.data)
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
    

# class WardCategoryListCreateView(APIView):
#     def get(self, request):
#         records = WardCategoryLive.objects.all()
#         serializer = WardCategoryLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = WardCategoryLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class WardCategoryRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return WardCategoryLive.objects.get(code=code)
#         except WardCategoryLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = WardCategoryLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = WardCategoryLiveSerializerView(records, data=request.data)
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




# class DesignationLiveListCreateView(APIView):
#     def get(self, request):
#         records = DesignationLive.objects.all()
#         serializer = DesignationLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id 
#         serializer = DesignationLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class DesignationLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return DesignationLive.objects.get(code=code)
#         except DesignationLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = DesignationLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = DesignationLiveSerializer(records, data=request.data)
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





# class BankMasterListCreateView(APIView):
#     def get(self, request):
#         records = BankMasterLive.objects.all()
#         serializer = BankMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = BankMasterLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class BankMasterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return BankMasterLive.objects.get(code=code)
#         except BankMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = BankMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = BankMasterLiveSerializerView(records, data=request.data)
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
    





# class DiagnosisMasterListCreateView(APIView):
#     permission_classes = [IsAuthenticated]
#     def get(self, request):
#         records = DiagnosisMasterLive.objects.all()
#         serializer = DiagnosisMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = DiagnosisMasterLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         print('=serializer.errors=',serializer.errors)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class DiagnosisMasterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return DiagnosisMasterLive.objects.get(code=code)
#         except DiagnosisMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = DiagnosisMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = DiagnosisMasterLiveSerializerView(records, data=request.data)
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
    
    

# class InsDocumentListCreateView(APIView):
#     def get(self, request):
#         records = InsDocumentLive.objects.all()
#         serializer = InsDocumentLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = InsDocumentLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class InsDocumentRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return InsDocumentLive.objects.get(code=code)
#         except InsDocumentLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = InsDocumentLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = InsDocumentLiveSerializerView(records, data=request.data)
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
    
    

# class ReferredByMasterListCreateView(APIView):
#     def get(self, request):
#         records = ReferredByMasterLive.objects.all()
#         serializer = ReferredByMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = ReferredByMasterLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class ReferredByMasterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return ReferredByMasterLive.objects.get(code=code)
#         except ReferredByMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = ReferredByMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = ReferredByMasterLiveSerializerView(records, data=request.data)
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
    


# class PatientTypeMasterListCreateView(APIView):
#     def get(self, request):
#         records = PatientTypeMasterLive.objects.all()
#         serializer = PatientTypeMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = PatientTypeMasterLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class PatientTypeMasterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return PatientTypeMasterLive.objects.get(code=code)
#         except PatientTypeMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = PatientTypeMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = PatientTypeMasterLiveSerializerView(records, data=request.data)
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
    
    
    

# class TPAMasterListCreateView(APIView):
#     def get(self, request):
#         records = TPAMasterLive.objects.all()
#         serializer = TPAMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = TPAMasterLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class TPAMasterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return TPAMasterLive.objects.get(code=code)
#         except TPAMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = TPAMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = TPAMasterLiveSerializerView(records, data=request.data)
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
    
    




# class NursingStationCounterListCreateView(APIView):
#     def get(self, request):
#         records = NursingStationCounterLive.objects.all()
#         serializer = NursingStationCounterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data= request.data.copy()
#         data['code'] = generate_random_id('ABC') 
#         data['created_by'] = request.user.id  # Assuming you want to set the user
#         serializer = NursingStationCounterLiveSerializerView(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class NursingStationCounterRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return NursingStationCounterLive.objects.get(code=code)
#         except NursingStationCounterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = NursingStationCounterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data= request.data.copy()
#             data['updated_by'] = request.user.id  # Assuming you want to set the user
#             serializer = NursingStationCounterLiveSerializerView(records, data=request.data)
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
    
    

# class CoPayMasterLiveListCreateView(APIView):
#     def get(self, request):
#         records = CoPayMasterLive.objects.all()
#         serializer = CoPayMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         data = request.data.copy()
#         data['code'] = generate_random_id('CO')
#         # data['code'] = generate_random_id('ABC') 
#         # data['branch'] = request.user.branch.id
#         data['created_by'] = request.user.id
#         # data['updated_by'] = request.user.id
#         serializer = CoPayMasterLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class CoPayMasterLiveRetrieveUpdateDestroyView(APIView):
#     def get_object(self, code):
#         try:
#             return CoPayMasterLive.objects.get(code=code)
#         except CoPayMasterLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         records = self.get_object(code)
#         if records:
#             serializer = CoPayMasterLiveSerializer(records)
#             return Response(serializer.data)
#         return Response(status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         records = self.get_object(code)
#         if records:
#             data=request.data.copy()
#             data['pdated_by'] = request.user.id
#             serializer = CoPayMasterLiveSerializer(records, data=data)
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

