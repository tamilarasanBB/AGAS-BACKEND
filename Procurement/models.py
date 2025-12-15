from django.db import models
from user_management.models import *
from datetime import date, timedelta, datetime

# Create your models here.


class SupplierRegistration(models.Model):
    supplier_name = models.CharField(max_length=100)
    short_code = models.CharField(max_length=100)
    contact_person = models.CharField(max_length=100, blank=True, null=True)
    address = models.CharField(max_length=100, blank=True, null=True)
    city = models.ForeignKey(
        "master.CityMasterLive", on_delete=models.CASCADE, blank=True, null=True
    )
    district = models.ForeignKey(
        "master.DistrictMasterLive", on_delete=models.CASCADE, blank=True, null=True
    )
    pincode = models.CharField(
        max_length=100,
        blank=True,
        null=True,
    )
    contact_no = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField()
    website = models.CharField(max_length=100, blank=True, null=True)
    rating = models.CharField(
        max_length=100,
        choices=[("1", "1"), ("2", "2"), ("3", "3"), ("4", "4")],
        default="3",
    )
    inactive = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.supplier_name


class StoreRegistration(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    short_code = models.CharField(max_length=255, unique=True)
    store_name = models.CharField(max_length=255)
    address = models.CharField(max_length=255, blank=True, null=True)
    manager = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    store_type = (
        models.CharField(
            max_length=100, choices=[("CPC", "CPC"), ("Normal", "Normal")]
        ),
    )
    department = models.ForeignKey(
        "master.ServiceDepartmentLive", on_delete=models.CASCADE, blank=True, null=True
    )
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.store_name


class ItemCategoryMasters(models.Model):  # eg Medicine, Surgical
    item_category = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.item_category


class ItemsubcategoryMasters(models.Model):  # Analgesic, Antibiotic
    itemcategory = models.ForeignKey(
        "ItemCategoryMasters",
        on_delete=models.CASCADE,
        related_name="%(class)s_itemcategory",
    )
    itemsubcategory = models.CharField(
        max_length=50,
    )
    description = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.itemsubcategory


class GenericMasters(models.Model):
    generic_name = models.CharField(
        max_length=50,
    )
    description = models.CharField(
        max_length=200,
        blank=True,
        null=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.generic_name


class UnitMasters(models.Model):
    unit = models.CharField(max_length=50)
    symbol = models.CharField(max_length=50, blank=True, null=True)
    description = models.CharField(max_length=200, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.unit


class ItemMaster(models.Model):
    product_name = models.CharField(max_length=250)
    category = models.ForeignKey("ItemCategoryMasters", on_delete=models.CASCADE)
    sub_categ = models.ForeignKey(
        "ItemsubcategoryMasters", on_delete=models.CASCADE, blank=True, null=True
    )
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name


class ItemMapping(models.Model):
    PACK_TYPE_CHOICES = [
        ("Tablet", "Tablet"),
        ("Capsule", "Capsule"),
        ("Syrup", "Syrup"),
        ("Strip", "Strip"),
        ("Box", "Box"),
        ("Bottle", "Bottle"),
        ("Vial", "Vial"),
        ("Ampoule", "Ampoule"),
        ("Pack", "Pack"),  # generic pack
    ]
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    item_code = models.CharField(max_length=50)
    item_name = models.ForeignKey(
        ItemMaster, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )
    strength = models.IntegerField(default=0)
    unit = models.ForeignKey(
        "UnitMasters", on_delete=models.CASCADE, related_name="%(class)s_unit"
    )
    generic = models.ForeignKey(
        "GenericMasters", on_delete=models.CASCADE, related_name="%(class)s_generic"
    )
    pack_type = models.CharField(max_length=50, choices=PACK_TYPE_CHOICES)
    units_per_pack = models.IntegerField(default=1)
    price = models.FloatField(default=0.0)  # pack price
    # unitprice = models.FloatField(default=0.0)
    unitprice = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True
    )
    selling_price = models.FloatField(default=0.0)
    tax_rate = models.FloatField(default=0.0)
    discount = models.FloatField(default=0.0)
    discount_type = models.CharField(
        max_length=100,
        choices=[("Percentage", "Percentage"), ("Fixed", "Fixed")],
        blank=True,
        null=True,
    )
    lowstock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.item_name)


class ItemPackages(models.Model):
    item_code = models.CharField(max_length=50)
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )
    quantity = models.IntegerField(default=0)
    price = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.item_name


