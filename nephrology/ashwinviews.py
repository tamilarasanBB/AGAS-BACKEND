from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from mainapp.id_configure import *
from registration.script import *

from django.shortcuts import render,get_object_or_404
from rest_framework_simplejwt.tokens import AccessToken 
from datetime import timedelta
from django.utils import timezone
from .serializers import *
from .models import *


 
# class DialysisdetailView(APIView):
#     def get(self, request, code):
#         try:
#             print("code",code)
#             # Fetch data from all related models by visit_id
#             visit_main = PatientVisitMainsLive.objects.filter(code=code, is_deactivate=False).last()
#             print("visit_main",visit_main)
#             print("visit_main",type(visit_main))
#             if visit_main:
#                 uhid = visit_main.uhid
#                 print("uhid:", uhid)

#             visit_info = PatientsRegistrationsAllInOneLive.objects.filter(uhid=uhid, is_deactivate=False)
#             print("visit_info",visit_info)
#             infra = IntraDialysisPerHourInputLive.objects.filter(visit_id=code, is_deactivate=False)
#             print("infra",infra)

#             pre = PreDialysisDetailsLive.objects.filter(visit_id=code, is_deactivate=False)
#             print("pre",pre)

#             # Serialize each dataset
#             visit_main_ser = PatientVisitMainsLiveSerializers(visit_main).data
#             print("visit_main_ser",visit_main_ser)

#             visit_info_ser = PatientsRegistrationsAllInOneLiveSerializer(visit_info, many=True).data
#             print("visit_info_ser",visit_info_ser)

#             infra_ser = IntraDialysisPerHourInputLiveSerializer(infra, many=True).data
#             print("infra_ser",infra_ser)
#             pre_ser = PreDialysisDetailsLiveSerializer(pre, many=True).data
#             print("pre_ser",pre_ser)

#             # Group all data by visit_id
#             response_data = {
#                 "visit_id": code,
#                 "patient_registration": visit_info_ser,
#                 "visit_main": visit_main_ser,
#                 "intra_dialysis": infra_ser,
#                 "pre_dialysis": pre_ser,
#             }

#             return Response(response_data, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("Error in DialysisdetailView:", e)
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
          
#     def put(self, request, code):
#         try:
#             print("Updating dialysis details for visit_id:", code)
            
#             # Get the data from request
#             data = request.data.copy()
#             data['updated_by'] = request.user.id
#             print('vvvvvvvvvvv',data)
#             # Update visit_main if provided
#             if 'visit_main' in data and data['visit_main']:
#                 print('=code=',code)
#                 visit_main = PatientVisitMainsLive.objects.filter(visit_id=code, is_deactivate=False).last()
#                 print('tttttttttt',visit_main)
#                 if visit_main:
#                     print('the nif is working')
#                     serializer = PatientVisitMainsLiveSerializers(visit_main, data=data['visit_main'])
#                     print('sdfghjk',serializer.is_valid())
#                     if serializer.is_valid():
#                         serializer.save()
#                     else:
#                         print('errorrrrr',serializer.errors)
#                         return Response({"visit_main_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
            
#             # Update patient_registration if provided
#             if 'patient_registration' in data and data['patient_registration']:
#                 visit_main = PatientVisitMainsLive.objects.filter(visit_id=code, is_deactivate=False).last()
#                 print('=visit_main=',visit_main)
#                 if visit_main:
#                     uhid = visit_main.uhid
#                     visit_info = PatientsRegistrationsAllInOneLive.objects.filter(uhid=uhid, is_deactivate=False).first()
#                     if visit_info:
#                         serializer = PatientsRegistrationsAllInOneLiveSerializer(visit_info, data=data['patient_registration'], partial=True)
#                         if serializer.is_valid():
#                             serializer.save()
#                         else:
#                             return Response({"patient_registration_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
            
