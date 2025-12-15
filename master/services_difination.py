from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from Bbhimsv2_backend.utils import save_audit
class IpdPackageMasterCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = IpdPackageMasterLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = IpdPackageMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)
        data = request.data.copy()
        data['code'] = generate_random_id('IPDP')
        data['branch'] = request.user.branch.id
        serializer = IpdPackageMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IpdPackageMasterLiveRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return IpdPackageMasterLive.objects.get(pk=pk, is_deactivate=False)
        except IpdPackageMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = IpdPackageMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = IpdPackageMasterLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            record.is_deactivate = True
            record.save()
            return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)


class IpdPackageTempCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = IpdPackageTempLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = IpdPackageTempLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)
        data = request.data.copy()
        data['code'] = generate_random_id('IPDP')
        data['branch'] = request.user.branch.id
        serializer = IpdPackageTempLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IpdPackageTempLiveRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return IpdPackageTempLive.objects.get(pk=pk, is_deactivate=False)
        except IpdPackageTempLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageTempLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = IpdPackageTempLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = IpdPackageTempLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            record.is_deactivate = True
            record.save()
            return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)


class IpdPackageMainCreateView(APIView):
    def get(self, request):
        records = IpdPackageMainLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = IpdPackageMainLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = IpdPackageMainLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IpdPackageMainLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return IpdPackageMainLive.objects.get(pk=pk, is_deactivate=False)
        except IpdPackageMainLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageMainLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageMainLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageMainLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.is_deactivate = True
            record.save()
            return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)


class IpdPackageSubCreateView(APIView):
    def get(self, request):
        records = IpdPackageSubLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = IpdPackageSubLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = IpdPackageSubLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class IpdPackageSubLiveRetrieveUpdateDestroyView(APIView):
    def get_object(self, pk):
        try:
            return IpdPackageSubLive.objects.get(pk=pk, is_deactivate=False)
        except IpdPackageSubLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageSubLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageSubLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = IpdPackageSubLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.is_deactivate = True
            record.save()
            return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)


