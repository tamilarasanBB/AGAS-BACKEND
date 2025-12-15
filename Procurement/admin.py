from django.contrib import admin

# Register your models here.
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from Procurement.models import *

# Create resources
class SupplierRegistrationResource(resources.ModelResource):
    class Meta:
        model = SupplierRegistration

# Register in admin with ImportExport
@admin.register(SupplierRegistration)
class SupplierRegistrationAdmin(ImportExportModelAdmin):
    resource_class = SupplierRegistrationResource
    list_display = ('id','supplier_name')

class StoreRegistrationResource(resources.ModelResource):
    class Meta:
        model = StoreRegistration

# Register in admin with ImportExport
@admin.register(StoreRegistration)
class StoreRegistrationAdmin(ImportExportModelAdmin):
    resource_class = StoreRegistrationResource
    list_display = ('id','store_name')

class ItemCategoryMastersResource(resources.ModelResource):
    class Meta:
        model = ItemCategoryMasters

# Register in admin with ImportExport
@admin.register(ItemCategoryMasters)
class ItemCategoryMastersAdmin(ImportExportModelAdmin):
    resource_class = ItemCategoryMastersResource
    list_display = ('id','item_category') 

class ItemsubcategoryMastersResource(resources.ModelResource):
    class Meta:
        model = ItemsubcategoryMasters

# Register in admin with ImportExport
@admin.register(ItemsubcategoryMasters)
class ItemsubcategoryMastersAdmin(ImportExportModelAdmin):
    resource_class = ItemsubcategoryMastersResource
    list_display = ('id','itemsubcategory')

class GenericMastersResource(resources.ModelResource):
    class Meta:
        model = GenericMasters

# Register in admin with ImportExport
@admin.register(GenericMasters)
class GenericMastersAdmin(ImportExportModelAdmin):
    resource_class = GenericMastersResource
    list_display = ('id','generic_name')

class UnitMastersResource(resources.ModelResource):
    class Meta:
        model = UnitMasters

# Register in admin with ImportExport
@admin.register(UnitMasters)
class UnitMastersAdmin(ImportExportModelAdmin):
    resource_class = UnitMastersResource
    list_display = ('id','unit')

class ItemMasterResource(resources.ModelResource):
    class Meta:
        model = ItemMaster

# Register in admin with ImportExport
@admin.register(ItemMaster)
class ItemMasterAdmin(ImportExportModelAdmin):
    resource_class = ItemMasterResource
    list_display = ('id','product_name')

class ItemMappingResource(resources.ModelResource):
    class Meta:
        model = ItemMapping

# Register in admin with ImportExport
@admin.register(ItemMapping)
class ItemMappingAdmin(ImportExportModelAdmin):
    resource_class = ItemMappingResource
    list_display = ('id','item_name')

class ItemPackagesResource(resources.ModelResource):
    class Meta:
        model = ItemPackages

# Register in admin with ImportExport
@admin.register(ItemPackages)
class ItemPackagesAdmin(ImportExportModelAdmin):
    resource_class = ItemPackagesResource
    list_display = ('id','item_name')



class PurchaseOrderResource(resources.ModelResource):
    class Meta:
        model = PurchaseOrder

# Register in admin with ImportExport
@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(ImportExportModelAdmin):
    resource_class = PurchaseOrderResource
    list_display = ('id','po_number')

class PurchaseOrderItemResource(resources.ModelResource):
    class Meta:
        model = PurchaseOrderItem

# Register in admin with ImportExport
@admin.register(PurchaseOrderItem)
class PurchaseOrderItemAdmin(ImportExportModelAdmin):
    resource_class = PurchaseOrderItemResource
    list_display = ('id','purchase_order','item_name')

class GoodsReceivedResource(resources.ModelResource):
    class Meta:
        model = GoodsReceived

# Register in admin with ImportExport
@admin.register(GoodsReceived)
class GoodsReceivedAdmin(ImportExportModelAdmin):
    resource_class = GoodsReceivedResource
    list_display = ('id','grn_number')

class GoodsReceivedItemResource(resources.ModelResource):
    class Meta:
        model = GoodsReceivedItem

# Register in admin with ImportExport
@admin.register(GoodsReceivedItem)
class GoodsReceivedItemAdmin(ImportExportModelAdmin):
    resource_class = GoodsReceivedItemResource
    list_display = ('id','batch_number')

class PurchaseInvoiceResource(resources.ModelResource):
    class Meta:
        model = PurchaseInvoice