#             # Update intra_dialysis if provided
#             if 'intra_dialysis' in data and data['intra_dialysis']:
#                 # Handle multiple intra dialysis records
#                 for intra_data in data['intra_dialysis']:
#                     if 'id' in intra_data:
#                         # Update existing record
#                         try:
#                             intra_record = IntraDialysisPerHourInputLive.objects.get(id=intra_data['id'], is_deactivate=False)
#                             serializer = IntraDialysisPerHourInputLiveSerializer(intra_record, data=intra_data, partial=True)
#                             if serializer.is_valid():
#                                 serializer.save()
#                             else:
#                                 return Response({"intra_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
#                         except IntraDialysisPerHourInputLive.DoesNotExist:
#                             continue
#                     else:
#                         # Create new record
#                         intra_data['visit_id'] = code
#                         serializer = IntraDialysisPerHourInputLiveSerializer(data=intra_data)
#                         if serializer.is_valid():
#                             serializer.save()
#                         else:
#                             return Response({"intra_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
            
#             # Update pre_dialysis if provided
#             if 'pre_dialysis' in data and data['pre_dialysis']:
#                 # Handle multiple pre dialysis records
#                 for pre_data in data['pre_dialysis']:
#                     if 'id' in pre_data:
#                         # Update existing record
#                         try:
#                             pre_record = PreDialysisDetailsLive.objects.get(id=pre_data['id'], is_deactivate=False)
#                             serializer = PreDialysisDetailsLiveSerializer(pre_record, data=pre_data, partial=True)
#                             if serializer.is_valid():
#                                 serializer.save()
#                             else:
#                                 return Response({"pre_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
#                         except PreDialysisDetailsLive.DoesNotExist:
#                             continue
#                     else:
#                         # Create new record
#                         pre_data['visit_id'] = code
#                         serializer = PreDialysisDetailsLiveSerializer(data=pre_data)
#                         if serializer.is_valid():
#                             serializer.save()
#                         else:
#                             return Response({"pre_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
            
#             # Return updated data
#             return self.get(request, code)
            
#         except Exception as e:
#             print("Error in DialysisdetailView PUT:", e)
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

# class DialysisdetailsaveView(APIView):
    
#     def post(self, request):
#         print("Creating new dialysis record")
#         try:
#             data = request.data.copy()
#             print('=data=', data)

#             # Generate unique visit_id if not provided
#             if 'visit_id' not in data or not data['visit_id']:
#                 data['visit_id'] = generate_random_id('VISIT')  # Adjust prefix as needed

#             data['created_by'] = request.user.id

#             response_data = {}

#             # Create visit_main record
#             if 'visit_main' in data and data['visit_main']:
#                 visit_main_data = data['visit_main'].copy()
#                 visit_main_data['created_by'] = request.user.id
#                 visit_main_data['visit_id'] = data['visit_id']
#                 print("visitmain11111111111",visit_main_data)

#                 visit_main_serializer = PatientVisitMainsLiveSerializers(data=visit_main_data)
#                 if visit_main_serializer.is_valid():
#                     visit_main_serializer.save()
#                     response_data['visit_main'] = visit_main_serializer.data
#                     print('=visit_main created successfully=')
#                 else:
#                     print('=visit_main serializer.errors=', visit_main_serializer.errors)
#                     return Response(
#                         {"visit_main_errors": visit_main_serializer.errors},
#                         status=status.HTTP_400_BAD_REQUEST
#                     )

#             # Create patient_registration record if provided
#             if 'patient_registration' in data and data['patient_registration']:
#                 patient_data = data['patient_registration'].copy()
#                 patient_data['created_by'] = request.user.id

#                 # If uhid is not provided, use from visit_main if available
#                 if 'uhid' not in patient_data and 'visit_main' in data and data['visit_main']:
#                     if 'uhid' in data['visit_main']:
#                         patient_data['uhid'] = data['visit_main']['uhid']

