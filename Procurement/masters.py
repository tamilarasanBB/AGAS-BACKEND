# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *
from Procurement.common_function import *
from Bbhimsv2_backend.utils import save_audit


class SupplierRegistrationListCreateView(APIView):
    def get(self, request):
        records = SupplierRegistration.objects.all()
        serializer = SupplierRegistrationSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SupplierRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            supplier_code = generate_custom_id("SR")
            obj = serializer.save(short_code=supplier_code)

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="SupplierRegistration",
                object_id=obj.id,
                description=f"Supplier created: {obj.supplier_name}",
                user=request.user,
            )
            print("=======================================================")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SupplierRegistrationView(APIView):
    def get_object(self, pk):
        try:
            return SupplierRegistration.objects.get(pk=pk)
        except SupplierRegistration.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = SupplierRegistrationSerializer(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            old_name = record.supplier_name  # for audit message

            serializer = SupplierRegistrationSerializer(record, data=request.data)
            if serializer.is_valid():
                obj = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="SupplierRegistration",
                    object_id=pk,
                    description=f"Supplier updated: {old_name} → {obj.supplier_name}",
                    user=request.user,
                )

                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {"detail": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            name = record.supplier_name

            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="SupplierRegistration",
                object_id=pk,
                description=f"Supplier deleted: {name}",
                user=request.user,
            )

            return Response(
                {"detail": "Supplier deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        return Response(
            {"detail": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND
        )


# ===============StoreRegistration ===================


class StoreRegistrationCreateView(APIView):
    def get(self, request):
        records = StoreRegistration.objects.all()
        print("recordsajka", records)
        serializer = StoreRegistrationSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StoreRegistrationSerializer(data=request.data)
        if serializer.is_valid():
            supplier_code = generate_custom_id("SR")
            serializer.save(short_code=supplier_code)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StoreRegistrationUpdateView(APIView):
    def get_object(self, pk):
        try:
            return StoreRegistration.objects.get(pk=pk)
        except StoreRegistration.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StoreRegistrationSerializer(record)
            return Response(serializer.data)
        return Response({"detail": "Store not found"}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            serializer = StoreRegistrationSerializer(record, data=request.data)
            if serializer.is_valid():

                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response({"detail": "Store not found"}, status=status.HTTP_404_NOT_FOUND)

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Store deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response({"detail": "Store not found"}, status=status.HTTP_404_NOT_FOUND)


# ===============ItemCategoryMasters ====================


class ItemCategoryMastersCreateView(APIView):
    def get(self, request):
        records = ItemCategoryMasters.objects.all()
        serializer = ItemCategoryMastersSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ItemCategoryMastersSerializerView(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="ItemCategoryMasters",
                object_id=obj.id,
                description=f"Item Category created: {obj.category_name}",
                user=request.user,
            )
            print("@@@@@@@@@@@@@@@@@@@@@@@")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ItemCategoryMastersUpdateView(APIView):
    def get_object(self, pk):
        try:
            return ItemCategoryMasters.objects.get(pk=pk)
        except ItemCategoryMasters.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = ItemCategoryMastersSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "ItemCategory not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            old_name = record.category_name  # For audit log

            serializer = ItemCategoryMastersSerializerView(record, data=request.data)
            if serializer.is_valid():
                obj = serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="ItemCategoryMasters",
                    object_id=pk,
                    description=f"Item Category updated: {old_name} → {obj.category_name}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {"detail": "ItemCategory not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            name = record.category_name

            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="ItemCategoryMasters",
                object_id=pk,
                description=f"Item Category deleted: {name}",
                user=request.user,
            )

            return Response(
                {"detail": "ItemCategory deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        return Response(
            {"detail": "ItemCategory not found"}, status=status.HTTP_404_NOT_FOUND
        )


# class ItemCategoryMastersCreateView(APIView):
#     def get(self, request):
#         records = ItemCategoryMasters.objects.all()
#         serializer = ItemCategoryMastersSerializerView(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = ItemCategoryMastersSerializerView(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class ItemCategoryMastersUpdateView(APIView):
#     def get_object(self, pk):
#         try:
#             return ItemCategoryMasters.objects.get(pk=pk)
#         except ItemCategoryMasters.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         record = self.get_object(pk)
#         if record:
#             serializer = ItemCategoryMastersSerializerView(record)
#             return Response(serializer.data)
#         return Response({"detail": "ItemCategory not found"}, status=status.HTTP_404_NOT_FOUND)

#     def put(self, request, pk):
#         record = self.get_object(pk)

#         if record:
#             serializer = ItemCategoryMastersSerializerView(record, data=request.data)
#             if serializer.is_valid():

#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response({"detail": "ItemCategory not found"}, status=status.HTTP_404_NOT_FOUND)


#     def delete(self, request, pk):
#         record = self.get_object(pk)
#         if record:
#             record.delete()
#             return Response({"detail": "ItemCategory deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
#         return Response({"detail": "ItemCategory not found"}, status=status.HTTP_404_NOT_FOUND)

# ===============ItemSubCategoryMasters ====================


class ItemsubcategoryMastersCreateView(APIView):
    def get(self, request):
        records = ItemsubcategoryMasters.objects.all()
        serializer = ItemsubcategoryMastersSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("hxcsjcjdsd")
        serializer = ItemsubcategoryMastersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ItemsubcategoryMastersUpdateView(APIView):
    def get_object(self, pk):
        try:
            return ItemsubcategoryMasters.objects.get(pk=pk)
        except ItemsubcategoryMasters.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = ItemsubcategoryMastersSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "ItemSubCategory not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            serializer = ItemsubcategoryMastersSerializer(record, data=request.data)
            if serializer.is_valid():

                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "ItemSubCategory not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "ItemSubCategory deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "ItemSubCategory not found"}, status=status.HTTP_404_NOT_FOUND
        )


# ===============GenericMasters ====================


class GenericMastersCreateView(APIView):
    def get(self, request):
        records = GenericMasters.objects.all()
        serializer = GenericMastersSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = GenericMastersSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GenericMastersUpdateView(APIView):
    def get_object(self, pk):
        try:
            return GenericMasters.objects.get(pk=pk)
        except GenericMasters.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = GenericMastersSerializer(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Generic Master not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            serializer = GenericMastersSerializer(record, data=request.data)
            if serializer.is_valid():

                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Generic Master not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Generic Master deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Generic Master not found"}, status=status.HTTP_404_NOT_FOUND
        )


# ===============UnitMasters ====================


class UnitMastersCreateView(APIView):
    def get(self, request):
        records = UnitMasters.objects.all()
        serializer = UnitMastersSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = UnitMastersSerializer(data=request.data)
        if serializer.is_valid():
            obj = serializer.save()

            # 🔥 AUDIT LOG - CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="UnitMasters",
                object_id=obj.id,
                description=f"Unit Master created: {obj}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UnitMastersUpdateView(APIView):
    def get_object(self, pk):
        try:
            return UnitMasters.objects.get(pk=pk)
        except UnitMasters.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = UnitMastersSerializer(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Unit Master not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            serializer = UnitMastersSerializer(record, data=request.data)
            if serializer.is_valid():
                obj = serializer.save()

                # 🔥 AUDIT LOG - UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="UnitMasters",
                    object_id=obj.id,
                    description=f"Unit Master updated: {obj.unit_name}",
                    user=request.user,
                )

                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {"detail": "Unit Master not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            name = record.unit_name
            record.delete()

            # 🔥 AUDIT LOG - DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="UnitMasters",
                object_id=pk,
                description=f"Unit Master deleted: {name}",
                user=request.user,
            )

            return Response(
                {"detail": "Unit Master deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        return Response(
            {"detail": "Unit Master not found"}, status=status.HTTP_404_NOT_FOUND
        )


# class UnitMastersCreateView(APIView):
#     def get(self, request):
#         records = UnitMasters.objects.all()
#         serializer = UnitMastersSerializer(records, many=True)
#         return Response(serializer.data)

#     def post(self, request):
#         serializer = UnitMastersSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# class UnitMastersUpdateView(APIView):
#     def get_object(self, pk):
#         try:
#             return UnitMasters.objects.get(pk=pk)
#         except UnitMasters.DoesNotExist:
#             return None

#     def get(self, request, pk):
#         record = self.get_object(pk)
#         if record:
#             serializer = UnitMastersSerializer(record)
#             return Response(serializer.data)
#         return Response(
#             {"detail": "Unit Master not found"}, status=status.HTTP_404_NOT_FOUND
#         )

#     def put(self, request, pk):
#         record = self.get_object(pk)

#         if record:
#             serializer = UnitMastersSerializer(record, data=request.data)
#             if serializer.is_valid():

#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         return Response(
#             {"detail": "Unit Master not found"}, status=status.HTTP_404_NOT_FOUND
#         )

#     def delete(self, request, pk):
#         record = self.get_object(pk)
#         if record:
#             record.delete()
#             return Response(
#                 {"detail": "Unit Master deleted successfully"},
#                 status=status.HTTP_204_NO_CONTENT,
#             )
#         return Response(
#             {"detail": "Unit Master not found"}, status=status.HTTP_404_NOT_FOUND
#         )


# ===============ItemMaster ====================


class ItemMasterCreateView(APIView):
    def get(self, request):
        records = ItemMaster.objects.all()
        serializer = ItemMasterSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ItemMasterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ItemMasterUpdateView(APIView):
    def get_object(self, pk):
        try:
            return ItemMaster.objects.get(pk=pk)
        except ItemMaster.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = ItemMasterSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Item Master not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            serializer = ItemMasterSerializer(record, data=request.data)
            if serializer.is_valid():

                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Item Master not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Item Master deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Item Master not found"}, status=status.HTTP_404_NOT_FOUND
        )


# ===============ItemMapping ====================


class ItemMappingCreateView(APIView):
    def get(self, request):
        records = ItemMapping.objects.all()
        serializer = ItemMappingSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ItemMappingSerializer(data=request.data)
        if serializer.is_valid():
            item_code = generate_custom_id("IC")
            serializer.save(item_code=item_code)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ItemMappingUpdateView(APIView):
    def get_object(self, pk):
        try:
            return ItemMapping.objects.get(pk=pk)
        except ItemMapping.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = ItemMappingSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Item mapping not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            serializer = ItemMappingSerializer(record, data=request.data)
            if serializer.is_valid():

                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Item mapping not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Item mapping deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Item mapping not found"}, status=status.HTTP_404_NOT_FOUND
        )


# ===============ItemPackages ====================
class ItemPackagesCreateView(APIView):
    def get(self, request):
        records = ItemPackages.objects.all()
        serializer = ItemPackagesSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ItemPackagesSerializer(data=request.data)
        if serializer.is_valid():
            item_code = generate_custom_id("IP")
            serializer.save(item_code=item_code)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ItemPackagesUpdateView(APIView):
    def get_object(self, pk):
        try:
            return ItemPackages.objects.get(pk=pk)
        except ItemPackages.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = ItemPackagesSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "ItemPackages not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)

        if record:
            serializer = ItemPackagesSerializer(record, data=request.data)
            if serializer.is_valid():

                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "ItemPackages not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "ItemPackages deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "ItemPackages not found"}, status=status.HTTP_404_NOT_FOUND
        )