class PurchaseOrder(models.Model):
    """Main Purchase Order Table."""

    PO_STATUS_CHOICES = [
        ("draft", "Draft"),
        ("pending", "Pending Approval"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("partial", "Partially Received"),
        ("received", "Fully Received"),
        ("cancelled", "Cancelled"),
    ]
    PRIORITY_CHOICES = [("High", "High"), ("Medium", "Medium"), ("Low", "Low")]
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_storeRegister",
        blank=True,
        null=True,
    )
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    po_number = models.CharField(max_length=50, unique=True)  # Example: PO2025-001
    supplier = models.ForeignKey(
        SupplierRegistration, on_delete=models.CASCADE, related_name="purchase_orders"
    )
    order_date = models.DateField()
    expected_delivery_date = models.DateField(blank=True, null=True)
    requested_by = models.CharField(max_length=50, blank=True, null=True)
    subtotal = models.FloatField(default=0.0)
    discount = models.FloatField(default=0.0)
    tax = models.FloatField(default=0.0)
    shipping_charges = models.FloatField(default=0.0)
    total_amount = models.FloatField(default=0.0)
    priority = models.CharField(max_length=50, choices=PRIORITY_CHOICES)
    remarks = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=PO_STATUS_CHOICES, default="draft")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"PO {self.po_number} - {self.supplier}"


class PurchaseOrderItem(models.Model):
    PACK_TYPE_CHOICES = [
        ("Tablet", "Tablet"),
        ("Capsule", "Capsule"),
        ("Syrup", "Syrup"),
        ("Strip", "Strip"),
        ("Box", "Box"),
        ("Bottle", "Bottle"),
        ("Vial", "Vial"),
        ("Ampoule", "Ampoule"),
        ("Pack", "Pack"),  # generic pack
    ]
    GRN_STATUS_CHOICES = [
        ("draft", "Draft"),
        ("received", "Received"),
        ("partial", "Partially Received"),
        ("closed", "Closed"),
    ]
    purchase_order = models.ForeignKey(
        PurchaseOrder, on_delete=models.CASCADE, related_name="%(class)s_po"
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )  # or link to ItemMaster if you already have
    quantity = models.PositiveIntegerField(default=0)
    receive_qty = models.PositiveIntegerField(default=0)
    pending_receive = models.PositiveIntegerField(default=0, blank=True, null=True)
    price = models.FloatField(default=0.0)
    discount = models.FloatField(default=0.0)  # % per item
    tax = models.FloatField(default=0.0)
    line_total = models.FloatField(default=0.0)  # (qty * unit_price) - discount + tax
    received_status = models.CharField(
        max_length=20, choices=GRN_STATUS_CHOICES, default="draft"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # Step 1: Calculate total before discount
        total = self.quantity * self.price

        # Step 2: Apply discount %
        discount_amount = (self.discount / 100) * total
        total_after_discount = total - discount_amount

        # Step 3: Apply tax %
        tax_amount = (self.tax / 100) * total_after_discount

        # Step 4: Final line total
        self.line_total = total_after_discount + tax_amount

        super().save(*args, **kwargs)


class GoodsReceived(models.Model):
    """Main GRN Table for supplier deliveries."""

    grn_number = models.CharField(max_length=50, unique=True)  # e.g., GRN2025-001
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_storeRegister",
        blank=True,
        null=True,
    )

    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    purchase_order = models.ForeignKey(
        PurchaseOrder, on_delete=models.CASCADE, related_name="%(class)s_grns"
    )
    received_date = models.DateField()
    received_by = models.CharField(max_length=100, blank=True, null=True)
    subtotal = models.FloatField(default=0.0)  # without add discount and tax
    tax_amount = models.FloatField(default=0.0)  # currently not use
    other_charges = models.FloatField(default=0.0)
    total_amount = models.FloatField(default=0.0)
    remarks = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"GRN {self.grn_number} for {self.purchase_order.po_number}"