#                 patient_serializer = PatientsRegistrationsAllInOneLiveSerializer(data=patient_data)
#                 if patient_serializer.is_valid():
#                     patient_serializer.save()
#                     response_data['patient_registration'] = patient_serializer.data
#                     print('=patient_registration created successfully=')
#                 else:
#                     print('=patient_registration serializer.errors=', patient_serializer.errors)
#                     return Response(
#                         {"patient_registration_errors": patient_serializer.errors},
#                         status=status.HTTP_400_BAD_REQUEST
#                     )

#             # Create intra_dialysis records
#             if 'intra_dialysis' in data and data['intra_dialysis']:
#                 intra_dialysis_records = []
#                 for intra_data in data['intra_dialysis']:
#                     intra_data = intra_data.copy()
#                     intra_data['created_by'] = request.user.id
#                     intra_data['visit_id'] = data['visit_id']

#                     intra_serializer = IntraDialysisPerHourInputLiveSerializer(data=intra_data)
#                     if intra_serializer.is_valid():
#                         intra_serializer.save()
#                         intra_dialysis_records.append(intra_serializer.data)
#                         print('=intra_dialysis record created successfully=')
#                     else:
#                         print('=intra_dialysis serializer.errors=', intra_serializer.errors)
#                         return Response(
#                             {"intra_dialysis_errors": intra_serializer.errors},
#                             status=status.HTTP_400_BAD_REQUEST
#                         )

#                 response_data['intra_dialysis'] = intra_dialysis_records

#             # Create pre_dialysis records
#             if 'pre_dialysis' in data and data['pre_dialysis']:
#                 pre_dialysis_records = []
#                 for pre_data in data['pre_dialysis']:
#                     pre_data = pre_data.copy()
#                     pre_data['created_by'] = request.user.id
#                     pre_data['visit_id'] = data['visit_id']

#                     pre_serializer = PreDialysisDetailsLiveSerializer(data=pre_data)
#                     if pre_serializer.is_valid():
#                         pre_serializer.save()
#                         pre_dialysis_records.append(pre_serializer.data)
#                         print('=pre_dialysis record created successfully=')
#                     else:
#                         print('=pre_dialysis serializer.errors=', pre_serializer.errors)
#                         return Response(
#                             {"pre_dialysis_errors": pre_serializer.errors},
#                             status=status.HTTP_400_BAD_REQUEST
#                         )

#                 response_data['pre_dialysis'] = pre_dialysis_records

#             # Add visit_id to response
#             response_data['visit_id'] = data['visit_id']

#             return Response(response_data, status=status.HTTP_201_CREATED)

#         except Exception as e:
#             print("Error in DialysisdetailView POST:", e)
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

# api/views.py

# class DialysisdetailView(APIView):
#     def get(self, request, code):
#         try:
#             print("Fetching dialysis details for code:", code)
            
#             # Fetch data from all related models
#             visit_main = PatientVisitMainsLive.objects.filter(code=code, is_deactivate=False).first()
#             if not visit_main:
#                 return Response({"error": "Visit not found"}, status=status.HTTP_404_NOT_FOUND)
                
#             uhid = visit_main.uhid
#             visit_info = PatientsRegistrationsAllInOneLive.objects.filter(uhid=uhid, is_deactivate=False)
#             infra = IntraDialysisPerHourInputLive.objects.filter(visit_id=code, is_deactivate=False)
#             pre = PreDialysisDetailsLive.objects.filter(visit_id=code, is_deactivate=False)

#             # Serialize data
#             visit_main_ser = PatientVisitMainsLiveSerializers(visit_main).data
#             visit_info_ser = PatientsRegistrationsAllInOneLiveSerializer(visit_info, many=True).data
#             infra_ser = IntraDialysisPerHourInputLiveSerializer(infra, many=True).data
#             pre_ser = PreDialysisDetailsLiveSerializer(pre, many=True).data

#             response_data = {
#                 "visit_id": code,
#                 "patient_registration": visit_info_ser,
#                 "visit_main": visit_main_ser,
#                 "intra_dialysis": infra_ser,
#                 "pre_dialysis": pre_ser,
#             }

