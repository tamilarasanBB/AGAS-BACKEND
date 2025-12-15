from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *
from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic import ListView, UpdateView, CreateView, DetailView
from .models import *
import requests
import json
from django.db import transaction
from django.contrib import messages
from django.urls import resolve, reverse
import jwt
from django.contrib.auth import logout
from django.http.request import HttpRequest
from django.http.response import HttpResponseRedirect
from .api_serializers import *
from django.conf import settings

# VitalSignLive APIs
class VitalSignLiveListCreateView(generics.ListCreateAPIView):
    queryset = VitalSignLive.objects.all()
    serializer_class = VitalSignLiveSerializer

class VitalSignLiveRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = VitalSignLive.objects.all()
    serializer_class = VitalSignLiveSerializer
    lookup_field = 'code'
    



class NursingNotesSubListCreateView(APIView):
    def get(self, request):
        records = NursingNotesSub.objects.all()
        serializer = NursingNotesSubSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()# make a mutable copy
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        serializer = NursingNotesSubSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class NursingNotesSubRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return NursingNotesSub.objects.get(code=code)
        except NursingNotesSub.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = NursingNotesSubSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    # from rest_framework.generics import get_object_or_404

    # def get(self, request, code):
    #     record = get_object_or_404(NursingNotesSub, code=code)
    #     serializer = NursingNotesSubSerializer(record)
    #     return Response(serializer.data)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = NursingNotesSubSerializer(records, data=request.data)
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
    
    
class AdviceListCreateView(APIView):
    def get(self, request):
        records = Advice.objects.all()
        serializer = AdviceSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        serializer = AdviceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AdviceRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return Advice.objects.get(code=code)
        except Advice.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = AdviceSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = AdviceSerializer(records, data=request.data)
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
    
    

class ChemotherapyTreatmentSheetListCreateView(APIView):
    def get(self, request):
        records = ChemotherapyTreatmentSheet.objects.all()
        serializer = ChemotherapyTreatmentSheetSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        serializer = ChemotherapyTreatmentSheetSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ChemotherapyTreatmentSheetRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ChemotherapyTreatmentSheet.objects.get(code=code)
        except ChemotherapyTreatmentSheet.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ChemotherapyTreatmentSheetSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ChemotherapyTreatmentSheetSerializer(records, data=request.data)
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
    
    
class ChemotherapyTreatmentSheetSubListCreateView(APIView):
    def get(self, request):
        records = ChemotherapyTreatmentSheetSub.objects.all()
        serializer = ChemotherapyTreatmentSheetSubSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = ChemotherapyTreatmentSheetSubSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ChemotherapyTreatmentSheetSubRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ChemotherapyTreatmentSheetSub.objects.get(code=code)
        except ChemotherapyTreatmentSheetSub.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ChemotherapyTreatmentSheetSubSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ChemotherapyTreatmentSheetSubSerializer(records, data=request.data)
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
    

class ConsentChemotherapyListCreateView(APIView):
    def get(self, request):
        records = ConsentChemotherapy.objects.all()
        serializer = ConsentChemotherapySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = ConsentChemotherapySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ConsentChemotherapyRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ConsentChemotherapy.objects.get(code=code)
        except ConsentChemotherapy.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ConsentChemotherapySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ConsentChemotherapySerializer(records, data=request.data)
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
    
    
class ConsentKidneyDialysisListCreateView(APIView):
    def get(self, request):
        records = ConsentKidneyDialysis.objects.all()
        serializer = ConsentKidneyDialysisSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = ConsentKidneyDialysisSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ConsentKidneyDialysisRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ConsentKidneyDialysis.objects.get(code=code)
        except ConsentKidneyDialysis.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ConsentKidneyDialysisSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ConsentKidneyDialysisSerializer(records, data=request.data)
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
    
