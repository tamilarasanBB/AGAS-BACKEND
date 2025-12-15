from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *
from Procurement.common_function import *

class PurchaseOrderListCreateView(APIView):
    def get(self, request):
        records = PurchaseOrder.objects.all()
        serializer = PurchaseOrderSerializerView(records, many=True)
        return Response(serializer.data)