#             return Response(response_data, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("Error in DialysisdetailView GET:", e)
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

#     def put(self, request, code):
#         try:
#             print("Updating dialysis details for visit_id:", code)
#             data = request.data
#             print("Update data received:", data)

#             response_data = {}

#             # Update visit_main
#             if 'visit_main' in data and data['visit_main']:
#                 visit_main = PatientVisitMainsLive.objects.filter(code=code, is_deactivate=False).first()
#                 if visit_main:
#                     serializer = PatientVisitMainsLiveSerializers(visit_main, data=data['visit_main'], partial=True)
#                     if serializer.is_valid():
#                         serializer.save(updated_by=request.user.id)
#                         response_data['visit_main'] = serializer.data
#                     else:
#                         return Response({"visit_main_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#             # Update intra_dialysis
#             if 'intra_dialysis' in data and data['intra_dialysis']:
#                 for intra_data in data['intra_dialysis']:
#                     # Create new record for each submission
#                     intra_data['visit_id'] = code
#                     intra_data['created_by'] = request.user.id
                    
#                     serializer = IntraDialysisPerHourInputLiveSerializer(data=intra_data)
#                     if serializer.is_valid():
#                         serializer.save()
#                     else:
#                         return Response({"intra_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#             # Update pre_dialysis
#             if 'pre_dialysis' in data and data['pre_dialysis']:
#                 pre_record = PreDialysisDetailsLive.objects.filter(visit_id=code, is_deactivate=False).first()
#                 if pre_record:
#                     serializer = PreDialysisDetailsLiveSerializer(pre_record, data=data['pre_dialysis'][0], partial=True)
#                 else:
#                     data['pre_dialysis'][0]['visit_id'] = code
#                     data['pre_dialysis'][0]['created_by'] = request.user.id
#                     serializer = PreDialysisDetailsLiveSerializer(data=data['pre_dialysis'][0])
                
#                 if serializer.is_valid():
#                     serializer.save()
#                     response_data['pre_dialysis'] = serializer.data
#                 else:
#                     return Response({"pre_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

#             return Response({
#                 "message": "Dialysis details updated successfully",
#                 "data": response_data
#             }, status=status.HTTP_200_OK)