class DiagnosisListCreateView(APIView):
    def get(self, request):
        records = Diagnosis.objects.all()
        serializer = DiagnosisSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = DiagnosisSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DiagnosisRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return Diagnosis.objects.get(code=code)
        except Diagnosis.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DiagnosisSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = DiagnosisSerializer(records, data=request.data)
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
    
    
class DoctorNotesListCreateView(APIView):
    def get(self, request):
        records = DoctorNotesLive.objects.all()
        serializer = DoctorNotesLiveSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        serializer = DoctorNotesLiveSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DoctorNotesRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return DoctorNotes.objects.get(code=code)
        except DoctorNotes.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DoctorNotesLiveSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = DoctorNotesLiveSerializer(records, data=request.data)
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
    
    
class EmrInfoListCreateView(APIView):
    def get(self, request):
        records = EmrInfo.objects.all()
        serializer = EmrInfoSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = EmrInfoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmrInfoRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return EmrInfo.objects.get(code=code)
        except EmrInfo.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = EmrInfoSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmrInfoSerializer(records, data=request.data)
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
    
    
class ExaminationListCreateView(APIView):
    def get(self, request):
        records = Examination.objects.all()
        serializer = ExaminationSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = ExaminationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ExaminationRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return Examination.objects.get(code=code)
        except Examination.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ExaminationSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ExaminationSerializer(records, data=request.data)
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
    
    
class HistoryListCreateView(APIView):
    def get(self, request):
        records = History.objects.all()
        serializer = HistorySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = HistorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class HistoryRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return History.objects.get(code=code)
        except History.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = HistorySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = HistorySerializer(records, data=request.data)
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
    
    
class InvestigationProcedureListCreateView(APIView):
    def get(self, request):
        records = InvestigationProcedure.objects.all()
        serializer = InvestigationProcedureSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = InvestigationProcedureSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class InvestigationProcedureRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return InvestigationProcedure.objects.get(code=code)
        except InvestigationProcedure.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = InvestigationProcedureSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = InvestigationProcedureSerializer(records, data=request.data)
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
    
    
class MedicalCertificatesListCreateView(APIView):
    def get(self, request):
        records = MedicalCertificates.objects.all()
        serializer = MedicalCertificatesSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id

        serializer = MedicalCertificatesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MedicalCertificatesRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return MedicalCertificates.objects.get(code=code)
        except MedicalCertificates.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = MedicalCertificatesSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = MedicalCertificatesSerializer(records, data=request.data)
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
    
    
class NursingNotesListCreateView(APIView):
    def get(self, request):
        records = NursingNotes.objects.all()
        serializer = NursingNotesSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = NursingNotesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class NursingNotesRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return NursingNotes.objects.get(code=code)
        except NursingNotes.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = NursingNotesSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = NursingNotesSerializer(records, data=request.data)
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
    
    
class PatientAllergyListCreateView(APIView):
    def get(self, request):
        records = PatientAllergy.objects.all()
        serializer = PatientAllergySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = PatientAllergySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PatientAllergyRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return PatientAllergy.objects.get(code=code)
        except PatientAllergy.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PatientAllergySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = PatientAllergySerializer(records, data=request.data)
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
    
    
class PatientImmunizationListCreateView(APIView):
    def get(self, request):
        records = PatientImmunization.objects.all()
        serializer = PatientImmunizationSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = PatientImmunizationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PatientImmunizationRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return PatientImmunization.objects.get(code=code)
        except PatientImmunization.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PatientImmunizationSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = PatientImmunizationSerializer(records, data=request.data)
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
    
    
class PreMedicineMainListCreateView(APIView):
    def get(self, request):
        records = PreMedicineMain.objects.all()
        serializer = PreMedicineMainSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = PreMedicineMainSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PreMedicineMainRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return PreMedicineMain.objects.get(code=code)
        except PreMedicineMain.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PreMedicineMainSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = PreMedicineMainSerializer(records, data=request.data)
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
    
    
class PresentingComplaintListCreateView(APIView):
    def get(self, request):
        records = PresentingComplaint.objects.all()
        serializer = PresentingComplaintSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = PresentingComplaintSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PresentingComplaintRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return PresentingComplaint.objects.get(code=code)
        except PresentingComplaint.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PresentingComplaintSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = PresentingComplaintSerializer(records, data=request.data)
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
    