#==================== Service Master 18/07/2025 Mantu ==============================
class ServiceMasterCreateView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ServiceMasterLive.objects.filter(
            branch=request.user.branch.id,
            is_deactivate=False
        )
        serializer = ServiceMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('SER')
        data['branch'] = request.user.branch.id

        serializer = ServiceMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ServiceMasterLive",
                object_id=instance.code,
                description=f"Service Master created: {instance}",
                user=request.user
            )

            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class ServiceMasterLiveRetrieveUpdateDestroyView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ServiceMasterLive.objects.get(code=code, is_deactivate=False)
        except ServiceMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ServiceMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        old_name = record.service_name

        serializer = ServiceMasterLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ServiceMasterLive",
                object_id=code,
                description=f"Service Master updated: {old_name} → {updated_instance}",
                user=request.user
            )

            return Response({
                'message': 'Record updated successfully.',
                'data': serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        old_name = record.service_name

        serializer = ServiceMasterLiveSerializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT — PARTIAL UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ServiceMasterLive",
                object_id=code,
                description=f"Service Master partially updated: {old_name} → {updated_instance}",
                user=request.user
            )

            return Response({
                'message': 'Record updated successfully.',
                'data': serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.service_name

        record.is_deactivate = True
        record.save()

        # 🔥 AUDIT — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ServiceMasterLive",
            object_id=code,
            description=f"Service Master deactivated: {deleted_name}",
            user=request.user
        )

        return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)


class ServiceMasterLiveRetrieveUpdateDestroyViewforcode(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            print('the code is', code)
            # Fetch all services for the given sub department
            return ServiceMasterLive.objects.filter(
                service_sub_department=code,
                is_deactivate=False
            )
        except Exception as e:
            print("Error fetching services:", e)
            return None

    def get(self, request, code):
        records = self.get_object(code)
        print('Sub-department code:', code)
        
        if records is not None and records.exists():
            print('Number of services:', records.count())

            all_tests = []  # to collect all related ServiceTestLive objects

            for rec in records:
                print(f'Service code: {rec.code} | Service name: {rec.service_name}')
                
                # Fetch all ServiceTestLive linked by service code
                service_tests = ServiceTestLive.objects.filter(test_name=rec.code, is_deactivate=False)
                print('Associated Service Tests:', service_tests)

                # Extend the list with these test objects
                all_tests.extend(list(service_tests))

            # Remove duplicates if any (optional)
            all_tests = list(set(all_tests))

            # Serialize all collected test data
            serializer = ServiceTestLiveSerializer(all_tests, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response({'error': 'No records found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)
        print('the request data is',request.data)
        data=request.data.copy()
        record = self.get_object(code)
        print('the record for the service master is ',record)
        if record:
            serializer = ServiceMasterLiveSerializer(record, data=request.data)
            print('the serializer is valid or not ',serializer.is_valid())
            if serializer.is_valid():
                serializer.save()
                print('thr  serializer data is ',serializer.data)
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            print('the error was in the ',serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, code):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record:
            serializer = ServiceMasterLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record is None:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        record.is_deactivate = True
        record.save()
        return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)


#==================== Service Test(Range Definition) 18/07/2025 Mantu ==============================

# class ServiceRangeCreateView(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         records = ServiceTestLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
#         serializer = ServiceTestLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

#         data = request.data.copy()
#         data['code'] = generate_random_id('SERT')
#         data['branch'] = request.user.branch.id
#         data['created_by'] = request.user.id
#         data['updated_by'] = request.user.id
#         serializer = ServiceTestLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({
#                 'message': 'Record created successfully.',
#                 'data': serializer.data
#             }, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class ServiceRangeLiveRetrieveUpdateDestroyView(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get_object(self, code):
#         try:
#             return ServiceTestLive.objects.get(code=code, is_deactivate=False)
#         except ServiceTestLive.DoesNotExist:
#             return None

#     def get(self, request, code):
#         record = self.get_object(code)
#         if record:
#             serializer = ServiceTestLiveSerializer(record)
#             return Response(serializer.data)
#         return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, code):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

#         record = self.get_object(code)
#         if record:
#             serializer = ServiceTestLiveSerializer(record, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response({
#                     'message': 'Record updated successfully.',
#                     'data': serializer.data
#                 })
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#     def patch(self, request, code):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

#         record = self.get_object(code)
#         if record:
#             serializer = ServiceTestLiveSerializer(record, data=request.data, partial=True)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response({
#                     'message': 'Record updated successfully.',
#                     'data': serializer.data
#                 })
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, code):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

#         record = self.get_object(code)
#         if record is None:
#             return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#         record.is_deactivate = True
#         record.save()
#         return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)

#==================== Profile (Profile Definition) 18/07/2025 Mantu ==============================
class ProfileMasterCreateView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ProfileMasterLive.objects.filter(is_deactivate=False)
        serializer = ProfileMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        print("====data===", data)
        data['code'] = generate_random_id('PROF')
        data['branch'] = request.user.branch.id

        serializer = ProfileMasterLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()  # Save and get instance

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ProfileMasterLive",
                object_id=instance.code,
                description=f"Profile created: {instance}",
                user=request.user,
            )

            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)

        print("++error===", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileMainCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ProfileMasterLive.objects.filter(is_deactivate=False)
        serializer = ProfileMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('PROF')
        data['branch'] = request.user.branch.id

        serializer = ProfileMasterLiveSerializerView(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ProfileMasterLive",
                object_id=instance.code,
                description=f"Profile created: {instance}",
                user=request.user,
            )

            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileMasterRetrieveUpdateDestroyView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ProfileMasterLive.objects.get(code=code, is_deactivate=False)
        except ProfileMasterLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ProfileMasterLiveSerializerView(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        old_name = record.profile_name if hasattr(record, "profile_name") else str(record)

        serializer = ProfileMasterLiveSerializerView(record, data=request.data)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ProfileMasterLive",
                object_id=updated_instance.code,
                description=f"Profile updated: '{old_name}' → '{updated_instance}'",
                user=request.user,
            )

            return Response({
                'message': 'Record updated successfully.',
                'data': serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        old_name = record.profile_name if hasattr(record, "profile_name") else str(record)

        serializer = ProfileMasterLiveSerializerView(record, data=request.data, partial=True)
        if serializer.is_valid():
            updated_instance = serializer.save()

            # 🔥 AUDIT LOG — UPDATE (PATCH)
            save_audit(
                request=request,
                action="UPDATE",
                model_name="ProfileMasterLive",
                object_id=updated_instance.code,
                description=f"Profile updated (patch): '{old_name}' → '{updated_instance}'",
                user=request.user,
            )

            return Response({
                'message': 'Record updated successfully.',
                'data': serializer.data
            })

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        record = self.get_object(code)
        if not record:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        name = record.profile_name if hasattr(record, "profile_name") else str(record)

        # Soft delete
        record.is_deactivate = True
        record.save()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ProfileMasterLive",
            object_id=record.code,
            description=f"Profile deactivated: {name}",
            user=request.user,
        )

        return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)


#==================== Profile Sub (Profile Definition) 22/07/2025 Mantu ==============================
class ProfileServiceCreateView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ProfileServiceLive.objects.filter(is_deactivate=False)
        serializer = ProfileServiceLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

        data = request.data.copy()
        print("++data==",data)
        data['code'] = generate_random_id('PROF')
        data['branch'] = request.user.branch.id

        serializer = ProfileServiceLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
            print("error===",)
        # print("error---",seializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileServiceRetrieveUpdateDestroyView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return ProfileServiceLive.objects.get(code=code, is_deactivate=False)
        except ProfileServiceLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = ProfileServiceLiveSerializerView(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record:
            serializer = ProfileServiceLiveSerializerView(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record:
            serializer = ProfileServiceLiveSerializerView(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record is None:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        record.is_deactivate = True
        record.save()
        return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)
    
class ProfileServiceViewRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, profile_id):
        try:
            return ProfileServiceLive.objects.filter(profile_name_id=profile_id, is_deactivate=False)
        except ProfileServiceLive.DoesNotExist:
            return None

    def get(self, request, profile_id=None):
        record = self.get_object(profile_id)
        if record:
            serializer = ProfileServiceLiveSerializer(record, many=True)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)
    
#==================== Package Master (Package Definition) 22/07/2025 Mantu ==============================

class PackageMasterCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        branch = request.user.branch
        records = OpdPackageMasterLive.objects.filter(is_deactivate=False, branch=branch)
        serializer = OpdPackageMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

        data = request.data.copy()
        data['code'] = generate_random_id('OPDP')
        data['branch'] = request.user.branch.id

        serializer = OpdPackageMasterLiveSerializer(data=data)
        if serializer.is_valid():
            instance = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="OpdPackageMasterLive",
                object_id=instance.code,
                description=f"Package created: {instance}",
                user=request.user
            )

            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PackageMasterRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return OpdPackageMasterLive.objects.get(pk=pk, is_deactivate=False)
        except OpdPackageMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = OpdPackageMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:

            old_name = record.package_name

            serializer = OpdPackageMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="OpdPackageMasterLive",
                    object_id=pk,
                    description=f"Package updated: {old_name} → {updated_instance}",
                    user=request.user
                )

                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:

            old_name = record.package_name

            serializer = OpdPackageMasterLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                updated_instance = serializer.save()

                # 🔥 AUDIT LOG — PARTIAL UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="OpdPackageMasterLive",
                    object_id=pk,
                    description=f"Package partially updated: {old_name} → {updated_instance}",
                    user=request.user
                )

                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record is None:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        deleted_name = record.package_name

        record.is_deactivate = True
        record.save()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="OpdPackageMasterLive",
            object_id=pk,
            description=f"Package deactivated: {deleted_name}",
            user=request.user
        )

        return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)


