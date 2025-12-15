from .models import *
from .serializers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from mainapp.id_configure import *
#==================== Ward Category Master 29/07/2025 Mantu ==============================
class AdmissionCreateView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = AdmissionInfosLive.objects.filter(branch=request.user.branch.id, is_deactivate=False)
        serializer = AdmissionInfosLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can create.'}, status=status.HTTP_403_FORBIDDEN)

        data = request.data.copy()
        data['code'] = generate_random_id('ADM')
        data['admission_id']=generate_unique_id('AdmissionInfos')
        data['branch'] = request.user.branch.id
        data['created_by'] = request.user.id
        data['updated_by'] = request.user.id
        serializer = AdmissionInfosLiveSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Record created successfully.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdmissionInfosCateLiveRetrieveUpdateDestroyView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return AdmissionInfosLive.objects.get(pk=pk, is_deactivate=False)
        except AdmissionInfosLive.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = AdmissionInfosLiveSerializer(record)
            return Response(serializer.data)
        return Response({'error': 'Record not found.'}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        if not request.user.is_admin:
            return Response({'error': 'Only admin can update.'}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(pk)
        if record:
            data = request.data.copy()
            data['updated_by'] = request.user.id
            serializer = AdmissionInfosLiveSerializer(record, data=data)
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
            data = request.data.copy()
            data['updated_by'] = request.user.id
            serializer = AdmissionInfosLiveSerializer(record, data=data, partial=True)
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

        # record.is_deactivate = True
        record.delete()
        return Response({'message': 'Record deactivated successfully.'}, status=status.HTTP_200_OK)