#         except Exception as e:
#             print("Error in DialysisdetailView PUT:", e)
#             return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# api/views.py (Backend - Final Version)
import json
class DialysisdetailView(APIView):
    def get(self, request, code):
        try:
            print(f"🔍 GET request for dialysis details - Code: {code}")
            
            
            visit_main = PatientVisitMainsLive.objects.filter(code=code, is_deactivate=False).first()
            if not visit_main:
                print(f"ℹ️ No visit main found for code: {code}, returning empty structure")
                return Response({
                    "patient_registration": [{}],
                    "visit_main": {},
                    "intra_dialysis": [],
                    "pre_dialysis": [{}]
                }, status=status.HTTP_200_OK)
                
            uhid = visit_main.uhid
            print(f"📋 Found visit main with UHID: {uhid}")
            
            visit_info = PatientsRegistrationsAllInOneLive.objects.filter(uhid=uhid, is_deactivate=False)
            infra = IntraDialysisPerHourInputLive.objects.filter(visit_id=code, is_deactivate=False)
            pre = PreDialysisDetailsLive.objects.filter(visit_id=code, is_deactivate=False)

            
            visit_main_ser = PatientVisitMainsLiveSerializers(visit_main).data
            visit_info_ser = PatientsRegistrationsAllInOneLiveSerializer(visit_info, many=True).data
            infra_ser = IntraDialysisPerHourInputLiveSerializer(infra, many=True).data
            pre_ser = PreDialysisDetailsLiveSerializer(pre, many=True).data

            response_data = {
                "visit_id": code,
                "patient_registration": visit_info_ser,
                "visit_main": visit_main_ser,
                "intra_dialysis": infra_ser,
                "pre_dialysis": pre_ser,
            }
            print('response_datauuuuuu',response_data)

            print(f"✅ GET response prepared with data for code: {code}")
            return Response(response_data, status=status.HTTP_200_OK)

        except Exception as e:
            print(f"💥 Error in DialysisdetailView GET: {str(e)}")
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    # def put(self, request, code):
    #     try:
    #         print(f"🔄 PUT request for dialysis details - Code: {code}")
    #         data = request.data
    #         print(f"📦 Received data for update: {json.dumps(data, indent=2)}")

    #         response_data = {}
    #         errors = {}

    #         # Update or create visit_main
    #         if 'visit_main' in data and data['visit_main']:
    #             visit_main_data = data['visit_main']
    #             print(f"🏥 Processing visit main data: {len(visit_main_data)} fields")
                
    #             visit_main = PatientVisitMainsLive.objects.filter(code=code, is_deactivate=False).first()
                
    #             if visit_main:
    #                 print(f"📝 Updating existing visit main: {code}")
    #                 serializer = PatientVisitMainsLiveSerializers(visit_main, data=visit_main_data, partial=True)
    #             else:
    #                 print(f"🆕 Creating new visit main: {code}")
    #                 visit_main_data['code'] = code
    #                 serializer = PatientVisitMainsLiveSerializers(data=visit_main_data)
                
    #             if serializer.is_valid():
    #                 saved_instance = serializer.save()
    #                 response_data['visit_main'] = serializer.data
    #                 print("✅ Visit main saved successfully")
    #             else:
    #                 errors['visit_main'] = serializer.errors
    #                 print(f"❌ Visit main errors: {serializer.errors}")

    #         # Update or create pre_dialysis
    #         if 'pre_dialysis' in data and data['pre_dialysis']:
    #             pre_data_list = data['pre_dialysis']
    #             if pre_data_list:
    #                 pre_data = pre_data_list[0]
    #                 print(f"💊 Processing pre dialysis data: {len(pre_data)} fields")
                    
    #                 pre_record = PreDialysisDetailsLive.objects.filter(visit_id=code, is_deactivate=False).first()
                    
    #                 if pre_record:
    #                     print(f"📝 Updating existing pre dialysis: {code}")
    #                     serializer = PreDialysisDetailsLiveSerializer(pre_record, data=pre_data, partial=True)
    #                 else:
    #                     print(f"🆕 Creating new pre dialysis: {code}")
    #                     pre_data['visit_id'] = code
    #                     pre_data['code'] = code
    #                     serializer = PreDialysisDetailsLiveSerializer(data=pre_data)
                    
    #                 if serializer.is_valid():
    #                     saved_instance = serializer.save()
    #                     response_data['pre_dialysis'] = serializer.data
    #                     print("✅ Pre dialysis saved successfully")
    #                 else:
    #                     errors['pre_dialysis'] = serializer.errors
    #                     print(f"❌ Pre dialysis errors: {serializer.errors}")

    #         # Handle intra_dialysis records
    #         if 'intra_dialysis' in data and data['intra_dialysis']:
    #             intra_records = []
    #             intra_errors = []
                
    #             print(f"⏰ Processing {len(data['intra_dialysis'])} intra dialysis records")
                
    #             # Delete existing records for this visit
    #             deleted_count = IntraDialysisPerHourInputLive.objects.filter(visit_id=code, is_deactivate=False).update(is_deactivate=True)
    #             print(f"🗑️ Deleted {deleted_count} existing intra dialysis records")
                
    #             for i, intra_data in enumerate(data['intra_dialysis']):
    #                 # Only create record if time is provided
    #                 if intra_data.get('time'):
    #                     intra_data['visit_id'] = code
    #                     intra_data['code'] = f"{code}_{i}"
                        
    #                     serializer = IntraDialysisPerHourInputLiveSerializer(data=intra_data)
    #                     if serializer.is_valid():
    #                         saved_instance = serializer.save()
    #                         intra_records.append(serializer.data)
    #                         print(f"✅ Intra dialysis record {i} saved successfully - Time: {intra_data['time']}")
    #                     else:
    #                         intra_errors.append({f"record_{i}": serializer.errors})
    #                         print(f"❌ Intra dialysis record {i} errors: {serializer.errors}")
                
    #             response_data['intra_dialysis'] = intra_records
    #             if intra_errors:
    #                 errors['intra_dialysis'] = intra_errors

    #         # If there are any errors, return them
    #         if errors:
    #             print(f"💥 Validation failed with errors: {errors}")
    #             return Response({
    #                 "error": "Validation failed",
    #                 "details": errors
    #             }, status=status.HTTP_400_BAD_REQUEST)

    #         print(f"🎉 PUT request completed successfully for code: {code}")
    #         return Response({
    #             "message": "Dialysis details updated successfully",
    #             "data": response_data
    #         }, status=status.HTTP_200_OK)

    #     except Exception as e:
    #         print(f"💥 Error in DialysisdetailView PUT: {str(e)}")
    #         import traceback
    #         traceback.print_exc()
    #         return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class DialysisdetailsaveView(APIView):
    def post(self, request):
        try:
            print("Creating new dialysis record")
            data = request.data
            print("Create data received:", data)

            response_data = {}
            visit_id = data.get('visit_id')

            # Create visit_main
            if 'visit_main' in data and data['visit_main']:
                visit_main_data = data['visit_main'].copy()
                visit_main_data['created_by'] = request.user.id
                
                serializer = PatientVisitMainsLiveSerializers(data=visit_main_data)
                if serializer.is_valid():
                    visit_main = serializer.save()
                    response_data['visit_main'] = serializer.data
                else:
                    return Response({"visit_main_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

            # Create intra_dialysis records
            if 'intra_dialysis' in data and data['intra_dialysis']:
                intra_records = []
                for intra_data in data['intra_dialysis']:
                    intra_data = intra_data.copy()
                    intra_data['visit_id'] = visit_id
                    intra_data['created_by'] = request.user.id
                    
                    serializer = IntraDialysisPerHourInputLiveSerializer(data=intra_data)
                    if serializer.is_valid():
                        intra_record = serializer.save()
                        intra_records.append(serializer.data)
                    else:
                        return Response({"intra_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)
                response_data['intra_dialysis'] = intra_records

            # Create pre_dialysis record
            if 'pre_dialysis' in data and data['pre_dialysis']:
                pre_data = data['pre_dialysis'][0].copy()
                pre_data['visit_id'] = visit_id
                pre_data['created_by'] = request.user.id
                
                serializer = PreDialysisDetailsLiveSerializer(data=pre_data)
                if serializer.is_valid():
                    pre_record = serializer.save()
                    response_data['pre_dialysis'] = serializer.data
                else:
                    return Response({"pre_dialysis_errors": serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

            response_data['visit_id'] = visit_id
            return Response(response_data, status=status.HTTP_201_CREATED)

        except Exception as e:
            print("Error in DialysisdetailsaveView POST:", e)
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)




def generate_random_id(prefix='PDD'):
    random_string = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"{prefix}{random_string}"


class PostDialysisDetailsListCreate(APIView):
    def get(self, request,code):
        print('the code in thksjakak is ',code)
        records = PostDialysisDetailsLive.objects.filter(visit_id_id=code,is_deactivate=False)
        
        print('the records are check ',records)
        serializer = PostDialysisDetailsLivesSerializer(records, many=True)
        print('the serializer post data is ',serializer.data)
        return Response(serializer.data)

class PostDialysisDetailsListCreateView(APIView):
    def get(self, request):
        print('second one')
        records = PostDialysisDetailsLive.objects.filter(is_deactivate=False)
        serializer = PostDialysisDetailsLivesSerializer(records, many=True)
        return Response(serializer.data)

    # def post(self, request):
    #     print('djkajlkaslksa')
    #     data = request.data.copy()
    #     print('datafdsajkl',data)
    #     data['code'] = generate_random_id('PDD')
    #     data['created_by'] = request.user.id
    #     print('==data==',data)
    #     value = PatientVisitMainsLive.objects.filter(code=data['visit_id']).update(dialysis_status='Discharged')
    #     print('the value of the avlie is ',value)
    #     serializer = PostDialysisDetailsLivesSerializer(data=data)
    #     if serializer.is_valid():
    #         serializer.save()
    #         return Response(serializer.data, status=status.HTTP_201_CREATED)
    #     print('errorsdsflsakkds',serializer.errors)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
    def post(self, request):
        print('--- Inside Post Dialysis POST API ---')
        data = request.data.copy()
        print('Incoming data:', data)

        # Assign defaults
        if not data.get('code'):
            data['code'] = generate_random_id('PDD')
        data['created_by'] = request.user.id

        # Update visit status
        PatientVisitMainsLive.objects.filter(code=data['visit_id']).update(dialysis_status='Closed')

        print('==data==',data['visit_id'])
        # --- STEP 1: Find existing record by related visit_id.code
        existing_record = PostDialysisDetailsLive.objects.filter(
            visit_id__code=data['visit_id'],
            is_deactivate=False
        ).last()
        print('=existing_record=',existing_record)
        # --- STEP 2: Convert visit_id (code) → actual instance
        try:
            visit_instance = PatientVisitMainsLive.objects.get(code=data['visit_id'])
        
            data['visit_id'] = visit_instance.pk  # serializer expects pk, not code
        except PatientVisitMainsLive.DoesNotExist:
            return Response({"error": "Invalid visit_id"}, status=status.HTTP_400_BAD_REQUEST)

        if existing_record:
            print('Updating existing Post Dialysis record:', existing_record.code)

        # --- STEP 3: Update existing record if found
            existing_record.branch_id = data.get('branch', existing_record.branch_id)
            existing_record.uhid_id = data.get('uhid', existing_record.uhid_id)
            existing_record.status_id = data.get('status', existing_record.status_id)
            existing_record.closing_attendent_id = data.get('closing_attendent', existing_record.closing_attendent_id)
            existing_record.completion_status_id = data.get('completion_status', existing_record.completion_status_id)
            existing_record.end_time = data.get('end_time', existing_record.end_time)
            existing_record.duration = data.get('duration', existing_record.duration)
            existing_record.next_day_dialysis = data.get('next_day_dialysis', existing_record.next_day_dialysis)
            existing_record.shift_id = data.get('shift', existing_record.shift_id)
            existing_record.bp_sitting_max = data.get('bp_sitting_max', existing_record.bp_sitting_max)
            existing_record.bp_sitting_min = data.get('bp_sitting_min', existing_record.bp_sitting_min)
            existing_record.bp_standing_max = data.get('bp_standing_max', existing_record.bp_standing_max)
            existing_record.bp_standing_min = data.get('bp_standing_min', existing_record.bp_standing_min)
            existing_record.respiration = data.get('respiration', existing_record.respiration)
            existing_record.pulse_sitting = data.get('pulse_sitting', existing_record.pulse_sitting)
            existing_record.pulse_standing = data.get('pulse_standing', existing_record.pulse_standing)
            existing_record.temperature = data.get('temperature', existing_record.temperature)
            existing_record.measured_wt = data.get('measured_wt', existing_record.measured_wt)
            existing_record.wheelchair_wt = data.get('wheelchair_wt', existing_record.wheelchair_wt)
            existing_record.prosthetic_wt = data.get('prosthetic_wt', existing_record.prosthetic_wt)
            existing_record.condition_assessment = data.get('condition_assessment', existing_record.condition_assessment)
            existing_record.prolonged_bleeding_at_punctured_sites = data.get('prolonged_bleeding_at_punctured_sites', existing_record.prolonged_bleeding_at_punctured_sites)
            existing_record.weight_lost = data.get('weight_lost', existing_record.weight_lost)
            existing_record.fluid_removed = data.get('fluid_removed', existing_record.fluid_removed)
            existing_record.uf_rate = data.get('uf_rate', existing_record.uf_rate)
            existing_record.heparin_left = data.get('heparin_left', existing_record.heparin_left)
            existing_record.total_heparin_infused = data.get('total_heparin_infused', existing_record.total_heparin_infused)
            existing_record.dialyzer_rating_id = data.get('dialyzer_rating', existing_record.dialyzer_rating_id)
            existing_record.bruit_thrill_id = data.get('bruit_thrill', existing_record.bruit_thrill_id)
            existing_record.minimum_bp_max = data.get('minimum_bp_max', existing_record.minimum_bp_max)
            existing_record.minimum_bp_min = data.get('minimum_bp_min', existing_record.minimum_bp_min)
            existing_record.minimum_bp_time = data.get('minimum_bp_time', existing_record.minimum_bp_time)
            existing_record.dialysis_odometer_end_eating = data.get('dialysis_odometer_end_eating', existing_record.dialysis_odometer_end_eating)
            existing_record.completion_notes = data.get('completion_notes', existing_record.completion_notes)
            existing_record.next_pre_dialysis_notes = data.get('next_pre_dialysis_notes', existing_record.next_pre_dialysis_notes)

            existing_record.updated_by = request.user.id
            existing_record.save()
            # serializer = PostDialysisDetailsLivesSerializer(existing_record, data=data)
            # if serializer.is_valid():
            #     serializer.save(updated_by=request.user.id)
            #     print('✅ Existing record updated successfully')
            #     return Response({
            #         "message": "Existing Post Dialysis record updated successfully",
            #         "data": serializer.data
            #     }, status=status.HTTP_200_OK)
            # else:
            #     print('❌ Validation errors during update:', serializer.errors)
            #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # --- STEP 4: Otherwise create new record
        print('Creating NEW Post Dialysis record...')
        serializer = PostDialysisDetailsoNELiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            print('✅ New Post Dialysis record created successfully')
            return Response({
                "message": "New Post Dialysis record created successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        else:
            print('❌ Validation errors during creation:', serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PostDialysisDetailsRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return PostDialysisDetailsLive.objects.get(code=code, is_deactivate=False)
        except PostDialysisDetailsLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PostDialysisDetailsLiveSerializer(records)
            return Response(serializer.data)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data = request.data.copy()
            data['updated_by'] = request.user.id
            serializer = PostDialysisDetailsLiveSerializer(records, data=data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.is_deactivate = True
            records.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)
    
class PreDialysisDetailsRetrieveUpdateView(APIView):
    def get_object(self, code):
        try:
            return PreDialysisDetailsLive.objects.get(cannulation_nurse=code, is_deactivate=False)
        except PreDialysisDetailsLive.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PreDialysisDetailsLiveSerializer(records)
            return Response(serializer.data)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        print('the code is ',code )
        records = self.get_object(code)
        print('the rec0ord fotr the pre dialysis is ',records)
        if records:
            data = request.data.copy()
            serializer = PreDialysisDetailsLiveSerializer(records, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        records = self.get_object(code)
        if records:
            records.is_deactivate = True
            records.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)
    
    
    
class predialysisgetdata(APIView):
    def get(self, request ,visit_id):
        print('dkkdakc ',visit_id)
        
        records = PreDialysisDetailsLive.objects.filter(visit_id__visit_id=visit_id, is_deactivate=False).last()
        print('yyyyords',records)
        if records is None:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = PreDialysisDetailsLiSerializer(records)
        print('prediiiiiakuu',serializer.data)
        return Response(serializer.data)
    