# class PackageMasterCreateView(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get(self, request):
#         branch=request.user.branch
#         records = OpdPackageMasterLive.objects.filter(is_deactivate=False,branch=branch)
#         serializer = OpdPackageMasterLiveSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

#         data = request.data.copy()
#         data['code'] = generate_random_id('OPDP')
#         data['branch'] = request.user.branch.id

#         serializer = OpdPackageMasterLiveSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({
#                 'message': 'Record created successfully.',
#                 'data': serializer.data
#             }, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class PackageMasterRetrieveUpdateDestroyView(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def get_object(self, pk):
#         try:
#             return OpdPackageMasterLive.objects.get(pk=pk, is_deactivate=False)
#         except OpdPackageMasterLive.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         record = self.get_object(pk)
#         if record:
#             serializer = OpdPackageMasterLiveSerializer(record)
#             return Response(serializer.data)
#         return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

#         record = self.get_object(pk)
#         if record:
#             serializer = OpdPackageMasterLiveSerializer(record, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response({
#                     'message': 'Record updated successfully.',
#                     'data': serializer.data
#                 })
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#     def patch(self, request, pk):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

#         record = self.get_object(pk)
#         if record:
#             serializer = OpdPackageMasterLiveSerializer(record, data=request.data, partial=True)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response({
#                     'message': 'Record updated successfully.',
#                     'data': serializer.data
#                 })
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#     def delete(self, request, pk):
#         if not request.user.is_admin:
#             return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