# Register in admin with ImportExport
@admin.register(PurchaseInvoice)
class PurchaseInvoiceAdmin(ImportExportModelAdmin):
    resource_class = PurchaseInvoiceResource
    list_display = ('id','invoice_number')

class InventoryResource(resources.ModelResource):
    class Meta:
        model = Inventory

# Register in admin with ImportExport
@admin.register(Inventory)
class InventoryAdmin(ImportExportModelAdmin):
    resource_class = InventoryResource
    list_display = ('id','batch_number')

class OverallInventoryResource(resources.ModelResource):
    class Meta:
        model = OverallInventory

# Register in admin with ImportExport
@admin.register(OverallInventory)
class OverallInventoryAdmin(ImportExportModelAdmin):
    resource_class = OverallInventoryResource
    list_display = ('id','item_name')

class SupplierPaymentResource(resources.ModelResource):
    class Meta:
        model = SupplierPayment

# Register in admin with ImportExport
@admin.register(SupplierPayment)
class SupplierPaymentAdmin(ImportExportModelAdmin):
    resource_class = SupplierPaymentResource
    list_display = ('id','payment_ref')

class StockRequestResource(resources.ModelResource):
    class Meta:
        model = StockRequest

# Register in admin with ImportExport
@admin.register(StockRequest)
class StockRequestAdmin(ImportExportModelAdmin):
    resource_class = StockRequestResource
    list_display = ('id','sr_number')

class StockRequestItemResource(resources.ModelResource):
    class Meta:
        model = StockRequestItem

# Register in admin with ImportExport
@admin.register(StockRequestItem)
class StockRequestItemAdmin(ImportExportModelAdmin):
    resource_class = StockRequestItemResource
    list_display = ('id','stockrequest','item_name')

class DirectTransferTempResource(resources.Resource):
    class Meta:
        model = DirectTransferTemp

@admin.register(DirectTransferTemp)
class DirectTransferTempAdmin(ImportExportModelAdmin):
    resource_class = DirectTransferTempResource
    list_display = ('id','item_name','current_store')

class StockTransferResource(resources.Resource):
    class Meta:
        model = StockTransfer

@admin.register(StockTransfer)
class StockTransferAdmin(ImportExportModelAdmin):
    resource_class = StockTransferResource
    list_display = ('id','transfer_number')   

class StockTransferItemsResource(resources.Resource):
    class Meta:
        model = StockTransferItems

@admin.register(StockTransferItems)
class StockTransferItemsAdmin(ImportExportModelAdmin):
    resource_class = StockTransferItemsResource
    list_display = ('id','expiry_date','transfer_quantity') 

class PharmacySaleItemsTempResource(resources.Resource):
    class Meta:
        model = PharmacySaleItemsTemp

@admin.register(PharmacySaleItemsTemp)
class PharmacySaleItemsTempAdmin(ImportExportModelAdmin):
    resource_class = PharmacySaleItemsTempResource
    list_display = ('id','item_name') 

class PharmacySaleMainResource(resources.Resource):
    class Meta:
        model = PharmacySaleMain

@admin.register(PharmacySaleMain)
class PharmacySaleMainAdmin(ImportExportModelAdmin):
    resource_class = PharmacySaleMainResource
    list_display = ('id','sale_no') 

class PharmacySaleItemsResource(resources.Resource):
    class Meta:
        model = PharmacySaleItems

@admin.register(PharmacySaleItems)
class PharmacySaleItemsAdmin(ImportExportModelAdmin):
    resource_class = PharmacySaleItemsResource
    list_display = ('id','sale_quantity') 

class ReturnItemTempResource(resources.Resource):
    class Meta:
        model = ReturnItemTemp

@admin.register(ReturnItemTemp)
class ReturnItemTempAdmin(ImportExportModelAdmin):
    resource_class = ReturnItemTempResource
    list_display = ('id','return_quantity') 

class StockReturnResource(resources.Resource):
    class Meta:
        model = StockReturn

@admin.register(StockReturn)
class StockReturnAdmin(ImportExportModelAdmin):
    resource_class = StockReturnResource
    list_display = ('id','return_number') 

class StockReturnItemResource(resources.Resource):
    class Meta:
        model = StockReturnItem

@admin.register(StockReturnItem)
class StockReturnItemAdmin(ImportExportModelAdmin):
    resource_class = StockReturnItemResource
    list_display = ('id','return_quantity') 

class SalesInvoiceResource(resources.Resource):
    class Meta:
        model = SalesInvoice

@admin.register(SalesInvoice)
class SalesInvoiceAdmin(ImportExportModelAdmin):
    resource_class = SalesInvoiceResource
    list_display = ('id','invoice_number') 