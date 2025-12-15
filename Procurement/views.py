# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *
from Procurement.common_function import *

from Bbhimsv2_backend.utils import save_audit


class PurchaseOrderListCreateView(APIView):
    def get(self, request):
        records = PurchaseOrder.objects.all()
        serializer = PurchaseOrderSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PurchaseOrderSerializer(data=request.data)
        if serializer.is_valid():
            po_number = generate_custom_id("PO")

            po_instance = serializer.save(
                po_number=po_number,
                status="pending",
            )

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="PurchaseOrder",
                object_id=po_instance.id,
                description=f"Purchase Order created with PO Number {po_number}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PurchaseOrderView(APIView):
    def get_object(self, pk):
        try:
            return PurchaseOrder.objects.get(pk=pk)
        except PurchaseOrder.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PurchaseOrderSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PurchaseOrderSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="PurchaseOrder",
                    object_id=record.id,
                    description=f"Purchase Order updated (PO Number: {record.po_number})",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:

            po_number = record.po_number  # Store before deleting
            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="PurchaseOrder",
                object_id=pk,
                description=f"Purchase Order deleted (PO Number: {po_number})",
                user=request.user,
            )

            return Response(
                {"detail": "Purchase Order deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )


class PurchaseOrderItemListCreateView(APIView):
    def get(self, request):
        records = PurchaseOrderItem.objects.all()
        serializer = PurchaseOrderItemSerializer(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        aaa = request.data
        serializer = PurchaseOrderItemSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            serializer.save(pending_receive=data["quantity"], receive_qty=0)
            print("serializer data", data)
            calculate_po_amounts(aaa["purchase_order"])

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            print("+++++", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PurchaseOrderItemView(APIView):
    def get_object(self, pk):
        try:
            return PurchaseOrderItem.objects.get(pk=pk)
        except PurchaseOrderItem.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PurchaseOrderItemSerializer(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PurchaseOrderItemSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Purchase Order deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )


# for getting particular PO items
class GetPurchaseOrderItemView(APIView):
    def get_object(self, pk):
        try:
            return PurchaseOrder.objects.get(pk=pk)
        except PurchaseOrder.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            items = PurchaseOrderItem.objects.filter(purchase_order_id=record.id)
            serializer = PurchaseOrderItemSerializerView(
                items, many=True
            )  # ✅ serialize queryset
            return Response(serializer.data)

        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )


class UpdatePurchaseOrderStatusView(APIView):
    def get_object(self, pk):
        try:
            return PurchaseOrder.objects.get(pk=pk)
        except PurchaseOrder.DoesNotExist:
            return None

    def patch(self, request, pk):  # PATCH used for partial update
        record = self.get_object(pk)
        if not record:
            return Response(
                {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
            )

        status_value = request.data.get("status")  # expecting "approved" or "rejected"
        if status_value not in ["approved", "rejected"]:
            return Response(
                {"detail": "Invalid status"}, status=status.HTTP_400_BAD_REQUEST
            )

        record.status = status_value
        record.save()

        return Response(
            {"id": record.id, "status": record.status}, status=status.HTTP_200_OK
        )


# ========== Goods Receive process ===========


class GoodsReceivedAPI(APIView):
    def get(self, request):
        record = GoodsReceived.objects.all().order_by("-id")
        serializer = GoodsReceivedSerializerView(record, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = GoodsReceivedSerializerCreate(data=request.data)
        if serializer.is_valid():
            serializer.save(grn_number=generate_custom_id("GRN"))
            print("saved grn parant")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GoodsReceivedView(APIView):
    def get_object(self, pk):
        try:
            return GoodsReceived.objects.get(pk=pk)
        except GoodsReceived.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = GoodsReceivedSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = GoodsReceivedSerializerCreate(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Goods Receive deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )


class GoodsReceivedItemAPI(APIView):
    def get(self, request):
        record = GoodsReceivedItem.objects.all()
        serializer = GoodsReceivedItemSerializerView(record, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("request.datadddd", request.data)
        data = request.data.copy()
        serializer = GoodsReceivedItemSerializerCreate(data=data)
        if serializer.is_valid():
            final = serializer.save()
            print("finaldata", final)
            data = serializer.data
            print("datalllll", data)
            # ====== update final total
            linetotal = calculate_line_total(
                data["received_quantity"],
                data["price"],
                data["discount"],
                data["tax_percent"],
            )
            final.line_total = linetotal
            final.save()

            # ====== update total amount to grn ===
            get_grn = GoodsReceived.objects.get(id=data["grn"])
            record1 = GoodsReceivedItem.objects.filter(grn_id=get_grn.id)
            serializer = GoodsReceivedItemSerializerView(record1, many=True)
            grn_total = calculate_grn_totals(serializer.data, get_grn.other_charges)
            get_grn.subtotal = float(grn_total["subtotal"])
            get_grn.tax_amount = float(grn_total["tax_amount"])
            get_grn.total_amount = float(grn_total["total_amount"])
            get_grn.save()

            update_po_item_received_qty(data["id"], data["received_quantity"])
            update_po_status(get_grn.purchase_order.id)

            # ============= inventory==========

            Inventory.objects.create(
                item_name_id=data["item_name"],  # or FK to ItemMaster
                batch_number=data["batch_number"],
                expiry_date=data["expiry_date"],
                received_quantity=data["received_quantity"],
                balance_quantity=data["received_quantity"],  # current qty
                unit_price=data["price"],
            )

            overall_ = OverallInventory.objects.filter(item_name_id=data["item_name"])
            if overall_:
                aaa = overall_.last()
                aaa.total_received += data["received_quantity"]
                aaa.total_issued += data["received_quantity"]
                aaa.total_balance += data["received_quantity"]
                aaa.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        print("serializer erroressssk", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GoodsReceivedItemView(APIView):
    def get_object(self, pk):
        try:
            return GoodsReceivedItem.objects.get(pk=pk)
        except GoodsReceivedItem.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = GoodsReceivedItemSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = GoodsReceivedItemSerializerCreate(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Goods Receive deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )


# ===getting grn related received item======
class GetGoodsReceivedItem(APIView):
    def get_object(self, pk):
        try:
            return GoodsReceived.objects.get(id=pk)
        except GoodsReceived.DoesNotExist:
            return None

    def get(self, request, pk):
        items = GoodsReceivedItem.objects.filter(grn_id=pk)
        if items.exists():
            serializer = GoodsReceivedItemSerializerView(items, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(
            {"detail": "No items found for this Goods Received Note."},
            status=status.HTTP_404_NOT_FOUND,
        )


class PurchaseInvoiceAPI(APIView):
    def get(self, request):
        record = PurchaseInvoice.objects.all().order_by("-id")
        serializer = PurchaseInvoiceSerializerView(record, many=True)
        return Response(serializer.data)

    # def post(self, request):
    #     serializer = PurchaseInvoiceSerializer(data=request.data)
    #     print("+++++++++++++ before validate:",request.data)
    #     if serializer.is_valid():
    #         data1 = serializer.data
    #         data1['invoice_number'] = generate_custom_id('INV'),
    #         data1 = data1['total_amount']
    #         serializer.save()

    #         return Response(serializer.data, status=status.HTTP_201_CREATED)
    #     print("+++++++++++++",serializer.errors)
    #     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request):
        serializer = PurchaseInvoiceSerializer(data=request.data)
        print("+++++++++++++ before validate:", request.data)

        if serializer.is_valid():
            # Access validated data safely
            validated_data = serializer.validated_data

            # Generate custom invoice number
            invoice_number = generate_custom_id("INV")

            # Save the serializer and get instance
            instance = serializer.save(invoice_number=invoice_number)

            # If you want to use total_amount or do something extra:
            total_amount = validated_data.get("total_amount")
            print("Total Amount:", total_amount)

            # Return response safely AFTER save
            return Response(
                PurchaseInvoiceSerializer(instance).data, status=status.HTTP_201_CREATED
            )

        print("+++++++++++++", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PurchaseInvoiceAPIView(APIView):
    def get_object(self, pk):
        try:
            return PurchaseInvoice.objects.get(pk=pk)
        except PurchaseInvoice.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PurchaseInvoiceSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = PurchaseInvoiceSerializer(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Goods Receive deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )


class PaymentAPI(APIView):
    def get(self, request):
        record = SupplierPayment.objects.all().order_by("-id")
        serializer = SupplierPaymentSerializer(record, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SupplierPaymentSerializer(data=request.data)
        if serializer.is_valid():

            serializer.save(payment_ref=generate_custom_id("PAY"))
            data1 = serializer.data
            update_paidamount_invoice(data1["invoice"], data1["amount_paid"])

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GetInvoicePaymentAPI(APIView):
    print("dkljlkj")

    def get_object(self, pk):
        print("pkkkkkkkkkkk", pk)
        try:
            return PurchaseInvoice.objects.get(pk=pk)
        except PurchaseInvoice.DoesNotExist:
            return None

    def get(self, request, pk):
        record = SupplierPayment.objects.filter(invoice_id=pk).order_by("-id")
        print("recordkookkkkk", record)
        if record:
            serializer = SupplierPaymentSerializerView(record, many=True)
            print("serializer ", serializer.data)
            return Response(serializer.data)
        print("No records found for invoice_id:", pk)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )


class GetBatchwiseInventaryAPI(APIView):
    def get(self, request):
        record = Inventory.objects.all().order_by("-id")
        if record:
            serializer = InventorySerializerView(record, many=True)
            return Response(serializer.data)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )


class GetOverallInventaryAPI(APIView):
    def get(self, request):
        record = OverallInventory.objects.all().order_by("-id")
        print("Record:", record)

        if record.exists():
            serializer = OverallInventorySerializerView(record, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(
                {"detail": "No records found in Overall Inventory."},
                status=status.HTTP_200_OK,
            )


from Bbhimsv2_backend.utils import save_audit


class StockRequestCreateView(APIView):
    def get(self, request):
        records = StockRequest.objects.all()
        serializer = StockRequestSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockRequestSerializer(data=request.data)
        if serializer.is_valid():
            sr_number = generate_custom_id("SR")

            sr_instance = serializer.save(
                sr_number=sr_number,
                status="pending",
            )

            # 🔥 AUDIT LOG — CREATE
            save_audit(
                request=request,
                action="CREATE",
                model_name="StockRequest",
                object_id=sr_instance.id,
                description=f"Stock Request created. SR Number: {sr_number}",
                user=request.user,
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StockRequestView(APIView):
    def get_object(self, pk):
        try:
            return StockRequest.objects.get(pk=pk)
        except StockRequest.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockRequestSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Stock Request not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockRequestSerializerView(record, data=request.data)
            if serializer.is_valid():
                serializer.save()

                # 🔥 AUDIT LOG — UPDATE
                save_audit(
                    request=request,
                    action="UPDATE",
                    model_name="StockRequest",
                    object_id=record.id,
                    description=f"Stock Request updated. SR Number: {record.sr_number}",
                    user=request.user,
                )

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {"detail": "Stock Request not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:

            sr_number = record.sr_number  # save before delete
            obj_id = record.id

            record.delete()

            # 🔥 AUDIT LOG — DELETE
            save_audit(
                request=request,
                action="DELETE",
                model_name="StockRequest",
                object_id=obj_id,
                description=f"Stock Request deleted. SR Number: {sr_number}",
                user=request.user,
            )

            return Response(
                {"detail": "Stock Request deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        return Response(
            {"detail": "Stock Request not found"}, status=status.HTTP_404_NOT_FOUND
        )


class StockRequestItemListCreateView(APIView):
    def get(self, request):
        records = StockRequestItem.objects.all()
        serializer = StockRequestItemSerializerView(records, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockRequestItemSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            serializer.save(pending_receive=data["quantity"], receive_qty=0)

            calculate_stockrequest_amounts(data["stockrequest"])

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StockRequestItemView(APIView):
    def get_object(self, pk):
        try:
            return StockRequestItem.objects.get(pk=pk)
        except StockRequestItem.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockRequestItemSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Stock request not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockRequestItemSerializerView(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Stock request not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Stock request deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Stock request not found"}, status=status.HTTP_404_NOT_FOUND
        )


class GetStockRequestItemView(APIView):
    def get_object(self, pk):
        try:
            return StockRequest.objects.get(pk=pk)
        except StockRequest.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            items = StockRequestItem.objects.filter(stockrequest_id=record.id)
            serializer = StockRequestItemSerializerView(
                items, many=True
            )  # ✅ serialize queryset
            records1 = serializer.data
            for data in records1:
                data11 = Inventory.objects.filter(
                    item_name_id=data["item_name"]["id"], balance_quantity__gt=0
                )
                serializer1 = InventorySerializerView(data11, many=True)

                data["related_batched"] = serializer1.data

            return Response(serializer.data)

        return Response(
            {"detail": "Purchase Order not found"}, status=status.HTTP_404_NOT_FOUND
        )


# -=======getting batchwise data in particular store ============


class GetBatchAvailablesView(APIView):
    # pk is a item mapping id
    def get(self, request, pk):
        record = ItemMapping.objects.get(id=pk)
        if record:
            items = Inventory.objects.filter(
                item_name_id=record.id, balance_quantity__gt=0
            ).order_by("-id")

            serializer = InventorySerializerView(
                items, many=True
            )  # ✅ serialize queryset

            return Response(serializer.data)

        return Response(
            {"detail": "Batchwise Inventary not found"},
            status=status.HTTP_404_NOT_FOUND,
        )


class DirectTransferTempAPI(APIView):
    def get(self, request):
        try:
            records = DirectTransferTemp.objects.all().order_by("-id")
            serializer = DirectTransferTempSerializerView(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        try:

            serializer = DirectTransferTempSerializer(data=request.data)
            print(
                "+++++++++++++ before validate:",
            )
            if serializer.is_valid():
                validated_data = request.data
                print("+++++++++++++ Received data:", validated_data)

                # Get the inventory item
                try:
                    inventory = Inventory.objects.get(id=validated_data["batch_number"])
                except Inventory.DoesNotExist:
                    return Response(
                        {"detail": "Inventory item not found"},
                        status=status.HTTP_404_NOT_FOUND,
                    )

                # Validate available quantity
                transfer_quantity = validated_data["transfer_quantity"]
                if int(transfer_quantity) > int(inventory.balance_quantity):
                    return Response(
                        {
                            "detail": f"Requested quantity ({transfer_quantity}) exceeds available stock ({inventory.balance_quantity})"
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                if int(transfer_quantity) < 1:
                    return Response(
                        {"detail": "Transfer quantity must be at least 1"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Calculate price and line total
                price = inventory.unit_price
                line_total = int(transfer_quantity) * price
                inventory.issued_quantity += int(transfer_quantity)
                inventory.balance_quantity -= int(transfer_quantity)
                inventory.save()
                # Save with additional data
                serializer.save(
                    line_total=line_total,
                    price=price,
                    current_store_id=1,  # Consider making this dynamic
                )

                print("+++++++++ Finished saving")
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                print("Serializer errors:", serializer.errors)
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print("Error in post:", str(e))
            return Response(
                {"detail": "Internal server error"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class DirectTransferTempUpdateAPI(APIView):
    def get_object(self, pk):
        try:
            return DirectTransferTemp.objects.get(pk=pk)
        except DirectTransferTemp.DoesNotExist:
            return None

    def delete(self, request, pk):
        record = self.get_object(pk)
        inventory = Inventory.objects.get(id=record.batch_number.id)
        inventory.balance_quantity += record.transfer_quantity
        inventory.issued_quantity -= int(record.transfer_quantity)
        inventory.save()

        if record:
            record.delete()
            return Response(
                {"detail": "Stock request deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Stock request not found"}, status=status.HTTP_404_NOT_FOUND
        )


class DirectStockTransferAPI(APIView):
    def get(self, request):
        record = StockTransfer.objects.all().order_by("-id")
        serializer = StockTransferSerializerView(record, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockTransferSerializer(data=request.data)
        if serializer.is_valid():

            serializer.save(
                transfer_number=generate_custom_id("ST"), transfer_status="Pending"
            )
            datas = serializer.data
            create_stocktransfer_items(datas["id"])
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StockTransferAPI(APIView):
    def get(self, request):
        record = StockTransfer.objects.all().order_by("-id")
        serializer = StockTransferSerializerView(record, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockTransferSerializer(data=request.data)
        if serializer.is_valid():

            serializer.save(
                transfer_number=generate_custom_id("ST"), transfer_status="Pending"
            )

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            print("+++++++++++++++++=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_204_NO_CONTENT)


class StockTransferViewAPI(APIView):
    def get_object(self, pk):
        try:
            return StockTransfer.objects.get(pk=pk)
        except StockTransfer.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockTransferSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Stock Transfer not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockTransferSerializerView(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Stock Transfer not found"}, status=status.HTTP_404_NOT_FOUND
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Stock Transfer deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Stock Transfer not found"}, status=status.HTTP_404_NOT_FOUND
        )


class StockTransferItemAPI(APIView):
    def get(self, request):
        record = StockTransferItems.objects.all().order_by("-id")
        serializer = StockTransferItemsView(record, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockTransferItemsSerializer(data=request.data)
        if serializer.is_valid():
            datasss = request.data
            serializer.save()
            datas = serializer.data
            calculate_stocktransfer_linetotal(datas["id"], datas["transferid"])
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GetTransferedItems(APIView):
    def get_object(self, pk):
        try:
            return StockTransfer.objects.get(pk=pk)
        except StockTransfer.DoesNotExist:
            return None

    def get(self, request, pk):
        record = StockTransferItems.objects.filter(transferid_id=pk).order_by("-id")
        if record:
            serializer = StockTransferItemsView(record, many=True)
            return Response(serializer.data)
        return Response(
            {"detail": "Goods Receive not found"}, status=status.HTTP_404_NOT_FOUND
        )


class StoreReceivedUpdates(APIView):
    def get(self, request, pk):
        parent = StockTransfer.objects.get(pk=pk)
        record = StockTransferItems.objects.filter(transferid_id=pk).order_by("-id")
        print("++++++++++++++++++++++++++Gowfgevjejfjh")
        for data in record:
            inventary = Inventory.objects.filter(
                store_id=parent.transfer_to.id,
                item_name_id=data.item_name.id,
                batch_number=data.batch_number.batch_number,
            )
            if inventary:
                inventary1 = inventary.last()
                inventary1.received_quantity += data.transfer_quantity
                inventary1.issued_quantity += data.transfer_quantity
                inventary1.balance_quantity += data.transfer_quantity
                inventary1.save()

            else:
                Inventory.objects.create(
                    store_id=parent.transfer_to.id,
                    item_name_id=data.item_name.id,  # or FK to ItemMaster
                    batch_number=data.batch_number.batch_number,
                    expiry_date=data.batch_number.expiry_date,
                    received_quantity=data.transfer_quantity,
                    issued_quantity=data.transfer_quantity,  # used qty
                    balance_quantity=data.transfer_quantity,  # current qty
                    unit_price=data.item_name.price,
                )

            overall = OverallInventory.objects.filter(
                store_id=parent.transfer_to.id, item_name_id=data.item_name.id
            )
            if overall:
                overall1 = overall.last()
                overall1.total_received += data.transfer_quantity
                overall1.total_issued += data.transfer_quantity
                overall1.total_balance += data.transfer_quantity
                overall1.save()
            else:
                OverallInventory.objects.create(
                    store_id=parent.transfer_to.id,
                    item_name_id=data.item_name.id,
                    total_received=data.transfer_quantity,
                    total_issued=data.transfer_quantity,
                    total_balance=data.transfer_quantity,
                )

        parent.transfer_status = "Delivered"
        parent.save()
        return Response(
            {"detail": "Successfully Received"}, status=status.HTTP_201_CREATED
        )


class GetItemsInventaryDetails(APIView):
    def get(self, request):
        record = ItemMapping.objects.all().order_by("-id")
        serializer = ItemMappingSerializerView(record, many=True)
        for data in serializer.data:
            record = OverallInventory.objects.filter(item_name_id=data["id"])
            if record:
                record1 = record.last()

                data["availablestock"] = record1.total_balance

        return Response(serializer.data)


class PharmacysaleItemTempAPI(APIView):
    def get(self, request):
        try:
            records = PharmacySaleItemsTemp.objects.all().order_by("-id")
            serializer = PharmacySaleItemsTempSerializerView(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        try:
            serializer = PharmacySaleItemsTempSerializer(data=request.data)
            datas = request.data
            if serializer.is_valid():
                item_id = datas["item_name"]
                sale_qty = int(datas["sale_quantity"])
                sale_type = datas["types"]  # "pack" or "unit"

                overall = OverallInventory.objects.get(item_name_id=item_id)
                overall.total_balance -= sale_qty
                overall.save()

                remaining_qty = sale_qty
                total_sale_value = 0  # To accumulate total sale amount

                inventory_batches = Inventory.objects.filter(
                    item_name_id=item_id, balance_quantity__gt=0
                ).order_by(
                    "id"
                )  # FIFO

                for batch in inventory_batches:
                    if remaining_qty <= 0:
                        break

                    # Determine batch price
                    if sale_type == "pack":
                        unit_price = batch.unit_price
                    else:
                        unit_price = batch.unit_price / batch.item_name.units_per_pack

                    if batch.balance_quantity >= remaining_qty:
                        qty_sold = remaining_qty
                        batch.balance_quantity -= remaining_qty
                        batch.save()
                        remaining_qty = 0
                    else:
                        qty_sold = batch.balance_quantity
                        remaining_qty -= batch.balance_quantity
                        batch.balance_quantity = 0
                        batch.save()

                    # Accumulate sale value
                    total_sale_value += qty_sold * unit_price

                total_amt = int(datas["sale_quantity"]) * float(unit_price)

                serializer.save(
                    current_store_id=1, unit_price=unit_price, total_price=total_amt
                )

                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                print("Serializer errors:", serializer.errors)
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print("Error in post:", str(e))
            return Response(
                {"detail": "Internal server error"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class PharmacysaleAPI(APIView):
    def get(self, request):
        try:
            records = PharmacySaleMain.objects.all().order_by("-id")
            serializer = PharmacySaleMainSerializerView(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        try:
            serializer = PharmacySaleMainSerializer(data=request.data)

            if serializer.is_valid():

                serializer.save(current_store_id=1, sale_no=generate_custom_id("PS"))
                insta = serializer.data
                create_salestem_items(insta["id"])
                invoicess = create_salesinvoice(insta["id"])

                return Response(
                    {"invoiceid": invoicess}, status=status.HTTP_201_CREATED
                )
            else:
                print("Serializer errors:", serializer.errors)
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print("Error in post:", str(e))
            return Response(
                {"detail": "Internal server error"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class PendingSalesPaymentViewAPI(APIView):
    def get(self, request):
        try:
            print("+++++++++++++ before validate:")
            record = SalesInvoice.objects.filter(status__in=["unpaid", "partial"])
            if record:
                serializer = SalesInvoiceSerializerView(record, many=True)
                return Response(serializer.data)
            else:
                serializer = []
                return Response(serializer)
            # return Response({"detail": "Stock Return to Supplier not found"})
        except Exception as e:
            print("Error in post:", str(e))
            return Response(
                {"detail": "Internal server error"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class GetSalesInvoiceAPI(APIView):
    def get(self, request, pk):
        try:
            record = SalesInvoice.objects.get(pk=pk)
            serializer = SalesInvoiceSerializerView(record)
            return Response(serializer.data)
        except SalesInvoice.DoesNotExist:
            return None


class PharmacysalePaymentAPI(APIView):
    def get(self, request):
        try:
            records = SalesPayment.objects.all().order_by("-id")
            serializer = SalesPaymentSerializerView(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        try:
            print("hashhananjasaxaa")
            serializer = SalesPaymentSerializer(data=request.data)

            if serializer.is_valid():
                print("+++++++++++++=ghcshbnsvsgs v")

                serializer.save(
                    current_store_id=1, payment_ref=generate_custom_id("PAY")
                )
                insta = serializer.data
                update_paymentstatus(insta["id"])

                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                print("Serializer errors:", serializer.errors)
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print("Error in post:", str(e))
            return Response(
                {"detail": "Internal server error"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


from Bbhimsv2_backend.utils import save_audit


class StockReturnTempAPI(APIView):

    def get(self, request):
        try:
            records = ReturnItemTemp.objects.all().order_by("-id")
            serializer = ReturnItemTempSerializerView(records, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"detail": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        try:
            serializer = ReturnItemTempSerializer(data=request.data)

            if serializer.is_valid():
                validated_data = request.data

                # Get Inventory
                try:
                    inventory = Inventory.objects.get(id=validated_data["batch_number"])
                except Inventory.DoesNotExist:
                    return Response(
                        {"detail": "Inventory item not found"},
                        status=status.HTTP_404_NOT_FOUND,
                    )

                # Quantity Checks
                return_quantity = validated_data["return_quantity"]
                if int(return_quantity) > int(inventory.balance_quantity):
                    return Response(
                        {
                            "detail": f"Requested qty ({return_quantity}) exceeds available stock ({inventory.balance_quantity})"
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                if int(return_quantity) < 1:
                    return Response(
                        {"detail": "Return quantity must be at least 1"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Price & totals
                price = inventory.unit_price
                line_total = int(return_quantity) * price

                # Update inventory
                inventory.issued_quantity += int(return_quantity)
                inventory.balance_quantity -= int(return_quantity)
                inventory.save()

                # Save Return Temp
                record = serializer.save(
                    line_total=line_total,
                    price=price,
                    current_store_id=1,
                )

                # 🔥 AUDIT LOG — CREATE
                save_audit(
                    request=request,
                    action="CREATE",
                    model_name="ReturnItemTemp",
                    object_id=record.id,
                    description=f"Stock Returned Temp Entry created. Qty: {return_quantity}, Inventory ID: {inventory.id}",
                    user=request.user,
                )

                return Response(serializer.data, status=status.HTTP_201_CREATED)

            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print("Error in post:", str(e))
            return Response(
                {"detail": "Internal server error"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class StockReturnTempUpdateAPI(APIView):

    def get_object(self, pk):
        try:
            return ReturnItemTemp.objects.get(pk=pk)
        except ReturnItemTemp.DoesNotExist:
            return None

    def delete(self, request, pk):
        record = self.get_object(pk)

        if not record:
            return Response(
                {"detail": "Stock request not found"}, status=status.HTTP_404_NOT_FOUND
            )

        # Restore Inventory before deleting
        inventory = Inventory.objects.get(id=record.batch_number.id)
        inventory.balance_quantity += record.return_quantity
        inventory.issued_quantity -= int(record.return_quantity)
        inventory.save()

        record_id = record.id
        batch = record.batch_number.id
        qty = record.return_quantity

        record.delete()

        # 🔥 AUDIT LOG — DELETE
        save_audit(
            request=request,
            action="DELETE",
            model_name="ReturnItemTemp",
            object_id=record_id,
            description=f"Stock Return Temp deleted. Restored Qty: {qty}, Inventory ID: {batch}",
            user=request.user,
        )

        return Response(
            {"detail": "Stock request deleted successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )


class StockReturnAPI(APIView):
    def get(self, request):
        record = StockReturn.objects.all().order_by("-id")
        serializer = StockReturnSerializerView(record, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StockReturnSerializer(data=request.data)
        if serializer.is_valid():

            serializer.save(return_number=generate_custom_id("SRS"), status="Pending")
            dataass = serializer.data
            create_stockreturn_items(dataass["id"])

            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            print("+++++++++++++++++=", serializer.errors)
        return Response(serializer.errors, status=status.HTTP_204_NO_CONTENT)


class StockReturnViewAPI(APIView):
    def get_object(self, pk):
        try:
            return StockReturn.objects.get(pk=pk)
        except StockReturn.DoesNotExist:
            return None

    def get(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockReturnSerializerView(record)
            return Response(serializer.data)
        return Response(
            {"detail": "Stock Return to Supplier not found"},
            status=status.HTTP_404_NOT_FOUND,
        )

    def put(self, request, pk):
        record = self.get_object(pk)
        if record:
            serializer = StockReturnSerializerView(record, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {"detail": "Stock Return to Supplier not found"},
            status=status.HTTP_404_NOT_FOUND,
        )

    def delete(self, request, pk):
        record = self.get_object(pk)
        if record:
            record.delete()
            return Response(
                {"detail": "Stock Return to Supplier deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )
        return Response(
            {"detail": "Stock Return to Supplier not found"},
            status=status.HTTP_404_NOT_FOUND,
        )


class GetReturnedItems(APIView):
    def get_object(self, pk):
        try:
            return StockReturn.objects.get(pk=pk)
        except StockReturn.DoesNotExist:
            return None

    def get(self, request, pk):
        record = StockReturnItem.objects.filter(stock_return_id=pk).order_by("-id")
        if record:
            serializer = StockReturnItemView(record, many=True)
            return Response(serializer.data)
        return Response(
            {"detail": "Stock Return not found"}, status=status.HTTP_404_NOT_FOUND
        )
