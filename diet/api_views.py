from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from mainapp.id_configure import *
from django.shortcuts import render,get_object_or_404
from rest_framework_simplejwt.tokens import AccessToken 
from datetime import timedelta
from django.utils import timezone
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .serializers import *
from .models import *



class DietFoodsListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DietFoodsLive.objects.filter(is_deactivate=False)
        serializer = DietFoodsLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can create records."}, status=status.HTTP_403_FORBIDDEN)
        
        data = request.data.copy()
        data['created_by_id'] = request.user.id
        data['code'] = generate_random_id('ABC')

        serializer = DietFoodsLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DietFoodsRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(DietFoodsLive, code=code, is_deactivate=False)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = DietFoodsLiveSerializer(record)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can update."}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        data=request.data.copy()
        data['updated_by_id'] = request.user.id
        serializer = DietFoodsLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can delete."}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response({"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT)



class DoctorPrescriptionListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = DoctorPrescriptionLive.objects.filter(is_deactivate=False)
        serializer = DoctorPrescriptionLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can create records."}, status=status.HTTP_403_FORBIDDEN)
        
        data = request.data.copy()
        data['created_by_id'] = request.user.id
        data['code'] = generate_random_id('ABC')

        serializer = DoctorPrescriptionLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class DoctorPrescriptionRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(DoctorPrescriptionLive, code=code, is_deactivate=False)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = DoctorPrescriptionLiveSerializer(record)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can update."}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        data=request.data.copy()
        data['updated_by_id'] = request.user.id
        serializer = DoctorPrescriptionLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can delete."}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response({"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT)


class FoodChartListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = FoodChartLive.objects.filter(is_deactivate=False)
        serializer = FoodChartLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can create records."}, status=status.HTTP_403_FORBIDDEN)
        
        data = request.data.copy()
        data['created_by_id'] = request.user.id
        data['code'] = generate_random_id('ABC')

        serializer = FoodChartLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FoodChartRetrieveUpdateDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, code):
        return get_object_or_404(FoodChartLive, code=code, is_deactivate=False)

    def get(self, request, code):
        record = self.get_object(code)
        serializer = FoodChartLiveSerializer(record)
        return Response(serializer.data)

    def put(self, request, code):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can update."}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        data=request.data.copy()
        data['updated_by_id'] = request.user.id
        serializer = FoodChartLiveSerializer(record, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, code):
        if not request.user.is_staff:
            return Response({"detail": "Only admin users can delete."}, status=status.HTTP_403_FORBIDDEN)

        record = self.get_object(code)
        record.is_deactivate = True
        record.save()
        return Response({"detail": "Marked as deactivated."}, status=status.HTTP_204_NO_CONTENT)