class GoodsReceivedItem(models.Model):
    """Item details for each GRN (with batch & expiry for hospital inventory)."""

    grn = models.ForeignKey(
        GoodsReceived, on_delete=models.CASCADE, related_name="%(class)s_grn"
    )
    po_item = models.ForeignKey(
        PurchaseOrderItem, on_delete=models.CASCADE, related_name="%(class)s_grn_items"
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )  # or link to ItemMaster if you already have
    batch_number = models.CharField(max_length=100, blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    received_quantity = models.PositiveIntegerField(default=0)
    rejected_quantity = models.PositiveIntegerField(default=0)  # not use
    price = models.FloatField(default=0.0)
    discount = models.FloatField(default=0.0)
    tax_percent = models.FloatField(default=0.0)
    line_total = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Inventory(models.Model):
    store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_store",
        blank=True,
        null=True,
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )  # or FK to ItemMaster
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    batch_number = models.CharField(max_length=100, blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    received_quantity = models.PositiveIntegerField(default=0)
    issued_quantity = models.PositiveIntegerField(default=0)  # used qty
    balance_quantity = models.PositiveIntegerField(default=0)  # current qty
    unit_price = models.FloatField(default=0.0)
    status = models.CharField(
        max_length=100,
        choices=[
            ("valid", "valid"),
            ("expiring soon", "expiring soon"),
            ("Expired", "Expired"),
        ],
        default="valid",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        today = date.today()

        if self.expiry_date:
            # ✅ Convert expiry_date to a date object if it's a string
            if isinstance(self.expiry_date, str):
                try:
                    self.expiry_date = datetime.strptime(
                        self.expiry_date, "%Y-%m-%d"
                    ).date()
                except ValueError:
                    raise ValueError("expiry_date must be in YYYY-MM-DD format")

            # ✅ Now safe to compare
            if self.expiry_date < today:
                self.status = "expired"
            elif self.expiry_date <= today + timedelta(days=30):  # threshold (30 days)
                self.status = "expiring soon"
            else:
                self.status = "valid"
        else:
            self.status = "valid"  # no expiry → consider valid

        super().save(*args, **kwargs)


# def save(self, *args, **kwargs):
# 	"""Auto-update status before saving."""
# 	today = date.today()

# 	if self.expiry_date:
# 		print('expiry_datedsajh', self.expiry_date)
# 		print('todayjdsajh', today)
# 		print('expiry_date type:', type(self.expiry_date))
# 		print('today type:', type(today))

# 		if self.expiry_date < today:
# 			self.status = 'expired'
# 		elif self.expiry_date <= today + timedelta(days=30):  # threshold (30 days)
# 			self.status = 'expiring soon'
# 		else:
# 			self.status = 'valid'
# 	else:
# 		self.status = 'valid'  # no expiry → consider valid

# 	super().save(*args, **kwargs)


class OverallInventory(models.Model):
    """Overall Inventory per item (sum of all batches)."""

    store = models.ForeignKey(
        StoreRegistration, on_delete=models.CASCADE, related_name="%(class)s_store"
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )
    total_received = models.PositiveIntegerField(default=0)
    total_issued = models.PositiveIntegerField(default=0)
    total_balance = models.PositiveIntegerField(default=0)
    stocklevel = models.CharField(
        max_length=100,
        choices=[
            ("In stock", "In stock"),
            ("low stock", "low stock"),
            ("out of stock", "out of stock"),
        ],
        default="In stock",
    )
    last_updated = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        # Get threshold from ItemMapping
        low_stock_threshold = getattr(
            self.item_name, "lowstock", 0
        )  # assuming ItemMapping.lowstock exists

        # Decide stock level
        if self.total_balance <= 0:
            self.stocklevel = "out of stock"
        elif self.total_balance <= low_stock_threshold:
            self.stocklevel = "low stock"
        else:
            self.stocklevel = "In stock"

        super().save(*args, **kwargs)


class PurchaseInvoice(models.Model):
    """Supplier invoice (after GRN)."""

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("unpaid", "Unpaid"),
        ("partial", "Partially Paid"),
        ("paid", "Fully Paid"),
        ("cancelled", "Cancelled"),
    ]
    store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_store",
        blank=True,
        null=True,
    )
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    invoice_number = models.CharField(max_length=100, unique=True)  # e.g., INV2025-001
    supplier = models.ForeignKey(
        SupplierRegistration, on_delete=models.CASCADE, related_name="invoices"
    )
    grn = models.ForeignKey(
        GoodsReceived, on_delete=models.CASCADE, related_name="invoices"
    )

    invoice_date = models.DateField()
    due_date = models.DateField(blank=True, null=True)

    subtotal = models.FloatField(default=0.0)
    discount_amount = models.FloatField(default=0.0)
    tax_amount = models.FloatField(default=0.0)
    other_charges = models.FloatField(default=0.0)
    total_amount = models.FloatField(default=0.0)

    paid_amount = models.FloatField(default=0.0)
    balance_amount = models.FloatField(default=0.0)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    remarks = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class SupplierPayment(models.Model):
    """Payments made to suppliers against invoices."""

    PAYMENT_METHOD_CHOICES = [
        ("cash", "Cash"),
        ("bank_transfer", "Bank Transfer"),
        ("cheque", "Cheque"),
        ("upi", "UPI"),
        ("card", "Card"),
    ]

    payment_ref = models.CharField(max_length=100, unique=True)  # e.g., PAY2025-001
    supplier = models.ForeignKey(
        SupplierRegistration, on_delete=models.CASCADE, related_name="payments"
    )
    invoice = models.ForeignKey(
        PurchaseInvoice, on_delete=models.CASCADE, related_name="payments"
    )

    payment_date = models.DateField()
    amount_paid = models.DecimalField(max_digits=12, decimal_places=2)

    payment_method = models.CharField(
        max_length=20, choices=PAYMENT_METHOD_CHOICES, default="bank_transfer"
    )
    transaction_reference = models.CharField(max_length=255, blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment {self.payment_ref} - {self.supplier} ({self.amount_paid})"


class StockRequest(models.Model):
    """Main Purchase Order Table."""

    SR_STATUS_CHOICES = [
        ("draft", "Draft"),
        ("pending", "Pending Approval"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
        ("partial", "Partially Received"),
        ("received", "Fully Received"),
        ("cancelled", "Cancelled"),
    ]
    PRIORITY_CHOICES = [("High", "High"), ("Medium", "Medium"), ("Low", "Low")]

    sr_number = models.CharField(max_length=50, unique=True)  # Example: PO2025-001
    requested_from = models.ForeignKey(
        StoreRegistration, on_delete=models.CASCADE, related_name="%(class)s_store"
    )
    requested_to = models.ForeignKey(
        StoreRegistration, on_delete=models.CASCADE, related_name="%(class)s_store1"
    )
    request_date = models.DateField()
    expected_delivery_date = models.DateField(blank=True, null=True)
    requested_by = models.CharField(max_length=50, blank=True, null=True)
    subtotal = models.FloatField(default=0.0)
    discount = models.FloatField(default=0.0)
    tax = models.FloatField(default=0.0)
    shipping_charges = models.FloatField(default=0.0)
    total_amount = models.FloatField(default=0.0)
    priority = models.CharField(max_length=50, choices=PRIORITY_CHOICES)
    remarks = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=SR_STATUS_CHOICES, default="draft")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"PO {self.sr_number} - {self.requested_from}"


class StockRequestItem(models.Model):
    PACK_TYPE_CHOICES = [
        ("Tablet", "Tablet"),
        ("Capsule", "Capsule"),
        ("Syrup", "Syrup"),
        ("Strip", "Strip"),
        ("Box", "Box"),
        ("Bottle", "Bottle"),
        ("Vial", "Vial"),
        ("Ampoule", "Ampoule"),
        ("Pack", "Pack"),  # generic pack
    ]
    GRN_STATUS_CHOICES = [
        ("draft", "Draft"),
        ("received", "Received"),
        ("partial", "Partially Received"),
        ("closed", "Closed"),
    ]
    stockrequest = models.ForeignKey(
        StockRequest, on_delete=models.CASCADE, related_name="%(class)s_request"
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )  # or link to ItemMaster if you already have
    quantity = models.PositiveIntegerField(default=0)
    receive_qty = models.PositiveIntegerField(default=0)
    pending_receive = models.PositiveIntegerField(default=0)
    price = models.FloatField(default=0.0)
    discount = models.FloatField(default=0.0)  # % per item
    tax = models.FloatField(default=0.0)
    line_total = models.FloatField(default=0.0)  # (qty * unit_price) - discount + tax
    received_status = models.CharField(
        max_length=20, choices=GRN_STATUS_CHOICES, default="draft"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        # Step 1: Calculate total before discount
        total = self.quantity * self.price

        # Step 2: Apply discount %
        discount_amount = (self.discount / 100) * total
        total_after_discount = total - discount_amount

        # Step 3: Apply tax %
        tax_amount = (self.tax / 100) * total_after_discount

        # Step 4: Final line total
        self.line_total = total_after_discount + tax_amount

        super().save(*args, **kwargs)


class DirectTransferTemp(models.Model):
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_currentstore",
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )  # or link to ItemMaster if you already have
    batch_number = models.ForeignKey(
        Inventory,
        on_delete=models.CASCADE,
        null=True,
        related_name="%(class)s_batchwiseitem",
    )
    transfer_quantity = models.PositiveIntegerField(default=0)
    price = models.FloatField(default=0.0)
    line_total = models.FloatField(default=0.0)


class StockTransfer(models.Model):
    """Main GRN Table for supplier deliveries."""

    transfer_number = models.CharField(max_length=50, unique=True)  # e.g., GRN2025-001
    requesting = models.ForeignKey(
        StockRequest,
        on_delete=models.CASCADE,
        related_name="%(class)s_request_from",
        blank=True,
        null=True,
    )
    transfer_from = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_transferfrom",
    )
    transfer_to = models.ForeignKey(
        StoreRegistration, on_delete=models.CASCADE, related_name="%(class)s_transferto"
    )
    transfer_date = models.DateField()
    transfer_by = models.CharField(max_length=100, blank=True, null=True)
    subtotal = models.FloatField(default=0.0)  # without add discount and tax
    tax_amount = models.FloatField(default=0.0)  # currently not use
    total_amount = models.FloatField(default=0.0)
    remarks = models.TextField(blank=True, null=True)
    transfer_status = models.CharField(
        max_length=100, choices=[("Pending", "Pending"), ("Delivered", "Delivered")]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.transfer_number}"


