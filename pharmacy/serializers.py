from rest_framework import serializers
from .models import *
from user_management.serializers import UserSerializer
from django.core.exceptions import ValidationError


def validate_unique_active_field(model, field_name, field_value, branch):
    """
    Validate if a field's value already exists in the given model
    and if the associated record is not deactivated.
    Additionally, ensures the record belongs to the correct branch.
    """
    if field_value:
        # Build the filter condition dynamically using the field_name and include the branch
        filter_kwargs = {
            field_name: field_value,
            'is_deactivate': False,
            'branch_id': branch  # Assuming `branch` is a foreign key field in the model
        }

        existing_record = model.objects.filter(**filter_kwargs).first()

        if existing_record:
            raise ValidationError(f"An active record with {field_name} '{field_value}' already exists in the specified branch.")


class GroupMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupMaster
        fields = "__all__"

class MainStoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = MainStore
        fields = "__all__"

class LocationMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = LocationMaster
        fields = "__all__"

class ClinicalOrDepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClinicalOrDepartment
        fields = "__all__"

class ItemBelongsToMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemBelongsToMaster
        fields = "__all__"

class ItemCategoryMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemCategoryMaster
        fields = "__all__"

class ServiceDepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceDepartment
        fields = "__all__"

class ItemsubcategoryAPIMasterSerializer(serializers.ModelSerializer):
    # itemcategory = ItemCategoryMasterSerializer()
    class Meta:
        model = ItemsubcategoryMaster
        fields = "__all__"

class ItemsubcategoryMasterSerializer(serializers.ModelSerializer):
    itemcategory = ItemCategoryMasterSerializer()
    class Meta:
        model = ItemsubcategoryMaster
        fields = "__all__"
        
class GenericMasterSerializer(serializers.ModelSerializer):
    itemcategory = ItemCategoryMasterSerializer()
    itemsubcategory = ItemsubcategoryMasterSerializer()
    class Meta:
        model = GenericMaster
        fields = "__all__"

class ManufacturerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Manufacturer
        fields = "__all__"

class VisitTyoeMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = VisitTyoeMaster
        fields = "__all__"

class BillingGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = BillingGroup
        fields = "__all__"

class VendorMasterSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorMaster
        fields = "__all__"

class BranchMasterSerializer(serializers.ModelSerializer):
    group_id = serializers.StringRelatedField()
    class Meta:
        model = BranchMaster
        fields = "__all__"

class SubStoreSerializer(serializers.ModelSerializer):
    mainstore = serializers.StringRelatedField()
    class Meta:
        model = SubStore
        fields = "__all__"

class PatientsRegistrationsAllInOneSerializer(serializers.ModelSerializer):
    location = serializers.StringRelatedField()
    new_location = serializers.StringRelatedField()
    class Meta:
        model = PatientsRegistrationsAllInOne
        fields = "__all__"

class ItemsubcategoryMasterSerializer(serializers.ModelSerializer):
    itemcategory = serializers.StringRelatedField()
    class Meta:
        model = ItemsubcategoryMaster
        fields = "__all__"

class PharmacySaleOTCParentSerializer(serializers.ModelSerializer):
    mainstore_id = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    location_id = serializers.StringRelatedField()
    class Meta:
        model = PharmacySaleOTCParent
        fields = "__all__"

class StockOrderParentSerializer(serializers.ModelSerializer):
    vendar_id = serializers.StringRelatedField()
    mainstore = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = StockOrderParent
        fields = "__all__"

class DoctorTableSerializer(serializers.ModelSerializer):
    doctor_belogns_to = serializers.StringRelatedField()
    clinical_department = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = DoctorTable
        fields = "__all__"

class InventoryItemMasterSerializer(serializers.ModelSerializer):
    belongs_to = serializers.StringRelatedField()
    item_category = serializers.StringRelatedField()
    item_subcategory = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    generic_id = serializers.StringRelatedField()
    class Meta:
        model = InventoryItemMaster
        fields = "__all__"

class OTCSalePayementsSerializer(serializers.ModelSerializer):
    op_sale_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = OTCSalePayements
        fields = "__all__"