#         record = self.get_object(pk)
#         if record is None:
#             return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

#         record.is_deactivate = True
#         record.save()
#         return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)

#==================== Package Service Temp (Package Definition) 22/07/2025 Mantu ==============================
class OpdPackageServiceTempCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = OpdPackageServiceTempLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = OpdPackageServiceTempLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

        data = request.data.copy()
        data['code'] = generate_random_id('OPDP')
        data['branch'] = request.user.branch.id

        serializer = OpdPackageServiceTempLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OpdPackageServiceTempRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return OpdPackageServiceTempLive.objects.get(pk=pk, is_deactivate=False)
        except OpdPackageServiceTempLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = OpdPackageServiceTempLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = OpdPackageServiceTempLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = OpdPackageServiceTempLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record is None:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        record.delete()
        return Response({'message': 'Record deleted successfully.'}, status=status.HTTP_200_OK)

class PackageServiceTempViewRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, package_id):
        try:
            return OpdPackageServiceTempLive.objects.filter(package_name_id=package_id, is_deactivate=False)
        except OpdPackageServiceTempLive.DoesNotExist:
            return None

    def get(self, request, package_id=None):
        record = self.get_object(package_id)
        if record:
            serializer = OpdPackageServiceTempLiveSerializer(record, many=True)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)
    
#==================== Package Service (Package Definition) 23/07/2025 Mantu ==============================
class OpdPackageServiceCreateView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get(self, request):
        records = OpdPackageServiceLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = OpdPackageServiceLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

        data = request.data.copy()
        data['code'] = generate_random_id('OPDP')
        data['branch'] = request.user.branch.id

        serializer = OpdPackageServiceLiveSerializerView(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OpdPackageServiceRetrieveUpdateDestroyView(APIView):
    # authentication_classes = [JWTAuthentication]
    # permission_classes = [IsAuthenticated]

    def get_object(self, code):
        try:
            return OpdPackageServiceLive.objects.get(code=code, is_deactivate=False)
        except OpdPackageServiceLive.DoesNotExist:
            return None

    def get(self, request, code):
        record = self.get_object(code)
        if record:
            serializer = OpdPackageServiceLiveSerializerView(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record:
            serializer = OpdPackageServiceLiveSerializerView(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record:
            serializer = OpdPackageServiceLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, code):
        # if not request.user.is_admin:
        #     return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        if record is None:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        record.delete()
        return Response({'message': 'Record deleted successfully.'}, status=status.HTTP_200_OK)

class PackageServiceViewRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, package_id):
        try:
            return OpdPackageServiceLive.objects.filter(package_name_id=package_id, is_deactivate=False)
        except OpdPackageServiceLive.DoesNotExist:
            return None

    def get(self, request, package_id=None):
        record = self.get_object(package_id)
        if record:
            serializer = OpdPackageServiceLiveSerializer(record, many=True)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)
    
#==================== Package Service (Package Definition) 22/07/2025 Mantu ==============================
class ServiceChargeMasterCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = ServiceChargeMasterLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = ServiceChargeMasterLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

        data = request.data.copy()
        data['code'] = generate_random_id('SRVC')
        data['branch'] = request.user.branch.id

        serializer = ServiceChargeMasterLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ServiceChargeMasterRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return ServiceChargeMasterLive.objects.get(pk=pk, is_deactivate=False)
        except ServiceChargeMasterLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = ServiceChargeMasterLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = ServiceChargeMasterLiveSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def patch(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            serializer = ServiceChargeMasterLiveSerializer(record, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'message': 'Record updated successfully.',
                    'data': serializer.data
                })
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can delete.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record is None:
            return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

        record.delete()
        return Response({'message': 'Record deleted successfully.'}, status=status.HTTP_200_OK)



class ServiceChargeMasterViewRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, tariff_id):
        try:
            return ServiceChargeMasterLive.objects.filter(tariff_name_id=tariff_id, is_deactivate=False)
        except ServiceChargeMasterLive.DoesNotExist:
            return None

    def get(self, request, tariff_id=None):
        record = self.get_object(tariff_id)
        if record:
            serializer = ServiceChargeMasterLiveSerializer(record, many=True)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)



def dddd(request):
    aa=BedChargeLive.objects.filter(ward_type_id='Sample').delete()
    print("okkk",aa)