class TriageInfoListCreateView(APIView):
    def get(self, request):
        records = TriageInfo.objects.all()
        serializer = TriageInfoSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = TriageInfoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TriageInfoRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return TriageInfo.objects.get(code=code)
        except TriageInfo.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = TriageInfoSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = TriageInfoSerializer(records, data=request.data)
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
    
class DentalTreatmentDetailsMainListCreateView(APIView):
    def get(self, request):
        records = DentalTreatmentDetailsMain.objects.all()
        serializer = DentalTreatmentDetailsMainSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = DentalTreatmentDetailsMainSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DentalTreatmentDetailsMainRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return DentalTreatmentDetailsMain.objects.get(code=code)
        except DentalTreatmentDetailsMain.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DentalTreatmentDetailsMainSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = DentalTreatmentDetailsMainSerializer(records, data=request.data)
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
    
class InformedConsentListCreateView(APIView):
    def get(self, request):
        records = InformedConsent.objects.all()
        serializer = InformedConsentSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id

        serializer = InformedConsentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class InformedConsentRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return InformedConsent.objects.get(code=code)
        except InformedConsent.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = InformedConsentSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = InformedConsentSerializer(records, data=request.data)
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
    
class PreProceduralChecklistListCreateView(APIView):
    def get(self, request):
        records = PreProceduralChecklist.objects.all()
        serializer = PreProceduralChecklistSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id

        serializer = PreProceduralChecklistSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PreProceduralChecklistRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return PreProceduralChecklist.objects.get(code=code)
        except PreProceduralChecklist.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PreProceduralChecklistSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = PreProceduralChecklistSerializer(records, data=request.data)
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
    
class ReferralFormListCreateView(APIView):
    def get(self, request):
        records = ReferralForm.objects.all()
        serializer = ReferralFormSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = ReferralFormSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ReferralFormRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ReferralForm.objects.get(code=code)
        except ReferralForm.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ReferralFormSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ReferralFormSerializer(records, data=request.data)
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
    
class ReferralNotesListCreateView(APIView):
    def get(self, request):
        records = ReferralNotes.objects.all()
        serializer = ReferralNotesSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id

        serializer = ReferralNotesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ReferralNotesRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return ReferralNotes.objects.get(code=code)
        except ReferralNotes.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = ReferralNotesSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = ReferralNotesSerializer(records, data=request.data)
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
    
    
class CaseSummeryListCreateView(APIView):
    def get(self, request):
        records = CaseSummery.objects.all()
        serializer = CaseSummerySerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id

        serializer = CaseSummerySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CaseSummeryRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return CaseSummery.objects.get(code=code)
        except CaseSummery.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = CaseSummerySerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = CaseSummerySerializer(records, data=request.data)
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
    
    
class DentalTreatmentDetailsSubListCreateView(APIView):
    def get(self, request):
        records = DentalTreatmentDetailsSub.objects.all()
        serializer = DentalTreatmentDetailsSubSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = DentalTreatmentDetailsSubSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DentalTreatmentDetailsSubRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return DentalTreatmentDetailsSub.objects.get(code=code)
        except DentalTreatmentDetailsSub.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = DentalTreatmentDetailsSubSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = DentalTreatmentDetailsSubSerializer(records, data=request.data)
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
    
class InvestigationProcedureTempListCreateView(APIView):
    def get(self, request):
        records = InvestigationProcedureTemp.objects.all()
        serializer = InvestigationProcedureTempSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = InvestigationProcedureTempSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class InvestigationProcedureTempRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return InvestigationProcedureTemp.objects.get(code=code)
        except InvestigationProcedureTemp.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = InvestigationProcedureTempSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = InvestigationProcedureTempSerializer(records, data=request.data)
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
    
