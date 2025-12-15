# serializers.py
from rest_framework import serializers
from .models import *

class SupplierRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierRegistration
        exclude = ['short_code']

class SupplierRegistrationSerializerView(serializers.ModelSerializer):
    class Meta:
        model = SupplierRegistration
        fields = '__all__'

class StoreRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoreRegistration
        exclude = ['branch','short_code']

class StoreRegistrationSerializerView(serializers.ModelSerializer):
    class Meta:
        model = StoreRegistration
        fields = '__all__'


class ItemCategoryMastersSerializerView(serializers.ModelSerializer):
    class Meta:
        model = ItemCategoryMasters
        fields = '__all__'

class ItemsubcategoryMastersSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemsubcategoryMasters
        fields = '__all__'

class ItemsubcategoryMastersSerializerView(serializers.ModelSerializer):
    itemcategory = ItemCategoryMastersSerializerView()
    class Meta:
        model = ItemsubcategoryMasters
        fields = '__all__'

class GenericMastersSerializer(serializers.ModelSerializer):
    class Meta:
        model = GenericMasters
        fields = '__all__'

class UnitMastersSerializer(serializers.ModelSerializer):
    class Meta:
        model = UnitMasters
        fields = '__all__'

class ItemMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemMaster
        fields = '__all__'

class ItemMasterSerializerView(serializers.ModelSerializer):
    category = ItemCategoryMastersSerializerView()
    sub_categ = ItemsubcategoryMastersSerializerView()
    class Meta:
        model = ItemMaster
        fields = '__all__'

class ItemMappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemMapping
        exclude = ['item_code']

class ItemMappingSerializerView(serializers.ModelSerializer):
    item_name = ItemMasterSerializerView()
    unit = UnitMastersSerializer()
    generic = GenericMastersSerializer()
    class Meta:
        model = ItemMapping
        fields = '__all__'

class ItemPackagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemPackages
        exclude = ['item_code']

class ItemPackagesSerializerView(serializers.ModelSerializer):
    item_name = ItemMappingSerializerView()
    class Meta:
        model = ItemPackages
        fields = '__all__'

class PurchaseOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = PurchaseOrder
        exclude = ['po_number','status','subtotal','discount','tax','total_amount']

class PurchaseOrderSerializerView(serializers.ModelSerializer):
    supplier = SupplierRegistrationSerializer()
    class Meta:
        model = PurchaseOrder
        fields = '__all__'

class GetPurchaseOrderItemSerializerView(serializers.ModelSerializer):
  
    class Meta:
        model = PurchaseOrderItem
        fields = '__all__'

class PurchaseOrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PurchaseOrderItem
        exclude = ['line_total','pending_receive','receive_qty']

class PurchaseOrderItemSerializerView(serializers.ModelSerializer):
    item_name = ItemMappingSerializerView()
    
    class Meta:
        model = PurchaseOrderItem
        fields = '__all__'


class GoodsReceivedSerializerCreate(serializers.ModelSerializer):
    class Meta:
        model = GoodsReceived
        exclude = ['grn_number','subtotal','tax_amount','total_amount']

class GoodsReceivedSerializerView(serializers.ModelSerializer):
    purchase_order = PurchaseOrderSerializerView()
    class Meta:
        model = GoodsReceived
        fields = '__all__'

class GoodsReceivedItemSerializerCreate(serializers.ModelSerializer):
    class Meta:
        model = GoodsReceivedItem
        exclude = ['line_total','rejected_quantity']

class GoodsReceivedItemSerializerView(serializers.ModelSerializer):
    grn = GoodsReceivedSerializerView()
    po_item = PurchaseOrderItemSerializerView()
    item_name = ItemMappingSerializerView()
    class Meta:
        model = GoodsReceivedItem
        fields = '__all__'

class PurchaseInvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = GoodsReceivedItem
        fields = '__all__'

class PurchaseInvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = PurchaseInvoice
        exclude = ['invoice_number','status','paid_amount','balance_amount']
        
        


class PurchaseInvoiceSerializerView(serializers.ModelSerializer):
    supplier = SupplierRegistrationSerializer()
    grn = GoodsReceivedSerializerView()
    class Meta:
        model = PurchaseInvoice
        fields = '__all__'

class SupplierPaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplierPayment
        exclude = ['payment_ref']

class SupplierPaymentSerializerView(serializers.ModelSerializer):
    supplier = SupplierRegistrationSerializer()
    invoice = PurchaseInvoiceSerializerView()
    class Meta:
        model = SupplierPayment
        fields = '__all__'