class StockTransferItems(models.Model):
    transferid = models.ForeignKey(
        StockTransfer, on_delete=models.CASCADE, related_name="%(class)s_transferid"
    )
    requested_item = models.ForeignKey(
        StockRequestItem,
        on_delete=models.CASCADE,
        related_name="%(class)s_requested_item",
        blank=True,
        null=True,
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )  # or link to ItemMaster if you already have
    batch_number = models.ForeignKey(
        Inventory,
        on_delete=models.CASCADE,
        null=True,
        related_name="%(class)s_batchwiseitem",
    )
    expiry_date = models.DateField(blank=True, null=True)
    transfer_quantity = models.PositiveIntegerField(default=0)
    price = models.FloatField(default=0.0)
    line_total = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class ReturnItemTemp(models.Model):
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_currentstore",
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )  # or link to ItemMaster if you already have
    batch_number = models.ForeignKey(
        Inventory,
        on_delete=models.CASCADE,
        null=True,
        related_name="%(class)s_batchwiseitem",
    )
    return_quantity = models.PositiveIntegerField(default=0)
    price = models.FloatField(default=0.0)
    line_total = models.FloatField(default=0.0)


class StockReturn(models.Model):
    return_number = models.CharField(max_length=100, unique=True)
    current_store = models.ForeignKey(
        StoreRegistration, on_delete=models.CASCADE, related_name="stock_returns"
    )
    supplier = models.ForeignKey(
        SupplierRegistration,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="stock_returns",
    )
    return_date = models.DateField()
    return_by = models.CharField(max_length=100)
    reason = models.TextField()
    total_amount = models.FloatField(default=0.0)
    status = models.CharField(
        max_length=20,
        choices=[
            ("draft", "Draft"),
            ("submitted", "Submitted"),
            ("approved", "Approved"),
            ("completed", "Completed"),
            ("rejected", "Rejected"),
        ],
        default="draft",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class StockReturnItem(models.Model):
    stock_return = models.ForeignKey(
        StockReturn, on_delete=models.CASCADE, related_name="items"
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )
    inventory = models.ForeignKey(
        Inventory, on_delete=models.CASCADE, related_name="return_items"
    )
    return_quantity = models.PositiveIntegerField()
    unit_price = models.FloatField(default=0.0)
    total_price = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class PharmacySaleItemsTemp(models.Model):
    TYPE = [("loose", "Loose"), ("Pack", "Pack")]
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_stock_returns",
    )
    item_name = models.ForeignKey(
        ItemMapping, on_delete=models.CASCADE, null=True, related_name="%(class)s_items"
    )
    types = models.CharField(max_length=100, choices=TYPE)
    sale_quantity = models.PositiveIntegerField()
    unit_price = models.FloatField(default=0.0)
    total_price = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class PharmacySaleMain(models.Model):
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_stock_returns",
    )
    sale_no = models.CharField(max_length=100, unique=True)
    customer_name = models.CharField(max_length=70, blank=True, null=True)
    phone_no = models.CharField(max_length=70, blank=True, null=True)
    discount = models.FloatField(default=0.0)
    tax = models.FloatField(default=0.0)
    subtotal = models.FloatField(default=0.0)
    total_amt = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class PharmacySaleItems(models.Model):
    TYPE = [("loose", "Loose"), ("Pack", "Pack")]
    sales = models.ForeignKey(
        PharmacySaleMain, on_delete=models.CASCADE, related_name="%(class)s_sales"
    )
    inventory = models.ForeignKey(
        Inventory,
        on_delete=models.CASCADE,
        related_name="%(class)s_return_items",
        blank=True,
        null=True,
    )
    types = models.CharField(max_length=100, choices=TYPE)
    sale_quantity = models.PositiveIntegerField()
    unit_price = models.FloatField()
    total_price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class SalesInvoice(models.Model):
    """Supplier invoice (after GRN)."""

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("unpaid", "Unpaid"),
        ("partial", "Partially Paid"),
        ("paid", "Fully Paid"),
        ("cancelled", "Cancelled"),
    ]
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, blank=True, null=True)
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_stock_returns",
    )
    invoice_number = models.CharField(max_length=100, unique=True)  # e.g., INV2025-001
    sales = models.ForeignKey(
        PharmacySaleMain, on_delete=models.CASCADE, related_name="%(class)s_payments"
    )
    invoice_date = models.DateField()
    due_date = models.DateField(blank=True, null=True)
    subtotal = models.FloatField(default=0.0)
    discount_amount = models.FloatField(default=0.0)
    tax_amount = models.FloatField(default=0.0)
    total_amount = models.FloatField(default=0.0)
    paid_amount = models.FloatField(default=0.0)
    balance_amount = models.FloatField(default=0.0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    remarks = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class SalesPayment(models.Model):
    PAYMENT_METHOD_CHOICES = [
        ("cash", "Cash"),
        ("bank_transfer", "Bank Transfer"),
        ("cheque", "Cheque"),
        ("upi", "UPI"),
        ("card", "Card"),
    ]
    current_store = models.ForeignKey(
        StoreRegistration,
        on_delete=models.CASCADE,
        related_name="%(class)s_stock_returns",
    )
    payment_ref = models.CharField(max_length=100, unique=True)  # e.g., PAY2025-001
    invoice = models.ForeignKey(
        SalesInvoice, on_delete=models.CASCADE, related_name="%(class)s_salesinvoice"
    )
    payment_date = models.DateField()
    amount_paid = models.FloatField(default=0.0)

    payment_method = models.CharField(
        max_length=20, choices=PAYMENT_METHOD_CHOICES, default="bank_transfer"
    )
    transaction_reference = models.CharField(max_length=255, blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