class EmrInfoRecordListCreateView(APIView):
    def get(self, request):
        records = EmrInfoRecord.objects.all()
        serializer = EmrInfoRecordSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        
        serializer = EmrInfoRecordSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class EmrInfoRecordRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return EmrInfoRecord.objects.get(code=code)
        except EmrInfoRecord.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = EmrInfoRecordSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = EmrInfoRecordSerializer(records, data=request.data)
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
    
    
class InvestigationProcedureSubListCreateView(APIView):
    def get(self, request):
        records = InvestigationProcedureSub.objects.all()
        serializer = InvestigationProcedureSubSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id

        serializer = InvestigationProcedureSubSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class InvestigationProcedureSubRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return InvestigationProcedureSub.objects.get(code=code)
        except InvestigationProcedureSub.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = InvestigationProcedureSubSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = InvestigationProcedureSubSerializer(records, data=request.data)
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
    
class PreMedicineSubListCreateView(APIView):
    def get(self, request):
        records = PreMedicineSubLive.objects.filter(is_deactivate=False)
        print("Records:kdsajfka", records)
        serializer = PreMedicineSubSerializer(records, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self, request):
        print("Request data:", request.data)
        data = request.data.copy()
        print("Copied data: fdkslaskkjkfda", data)
        
        # Generate a single unique code for both main and sub models
        main_code = generate_random_id('ABC')
        data['code'] = main_code
        print('=====',request.user.id)
        try:
            doctor=DoctorTableLive.objects.get(user_id=request.user.id)
        except DoctorTableLive.DoesNotExist:
            doctor=None
            
        print('ffffff',doctor)
        print('===',data.get('Patient'))
        try:
            with transaction.atomic():
                # Create main instance
                main_instance = PreMedicineMainLive.objects.create(
                    code=main_code,
                    # branch=data.get('branch'),
                    uhid_id=data.get('Patient'),
                    doctor=doctor,
                    medichine_status=data.get('medichine_status', 'Pending'),
                    created_by=request.user
                )
                
                # Prepare data for sub model
                sub_data = request.data.copy()
                sub_data['main_id'] = main_instance.pk  # Foreign key reference
                sub_data['created_by'] = request.user.id
                sub_data['code'] = generate_random_id('ABC')
                # Validate and create sub instance within the same transaction
                serializer = PreMedicineSubPOSTSerializer(data=sub_data)
                
                print("Serializer data:", sub_data)
                print("Serializer is valid:", serializer.is_valid())
                
                if not serializer.is_valid():
                    print("Serializer errors:", serializer.errors)
                    # This will cause transaction rollback
                    raise serializers.ValidationError(serializer.errors)
                
                # Save the sub instance
                serializer.save(created_by=request.user)
                
                return Response(serializer.data, status=status.HTTP_201_CREATED)
                
        
        except serializers.ValidationError as e:
            print("Validation error:", e.detail)
            return Response(
                {'error': 'Validation failed', 'details': e.detail},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            print("Unexpected error:", str(e))
            return Response(
                {'error': 'An unexpected error occurred'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class PreMedicineSubRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return PreMedicineSub.objects.get(code=code)
        except PreMedicineSub.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = PreMedicineSubSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = PreMedicineSubSerializer(records, data=request.data)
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
    
class VitalSignListCreateView(APIView):
    def get(self, request):
        records = VitalSign.objects.all()
        serializer = VitalSignSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        data = request.data.copy()
        data['code'] = generate_random_id('ABC')
        data['created_by_id'] = request.user.id
        serializer = VitalSignSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class VitalSignRetrieveUpdateDestroyView(APIView):
    def get_object(self, code):
        try:
            return VitalSign.objects.get(code=code)
        except VitalSign.DoesNotExist:
            return None

    def get(self, request, code):
        records = self.get_object(code)
        if records:
            serializer = VitalSignSerializer(records)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, code):
        records = self.get_object(code)
        if records:
            data=request.data.copy()
            data['updated_by_id'] = request.user.id
            serializer = VitalSignSerializer(records, data=request.data)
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