class StockReceiveParentSerializer(serializers.ModelSerializer):
    so_id = serializers.StringRelatedField()
    supplier = serializers.StringRelatedField()
    location_id = serializers.StringRelatedField()
    mainstore = serializers.StringRelatedField()
    class Meta:
        model = StockReceiveParent
        fields = "__all__"

class PatientVisitMainsSerializer(serializers.ModelSerializer):
    visit_type = serializers.StringRelatedField()
    billing_group = serializers.StringRelatedField()
    doctor = serializers.StringRelatedField()
    clinical_department = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = PatientVisitMains
        fields = "__all__"

class ItemPackSizeMasterSerializer(serializers.ModelSerializer):
    item = serializers.StringRelatedField()
    manufacturer = serializers.StringRelatedField()
    class Meta:
        model = ItemPackSizeMaster
        fields = "__all__"

class MainstoreStocksSerializer(serializers.ModelSerializer):
    item_id = serializers.StringRelatedField()
    mainstore = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = MainstoreStocks
        fields = "__all__"

class VendorPaymentSerializer(serializers.ModelSerializer):
    grn_no = serializers.StringRelatedField()
    po_no = serializers.StringRelatedField()
    vendor_id = serializers.StringRelatedField()
    store_id = serializers.StringRelatedField()
    location_id = serializers.StringRelatedField()
    class Meta:
        model = VendorPayment
        fields = "__all__"

class PharmacySaleOPDParentSerializer(serializers.ModelSerializer):
    uhid = serializers.StringRelatedField()
    visit_id = serializers.StringRelatedField()
    mainstore_id = serializers.StringRelatedField()
    department = serializers.StringRelatedField()
    location_id = serializers.StringRelatedField()
    class Meta:
        model = PharmacySaleOPDParent
        fields = "__all__"

class ClientStockTakeSerializer(serializers.ModelSerializer):
    mainstore = serializers.StringRelatedField()
    item_id = serializers.StringRelatedField()
    pack_size = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = ClientStockTake
        fields = "__all__"

class MainstoreBatchwiseSerializer(serializers.ModelSerializer):
    mainstore = serializers.StringRelatedField()
    item_id = serializers.StringRelatedField()
    pack_size = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = MainstoreBatchwise
        fields = "__all__"

class PharmacySaleOPDTempSerializer(serializers.ModelSerializer):
    item_id = serializers.StringRelatedField()
    pack_size = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = PharmacySaleOPDTemp
        fields = "__all__"

class PharmacySaleOTCchildSerializer(serializers.ModelSerializer):
    op_sales_no = serializers.StringRelatedField()
    pack_size = serializers.StringRelatedField()
    class Meta:
        model = PharmacySaleOTCchild
        fields = "__all__"

class PharmacySaleOTCTempSerializer(serializers.ModelSerializer):
    item_id = serializers.StringRelatedField()
    pack_size = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = PharmacySaleOTCTemp
        fields = "__all__"

class StockOrderChildSerializer(serializers.ModelSerializer):
    so_id = serializers.StringRelatedField()
    item_id = serializers.StringRelatedField()
    itempack_size = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = StockOrderChild
        fields = "__all__"

class StockOrderTempSerializer(serializers.ModelSerializer):
    mainstore = serializers.StringRelatedField()
    item_id = serializers.StringRelatedField()
    itempack_size = serializers.StringRelatedField()
    vendor_id = serializers.StringRelatedField()
    location_id = serializers.StringRelatedField()
    class Meta:
        model = StockOrderTemp
        fields = "__all__"

class StockReceiveChildSerializer(serializers.ModelSerializer):
    grn_id = serializers.StringRelatedField()
    so_id = serializers.StringRelatedField()
    item_id = serializers.StringRelatedField()
    pack_size = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = StockReceiveChild
        fields = "__all__"

class OPDSalePayementsSerializer(serializers.ModelSerializer):
    op_sale_no = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = OPDSalePayements
        fields = "__all__"

class PharmacySaleOPDchildSerializer(serializers.ModelSerializer):
    op_sales_no = serializers.StringRelatedField()
    item_id = serializers.StringRelatedField()
    pack_size = serializers.StringRelatedField()
    location = serializers.StringRelatedField()
    class Meta:
        model = PharmacySaleOPDchild
        fields = "__all__"

class DummyTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = DummyTable
        fields = "__all__"



class GenericMastersSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = GenericMaster
        fields = "__all__"