class InventorySerializerView(serializers.ModelSerializer):
    item_name = ItemMappingSerializerView()
    class Meta:
        model = Inventory
        fields = '__all__'

class OverallInventorySerializerView(serializers.ModelSerializer):
    item_name = ItemMappingSerializerView()
    class Meta:
        model = OverallInventory
        fields = '__all__'

class StockRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockRequest
        exclude = ['sr_number','status','subtotal','discount','tax','total_amount']

class StockRequestSerializerView(serializers.ModelSerializer):
    requested_from = StoreRegistrationSerializerView()
    requested_to = StoreRegistrationSerializerView()
    class Meta:
        model = StockRequest
        fields = '__all__'


class StockRequestItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockRequestItem
        exclude = ['line_total','pending_receive','receive_qty']

class StockRequestItemSerializerView(serializers.ModelSerializer):
    item_name = ItemMappingSerializerView()
    
    class Meta:
        model = StockRequestItem
        fields = '__all__'

class DirectTransferTempSerializer(serializers.ModelSerializer):
    class Meta:
        model = DirectTransferTemp
        exclude = ['line_total','price','current_store']



class DirectTransferTempSerializerView(serializers.ModelSerializer):
    item_name = ItemMappingSerializerView()
    batch_number = InventorySerializerView()
    class Meta:
        model = DirectTransferTemp
        fields = '__all__'

class StockTransferSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockTransfer
        exclude = ['transfer_number','subtotal','tax_amount','total_amount','transfer_status']

class StockTransferSerializerView(serializers.ModelSerializer):
    requesting = StockRequestSerializerView()
    transfer_from = StoreRegistrationSerializerView()
    transfer_to = StoreRegistrationSerializerView()
    class Meta:
        model = StockTransfer
        fields = '__all__'

class StockTransferItemsSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockTransferItems
        exclude = ['price','line_total']

class StockTransferItemsView(serializers.ModelSerializer):
    transferid = StockTransferSerializerView()
    requested_item = StockRequestItemSerializerView()
    item_name = ItemMappingSerializerView()
    batch_number = InventorySerializerView()
    class Meta:
        model = StockTransferItems
        fields = '__all__'

class PharmacySaleItemsTempSerializer(serializers.ModelSerializer):
    class Meta:
        model = PharmacySaleItemsTemp
        exclude = ['current_store','total_price','unit_price']

class PharmacySaleItemsTempSerializerView(serializers.ModelSerializer):
    current_store = StoreRegistrationSerializerView()
    item_name = ItemMappingSerializerView()
    class Meta:
        model = PharmacySaleItemsTemp
        fields = '__all__'

class PharmacySaleMainSerializer(serializers.ModelSerializer):
    class Meta:
        model = PharmacySaleMain
        exclude = ['current_store','sale_no','subtotal','total_amt']

class PharmacySaleMainSerializerView(serializers.ModelSerializer):
    current_store = StoreRegistrationSerializerView()

    class Meta:
        model = PharmacySaleMain
        fields = '__all__'

class ReturnItemTempSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReturnItemTemp
        exclude = ['line_total','price','current_store']

class ReturnItemTempSerializerView(serializers.ModelSerializer):
    current_store = StoreRegistrationSerializerView()
    item_name = ItemMappingSerializerView()
    batch_number = InventorySerializerView()
    class Meta:
        model = ReturnItemTemp
        fields = '__all__'

class StockReturnSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockReturn
        exclude = ['return_number','subtotal','tax_amount','total_amount','status']

class StockReturnSerializerView(serializers.ModelSerializer):
    current_store = StoreRegistrationSerializerView()
    supplier = SupplierRegistrationSerializerView()
    class Meta:
        model = StockReturn
        fields = '__all__'

class StockReturnItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockReturnItem
        exclude = ['unit_price','total_price']

class StockReturnItemView(serializers.ModelSerializer):
    stock_return = StockReturnSerializerView()
    item_name = ItemMappingSerializerView()
    batch_number = InventorySerializerView()
    class Meta:
        model = StockReturnItem
        fields = '__all__'

class SalesInvoiceSerializerView(serializers.ModelSerializer):
    current_store = StoreRegistrationSerializerView()
    sales = PharmacySaleMainSerializerView()
    class Meta:
        model = SalesInvoice
        fields = '__all__' 

class SalesPaymentSerializerView(serializers.ModelSerializer):
    current_store = StoreRegistrationSerializerView()
    invoice = SalesInvoiceSerializerView()
    class Meta:
        model = SalesPayment
        fields = '__all__'

class SalesPaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalesPayment
        exclude = ['payment_ref','current_store']