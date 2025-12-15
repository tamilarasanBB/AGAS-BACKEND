from django.db import models
from .validations import *
from user_management.models import *
from django.core.validators import FileExtensionValidator, MaxValueValidator


class GroupMaster(models.Model):
	group_id = models.CharField(max_length=200,primary_key=False ,)
	group_name = models.CharField(max_length=200,)
	def __str__(self):
		return self.group_id

class MainStore(models.Model):
	mainstore_id = models.CharField(max_length=255,unique=False ,)
	store_name = models.CharField(max_length=255,unique=False ,)
	location = models.CharField(max_length=255,blank=True, null=True ,)
	manager = models.CharField(max_length=255,)
	contact_number = models.CharField(max_length=15,)
	email = models.EmailField(blank=True, null=True,)
	description = models.TextField(blank=True, null=True,)
	is_active = models.BooleanField(default=True, )
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.mainstore_id

class LocationMaster(models.Model):
	location_name = models.CharField(max_length=50,)
	status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],)
	description = models.TextField(blank=True, null=True,)
	def __str__(self):
		return self.location_name

class ClinicalOrDepartment(models.Model):
	clinical_department = models.CharField(max_length=100,)
	description = models.CharField(max_length=200,blank=True, null=True ,)
	def __str__(self):
		return self.clinical_department

class ItemBelongsToMaster(models.Model):
	belongs_to = models.CharField(max_length=100,)
	def __str__(self):
		return self.belongs_to


class ItemCategoryMaster(models.Model):
	code = models.CharField(max_length=50,null=True,blank=True)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	item_category = models.CharField(max_length=100,null=True,blank=True)
	description = models.TextField(max_length=200,blank=True, null=True,)
	is_deactivate = models.BooleanField(default=False,null=True,blank=True)
	created_by = models.ForeignKey(User, related_name='ItemCategoryMaster_created_by', on_delete=models.SET_NULL,
								null=True,blank=True)
	updated_by = models.ForeignKey(User, related_name='ItemCategoryMaster_updated_by', on_delete=models.SET_NULL,
								null=True,blank=True)
	created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)

	def __str__(self):
		return self.item_category


class ItemsubcategoryMaster(models.Model):
	code = models.CharField(max_length=50,null=True,blank=True)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	itemcategory = models.ForeignKey('pharmacy.ItemCategoryMaster', on_delete=models.CASCADE, related_name='%(class)s_itemcategory',null=True,blank=True)
	itemsubcategory = models.CharField(max_length=50,null=True,blank=True)
	description = models.CharField(max_length=200,blank=True, null=True ,)
	is_deactivate = models.BooleanField(default=False,null=True,blank=True)
	created_by = models.ForeignKey(User, related_name='ItemsubcategoryMasters_created_by', on_delete=models.SET_NULL,
								null=True,blank=True)
	updated_by = models.ForeignKey(User, related_name='ItemsubcategoryMasters_updated_by', on_delete=models.SET_NULL,
								null=True,blank=True)
	created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)



class ServiceDepartment(models.Model):
	service_department = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)
	isactive = models.BooleanField(default=True, )
	def __str__(self):
		return self.service_department


class GenericMaster(models.Model):
	code = models.CharField(max_length=50,null=True,blank=True)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
	itemcategory = models.ForeignKey('pharmacy.ItemCategoryMaster', on_delete=models.CASCADE, related_name='%(class)s_itemcategory',null=True,blank=True)
	itemsubcategory = models.ForeignKey('pharmacy.ItemsubcategoryMaster', on_delete=models.CASCADE, related_name='%(class)s_Itemsubcategorys',null=True,blank=True)
	medicine_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
	generic_name = models.CharField(max_length=50,blank=True, null=True ,)
	description = models.CharField(max_length=200,blank=True, null=True ,)
	is_deactivate = models.BooleanField(default=False,null=True,blank=True)
	created_by = models.ForeignKey(User, related_name='GenericMaster_created_by', on_delete=models.SET_NULL,
								null=True,blank=True)
	updated_by = models.ForeignKey(User, related_name='GenericMaster_updated_by', on_delete=models.SET_NULL,
								null=True,blank=True)
	created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)
	updated_at = models.DateTimeField(auto_now=True,null=True,blank=True)
 
	def __str__(self):
		return self.generic_name


class Manufacturer(models.Model):
	manufacturer_name = models.CharField(max_length=255,)
	description = models.TextField(blank=True, null=True,)
	is_active = models.BooleanField(default=True, )
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.manufacturer_name

class VisitTyoeMaster(models.Model):
	visit_type = models.CharField(max_length=100,unique=False ,)
	description = models.CharField(max_length=300,)
	def __str__(self):
		return self.visit_type

class BillingGroup(models.Model):
	billing_group_id = models.CharField(max_length=50,unique=False , null=True)
	billing_group = models.CharField(max_length=100,)
	status = models.CharField(max_length=20,choices=[('Active', 'Active'), ('In Active', 'In active')],default="Active", )
	def __str__(self):
		return self.billing_group_id

class VendorMaster(models.Model):
	vendor_name = models.CharField(max_length=100,)
	vendor_short_name = models.CharField(max_length=100,)
	contact_person = models.CharField(max_length=100,blank=True, null=True ,)
	address = models.CharField(max_length=100,blank=True, null=True ,)
	city = models.CharField(max_length=100,)
	district = models.CharField(max_length=100,)
	pincode = models.CharField(max_length=100,blank=True, null=True ,)
	phone1 = models.CharField(max_length=100,blank=True, null=True ,)
	phone2 = models.CharField(max_length=100,blank=True, null=True ,)
	fax_no = models.CharField(max_length=100,blank=True, null=True ,)
	email = models.CharField(max_length=100,blank=True, null=True ,)
	website = models.CharField(max_length=100,blank=True, null=True ,)
	tax_id = models.CharField(max_length=100,blank=True, null=True ,)
	rating = models.CharField(max_length=100,blank=True, null=True ,choices=[('1', '1'), ('2', '2'), ('3', '3'), ('4', '4')],)
	afc_code = models.CharField(max_length=100,blank=True, null=True ,)
	type_char = models.CharField(max_length=100,blank=True, null=True ,)
	payment_mode = models.CharField(max_length=100,blank=True, null=True ,)
	payment_terms = models.CharField(max_length=100,blank=True, null=True ,)
	inactive = models.BooleanField()
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.vendor_name

class BranchMaster(models.Model):
	group_id = models.ForeignKey('pharmacy.GroupMaster', on_delete=models.CASCADE, related_name='%(class)s_group_id')
	branch_id = models.CharField(max_length=200,primary_key=False ,)
	branch_name = models.CharField(max_length=200,)
	branch_type = models.CharField(max_length=200,choices=[('HOSPITAL', 'Hospital'), ('CLINIC', 'Clinic'), ('PHARMACY', 'Pharmacy'), ('LAB', 'Lab')],)
	def __str__(self):
		return self.branch_id

class SubStore(models.Model):
	substore_id = models.CharField(max_length=255,unique=False ,)
	mainstore = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, related_name='%(class)s_mainstore')
	store_name = models.CharField(max_length=255,)
	location = models.CharField(max_length=255,blank=True, null=True ,)
	manager = models.CharField(max_length=255,)
	contact_number = models.CharField(max_length=15,)
	email = models.EmailField(blank=True, null=True,)
	description = models.TextField(blank=True, null=True,)
	is_active = models.BooleanField(default=True, )
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.substore_id

class PatientsRegistrationsAllInOne(models.Model):
	uhid = models.CharField(max_length=50,unique=False ,)
	title = models.CharField(max_length=50,)
	first_name = models.CharField(max_length=100,)
	middle_name = models.CharField(max_length=100,blank=True, null=True ,)
	last_name = models.CharField(max_length=100,)
	age = models.IntegerField()
	dob = models.DateField()
	gender = models.CharField(max_length=50,)
	patient_profile = models.ImageField(upload_to="images/", blank=True, null=True,)
	registration_date_and_time = models.DateTimeField(auto_now_add=True,)
	blood_group = models.CharField(max_length=50,blank=True, null=True ,)
	marital_status = models.CharField(max_length=50,)
	father_or_husband_name = models.CharField(max_length=100,)
	mother_name = models.CharField(max_length=100,blank=True, null=True ,)
	mobile_number = models.CharField(max_length=20,)
	address = models.CharField(max_length=300,blank=True, null=True ,)
	referred_by = models.CharField(max_length=100,)
	city = models.CharField(max_length=100,blank=True, null=True ,)
	state = models.CharField(max_length=100,blank=True, null=True ,)
	country = models.CharField(max_length=100,)
	pin_code = models.CharField(max_length=8,blank=True, null=True ,)
	aadhar_card = models.CharField(max_length=100,blank=True, null=True ,)
	pan_card = models.CharField(max_length=100,blank=True, null=True ,)
	next_of_kin = models.CharField(max_length=100,blank=True, null=True ,)
	next_of_kin_mob_no = models.CharField(max_length=20,blank=True, null=True ,)
	alternate_contact_number = models.CharField(max_length=20,)
	nationality = models.CharField(max_length=100,)
	email = models.CharField(max_length=100,blank=True, null=True ,)
	staff_member = models.CharField(max_length=100,blank=True, null=True ,)
	relationship = models.CharField(max_length=100,blank=True, null=True ,)
	allow_photo_at_nursing_station = models.CharField(max_length=100,blank=True, null=True ,)
	notable = models.CharField(max_length=100,blank=True, null=True ,)
	in_cash = models.CharField(max_length=100,blank=True, null=True ,)
	is_senior_citizen = models.CharField(max_length=100,blank=True, null=True ,)
	billing_group = models.CharField(max_length=100,)
	nhif_ins_cor_name = models.CharField(max_length=100,default="Cash", )
	nhif_ins_cor_id = models.CharField(max_length=100,blank=True, null=True ,)
	card_number = models.CharField(max_length=100,blank=True, null=True ,)
	relation = models.CharField(max_length=100,)
	valid_upto = models.DateField(blank=True, null=True,)
	sum_insured_amount = models.CharField(max_length=100,default="0", )
	ins_doc_upload = models.ImageField(upload_to="ins_document/", )
	ins_id_upload = models.ImageField(upload_to="ins_id_document/", )
	is_inactive = models.CharField(max_length=100,blank=True, null=True ,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	new_location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_new_location')
	update_status = models.DateTimeField(blank=True, null=True,)
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='PatientsRegistrationsAllInOnecreated_by')
	def __str__(self):
		return self.uhid



class PharmacySaleOTCParent(models.Model):
	op_sales_no = models.CharField(max_length=50,)
	sales_date = models.DateTimeField(auto_now_add=True,)
	date = models.DateField(blank=True, null=True,)
	patient_name = models.CharField(max_length=50,blank=True, null=True ,)
	mobile_no = models.IntegerField(blank=True, null=True,)
	kra = models.CharField(max_length=50,blank=True, null=True ,)
	gender = models.CharField(max_length=50,)
	mainstore_id = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_mainstore_id')
	department = models.ForeignKey('pharmacy.ServiceDepartment', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_department')
	panel = models.CharField(max_length=50,blank=True, null=True ,choices=[('Cash', 'Cash'), ('Insurance/Credit', 'Insurance/credit')],default="Cash", )
	basic_amt = models.FloatField(default="0.0", )
	net_amt = models.FloatField(default="0.0", )
	paid_amount = models.FloatField(default="0.0", )
	paid_status = models.CharField(max_length=50,choices=[('Paid', 'Paid'), ('Partially Paid', 'Partially paid'), ('Pending', 'Pending')],)
	location_id = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location_id')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='PharmacySaleOTCParentcreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.op_sales_no

class StockOrderParent(models.Model):
	so_id = models.CharField(max_length=50,)
	so_datetime = models.DateField()
	vendar_id = models.ForeignKey('pharmacy.VendorMaster', on_delete=models.CASCADE, related_name='%(class)s_vendar_id')
	mainstore = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_mainstore')
	net_amount = models.FloatField(default="0.0", )
	basic_amt = models.FloatField(default="0.0", )
	purpose = models.CharField(max_length=50,blank=True, null=True ,)
	delivery_instruction = models.CharField(max_length=255,blank=True, null=True ,)
	deliver_date = models.DateField(blank=True, null=True,)
	po_status = models.CharField(max_length=50,blank=True, null=True ,)
	issue_status = models.CharField(max_length=50,)
	is_active = models.BooleanField(default=True, )
	reason_delete = models.CharField(max_length=100,blank=True, null=True ,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='StockOrderParentcreated_by')
	def __str__(self):
		return self.so_id

class DoctorTable(models.Model):
	doctor_id = models.CharField(max_length=200,primary_key=False ,)
	doctor_belogns_to = models.ForeignKey('pharmacy.BranchMaster', on_delete=models.CASCADE, related_name='%(class)s_doctor_belogns_to')
	doctor_email_address = models.EmailField()
	doctor_name = models.CharField(max_length=100,)
	doctor_profile_image = models.ImageField(upload_to="images/", )
	doctor_sign_image = models.ImageField(upload_to="images/", )
	doctor_appointment = models.DateField(blank=True, null=True,)
	doctor_address = models.CharField(max_length=500,)
	doctor_date_of_birth = models.DateField()
	doctor_department = models.CharField(max_length=100,blank=True, null=True ,)
	clinical_department = models.ForeignKey('pharmacy.ClinicalOrDepartment', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_clinical_department')
	doctor_status = models.CharField(max_length=100,)
	doctor_fee = models.FloatField()
	doctor_registration_no = models.CharField(max_length=200,)
	registration_exparing_date = models.DateField()
	doctor_register_by = models.CharField(max_length=200,)
	doctor_location = models.CharField(max_length=200,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='DoctorTablecreated_by')
	def __str__(self):
		return self.doctor_id

class InventoryItemMaster(models.Model):
	belongs_to = models.ForeignKey('pharmacy.ItemBelongsToMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_belongs_to')
	item_category = models.ForeignKey('pharmacy.ItemCategoryMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_item_category')
	item_subcategory = models.ForeignKey('pharmacy.ItemsubcategoryMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_item_subcategory')
	item_name = models.CharField(max_length=100,)
	department = models.ForeignKey('pharmacy.ServiceDepartment', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_department')
	generic_id = models.ForeignKey('pharmacy.GenericMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_generic_id')
	shortcode = models.CharField(max_length=100,blank=True, null=True ,)
	tax = models.FloatField(default="0.0", )
	rate = models.FloatField(default="0.0", )
	discount = models.IntegerField(default="0", )
	discount_type = models.CharField(max_length=100,choices=[('Percentage', 'Percentage'), ('Amount', 'Amount')],)
	packing = models.CharField(max_length=100,blank=True, null=True ,)
	contain = models.CharField(max_length=100,blank=True, null=True ,)
	unit = models.CharField(max_length=100,blank=True, null=True ,)
	re_order_level = models.CharField(max_length=100,blank=True, null=True ,)
	conversion_factor = models.CharField(max_length=100,blank=True, null=True ,)
	hsn_code = models.CharField(max_length=100,blank=True, null=True ,)
	hsn_item_code = models.CharField(max_length=100,blank=True, null=True ,)
	remark = models.CharField(max_length=100,blank=True, null=True ,)
	autointent = models.BooleanField(default=False, )
	status = models.BooleanField(default=False, )
	assets = models.BooleanField(default=False, )
	fast_moving_goods = models.BooleanField(default=False, )
	num_of_reuse = models.CharField(max_length=100,blank=True, null=True ,)
	serial_batch_control = models.CharField(max_length=100,blank=True, null=True ,)
	reusable_rate = models.CharField(max_length=100,blank=True, null=True ,)
	min_quantity = models.CharField(max_length=100,blank=True, null=True ,)
	max_quantity = models.CharField(max_length=100,blank=True, null=True ,)
	expiry = models.CharField(max_length=100,blank=True, null=True ,)
	create_by = models.DateField(blank=True, null=True,)
	is_reusable = models.CharField(max_length=100,)
	tpa = models.CharField(max_length=100,blank=True, null=True ,)
	service_charge = models.CharField(max_length=100,blank=True, null=True ,)
	updated_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='InventoryItemMasterupdated_by')
	def __str__(self):
		return self.item_name

class OTCSalePayements(models.Model):
	receipt_no = models.CharField(max_length=100,blank=True, null=True ,)
	op_sale_no = models.ForeignKey('pharmacy.PharmacySaleOTCParent', on_delete=models.CASCADE, related_name='%(class)s_op_sale_no')
	sale_date = models.DateTimeField(auto_now_add=True,)
	mode_type = models.CharField(max_length=30,)
	bill_amt = models.FloatField(blank=True, null=True,)
	paid_amount = models.FloatField(blank=True, null=True,)
	pending_amount = models.FloatField(blank=True, null=True,)
	bank_no = models.CharField(max_length=100,blank=True, null=True ,)
	card_no = models.CharField(max_length=100,blank=True, null=True ,)
	paid_by = models.CharField(max_length=100,blank=True, null=True ,)
	ref_number = models.CharField(max_length=100,blank=True, null=True ,)
	mobile_nummber = models.CharField(max_length=100,blank=True, null=True ,)
	card_holder_name = models.CharField(max_length=100,blank=True, null=True ,)
	date_time = models.DateTimeField(auto_now_add=True,blank=True, null=True,)
	status = models.CharField(max_length=100,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='OTCSalePayementscreated_by')
	def __str__(self):
		return self.receipt_no

class StockReceiveParent(models.Model):
	grn_id = models.CharField(max_length=50,)
	grn_datetime = models.DateField()
	so_id = models.ForeignKey('pharmacy.StockOrderParent', on_delete=models.CASCADE, related_name='%(class)s_so_id')
	invoice_no = models.CharField(max_length=50,)
	supplier = models.ForeignKey('pharmacy.VendorMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_supplier')
	location_id = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location_id')
	mainstore = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, related_name='%(class)s_mainstore')
	basic_amount = models.FloatField(default="0.0", )
	net_amount = models.FloatField(default="0.0", )
	grn_amount = models.FloatField(default="0.0", )
	paid_amount = models.FloatField(default="0.0", )
	payment_status = models.CharField(max_length=50,)
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='StockReceiveParentcreated_by')
	def __str__(self):
		return self.grn_id

class PatientVisitMains(models.Model):
	uhid = models.CharField(max_length=50,)
	visit_date_time = models.DateTimeField(auto_now_add=True,)
	visit_id = models.CharField(max_length=50,)
	visit_type = models.ForeignKey('pharmacy.VisitTyoeMaster', on_delete=models.CASCADE, related_name='%(class)s_visit_type')
	description = models.CharField(max_length=500,blank=True, null=True ,)
	claim_no = models.CharField(max_length=500,blank=True, null=True ,default="Not Initiated", )
	batch_no = models.CharField(max_length=500,blank=True, null=True ,)
	status = models.CharField(max_length=500,blank=True, null=True ,default="open", )
	billing_group = models.ForeignKey('pharmacy.BillingGroup', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_billing_group')
	insurance_name = models.CharField(max_length=50,blank=True, null=True ,)
	doctor = models.ForeignKey('pharmacy.DoctorTable', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_doctor')
	clinical_department = models.ForeignKey('pharmacy.ClinicalOrDepartment', on_delete=models.CASCADE, related_name='%(class)s_clinical_department')
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	uv_id = models.CharField(max_length=100,blank=True, null=True ,)
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='PatientVisitMainscreated_by')
	def __str__(self):
		return self.uhid

class ItemPackSizeMaster(models.Model):
	item = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item')
	manufacturer = models.ForeignKey('pharmacy.Manufacturer', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_manufacturer')
	pack_size = models.IntegerField(default="0", )
	qty = models.IntegerField(blank=True, null=True,default="0", )
	pack_amt = models.FloatField(default="0.0", )
	decription = models.TextField(blank=True, null=True,)
	is_active = models.BooleanField(default=True, )
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.pack_size

class MainstoreStocks(models.Model):
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	mainstore = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, related_name='%(class)s_mainstore')
	inhand_packs = models.IntegerField(default="0.0", )
	inhand_pieces = models.IntegerField(default="0.0", )
	total_qty = models.IntegerField(default="0.0", )
	stock_balance = models.CharField(max_length=50,blank=True, null=True ,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='MainstoreStockscreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	def __str__(self):
		return self.inhand_packs

class VendorPayment(models.Model):
	vendor_payment_no = models.CharField(max_length=50,)
	payment_datetime = models.DateField()
	invoice_no = models.CharField(max_length=50,)
	grn_no = models.ForeignKey('pharmacy.StockReceiveParent', on_delete=models.CASCADE, related_name='%(class)s_grn_no')
	po_no = models.ForeignKey('pharmacy.StockOrderParent', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_po_no')
	vendor_id = models.ForeignKey('pharmacy.VendorMaster', on_delete=models.CASCADE, related_name='%(class)s_vendor_id')
	store_id = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, related_name='%(class)s_store_id')
	location_id = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, related_name='%(class)s_location_id')
	grn_amount = models.FloatField(default="0.0", )
	paid_amount = models.FloatField(blank=True, null=True,default="0.0", )
	payment_status = models.CharField(max_length=50,)
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='VendorPaymentcreated_by')
	def __str__(self):
		return self.vendor_payment_no

class PharmacySaleOPDParent(models.Model):
	op_sales_no = models.CharField(max_length=50,)
	sales_date = models.DateTimeField(auto_now_add=True,)
	date = models.DateField(blank=True, null=True,)
	uhid = models.ForeignKey('pharmacy.PatientsRegistrationsAllInOne', on_delete=models.CASCADE, related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('pharmacy.PatientVisitMains', on_delete=models.CASCADE, related_name='%(class)s_visit_id')
	patient_name = models.CharField(max_length=50,)
	mainstore_id = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_mainstore_id')
	department = models.ForeignKey('pharmacy.ServiceDepartment', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_department')
	panel = models.CharField(max_length=50,blank=True, null=True ,choices=[('Cash', 'Cash'), ('Insurance/Credit', 'Insurance/credit')],)
	basic_amt = models.FloatField(default="0.0", )
	net_amt = models.FloatField(default="0.0", )
	paid_amount = models.FloatField(default="0.0", )
	paid_status = models.CharField(max_length=50,choices=[('Paid', 'Paid'), ('Forward to OPD', 'Forward to opd'), ('Partially Paid', 'Partially paid'), ('Pending', 'Pending')],)
	location_id = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location_id')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='PharmacySaleOPDParentcreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.op_sales_no

class ClientStockTake(models.Model):
	mainstore = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, related_name='%(class)s_mainstore')
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	item_name_id = models.CharField(max_length=50,blank=True, null=True ,)
	expiry_date = models.DateField(blank=True, null=True,)
	batch_no = models.CharField(max_length=50,blank=True, null=True ,)
	inhand_packs = models.IntegerField(default="0.0", )
	pack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pack_size')
	pack_size_name_id = models.CharField(max_length=50,blank=True, null=True ,)
	inhand_pieces = models.IntegerField(default="0.0", )
	piece_amt = models.FloatField(default="0.0", )
	pack_amount = models.FloatField(default="0.0", )
	pack_selling_rate = models.FloatField(default="0.0", )
	piece_selling_rate = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	total_qty = models.IntegerField(default="0.0", )
	stock_balance = models.CharField(max_length=50,blank=True, null=True ,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='ClientStockTakecreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	def __str__(self):
		return self.item_name_id

class MainstoreBatchwise(models.Model):
	mainstore = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, related_name='%(class)s_mainstore')
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	expiry_date = models.DateField()
	batch_no = models.CharField(max_length=50,)
	inhand_packs = models.IntegerField(default="0.0", )
	pack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pack_size')
	inhand_pieces = models.IntegerField(default="0.0", )
	piece_amt = models.FloatField(default="0.0", )
	pack_amount = models.FloatField(default="0.0", )
	pack_selling_rate = models.FloatField(default="0.0", )
	piece_selling_rate = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	total_qty = models.IntegerField(default="0.0", )
	stock_balance = models.CharField(max_length=50,blank=True, null=True ,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='MainstoreBatchwisecreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	def __str__(self):
		return self.expiry_date

class PharmacySaleOPDTemp(models.Model):
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	uhid = models.CharField(max_length=50,blank=True, null=True ,)
	visit_id = models.CharField(max_length=50,blank=True, null=True ,)
	batch_no = models.CharField(max_length=50,)
	expiry_date = models.DateField()
	selling_type = models.CharField(max_length=50,choices=[('Whole', 'Whole'), ('Pieces', 'Pieces')],)
	pack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pack_size')
	mrp = models.FloatField(default="0.0", )
	selling_rate = models.FloatField(default="0.0", )
	quantity = models.PositiveIntegerField(default="0.0", )
	discount = models.IntegerField(default="0.0", )
	discount_amount = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	discount_type = models.CharField(max_length=50,blank=True, null=True ,choices=[('Amount', 'Amount'), ('Percentage', 'Percentage')],)
	final_amount = models.FloatField(default="0.0", )
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='PharmacySaleOPDTempcreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.uhid

class PharmacySaleOTCchild(models.Model):
	op_sales_no = models.ForeignKey('pharmacy.PharmacySaleOTCParent', on_delete=models.CASCADE, related_name='%(class)s_op_sales_no')
	sales_date = models.DateTimeField(auto_now_add=True,)
	batch_no = models.CharField(max_length=50,)
	expiry_date = models.DateField()
	selling_type = models.CharField(max_length=50,)
	pack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pack_size')
	mrp = models.FloatField(default="0.0", )
	selling_rate = models.FloatField(default="0.0", )
	quantity = models.PositiveIntegerField(default="0.0", )
	def __str__(self):
		return self.sales_date

class PharmacySaleOTCTemp(models.Model):
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	batch_no = models.CharField(max_length=50,)
	expiry_date = models.DateField()
	selling_type = models.CharField(max_length=50,choices=[('Whole', 'Whole'), ('Pieces', 'Pieces')],)
	pack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pack_size')
	mrp = models.FloatField(default="0.0", )
	selling_rate = models.FloatField(default="0.0", )
	quantity = models.PositiveIntegerField(default="0.0", )
	discount = models.IntegerField(default="0.0", )
	discount_type = models.CharField(max_length=50,blank=True, null=True ,choices=[('Amount', 'Amount'), ('Percentage', 'Percentage')],)
	discount_amount = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	final_amount = models.FloatField(default="0.0", )
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='PharmacySaleOTCTempcreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.batch_no

class StockOrderChild(models.Model):
	so_id = models.ForeignKey('pharmacy.StockOrderParent', on_delete=models.CASCADE, related_name='%(class)s_so_id')
	so_datetime = models.DateField()
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	request_type = models.CharField(max_length=250,choices=[('Whole', 'Whole')],)
	piece_qty = models.IntegerField(default="0", )
	pack_qty = models.IntegerField(default="0", )
	itempack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_itempack_size')
	piece_amt = models.FloatField(default="0.0", )
	pack_amount = models.FloatField(default="0.0", )
	final_amount = models.FloatField(default="0.0", )
	discount = models.IntegerField(default="0", )
	discount_amt = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	stock_balance = models.CharField(max_length=50,blank=True, null=True ,)
	issued_qty = models.IntegerField(default="0", )
	issue_status = models.CharField(max_length=50,)
	is_active = models.BooleanField(default=True, )
	reason_delete = models.CharField(max_length=100,blank=True, null=True ,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='StockOrderChildcreated_by')
	def __str__(self):
		return self.so_datetime

class StockOrderTemp(models.Model):
	mainstore = models.ForeignKey('pharmacy.MainStore', on_delete=models.CASCADE, related_name='%(class)s_mainstore')
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	request_type = models.CharField(max_length=250,choices=[('Whole', 'Whole'), ('Pieces', 'Pieces')],)
	piece_qty = models.IntegerField(default="0.0", )
	pack_qty = models.IntegerField(default="0.0", )
	itempack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_itempack_size')
	piece_amt = models.FloatField(default="0.0", )
	pack_amount = models.FloatField(default="0.0", )
	final_amount = models.FloatField(default="0.0", )
	vendor_id = models.ForeignKey('pharmacy.VendorMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_vendor_id')
	location_id = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location_id')
	discount = models.IntegerField(default="0.0", )
	discount_amt = models.FloatField(default="0.0", )
	amount = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='StockOrderTempcreated_by')
	def __str__(self):
		return self.request_type

class StockReceiveChild(models.Model):
	grn_id = models.ForeignKey('pharmacy.StockReceiveParent', on_delete=models.CASCADE, related_name='%(class)s_grn_id')
	grn_datetime = models.DateField()
	so_id = models.ForeignKey('pharmacy.StockOrderParent', on_delete=models.CASCADE, related_name='%(class)s_so_id')
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	serial_batch = models.CharField(max_length=50,)
	received_type = models.CharField(max_length=50,choices=[('Whole', 'Whole')],)
	pack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pack_size')
	packs_qty = models.IntegerField(default="0.0", )
	piece_amt = models.FloatField(default="0.0", )
	pack_amount = models.FloatField(default="0.0", )
	pieces = models.IntegerField(default="0.0", )
	received_qty = models.IntegerField(default="0.0", )
	outstanding_qty = models.IntegerField(default="0.0", )
	selling_pack_rate = models.FloatField(default="0.0", )
	selling_pieces_rate = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	total_amt = models.FloatField(default="0.0", )
	discount = models.FloatField(default="0.0", )
	discount_amt = models.FloatField(default="0.0", )
	stock_balance = models.CharField(max_length=50,blank=True, null=True ,)
	expiry_date = models.DateField()
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='StockReceiveChildcreated_by')
	def __str__(self):
		return self.grn_datetime

class OPDSalePayements(models.Model):
	receipt_no = models.CharField(max_length=100,blank=True, null=True ,)
	op_sale_no = models.ForeignKey('pharmacy.PharmacySaleOPDParent', on_delete=models.CASCADE, related_name='%(class)s_op_sale_no')
	sale_date = models.DateTimeField(auto_now_add=True,)
	mode_type = models.CharField(max_length=30,)
	bill_amt = models.FloatField(blank=True, null=True,)
	paid_amount = models.FloatField(blank=True, null=True,)
	pending_amount = models.FloatField(blank=True, null=True,)
	bank_no = models.CharField(max_length=100,blank=True, null=True ,)
	card_no = models.CharField(max_length=100,blank=True, null=True ,)
	paid_by = models.CharField(max_length=100,blank=True, null=True ,)
	ref_number = models.CharField(max_length=100,blank=True, null=True ,)
	mobile_nummber = models.CharField(max_length=100,blank=True, null=True ,)
	card_holder_name = models.CharField(max_length=100,blank=True, null=True ,)
	date_time = models.DateTimeField(auto_now_add=True,blank=True, null=True,)
	status = models.CharField(max_length=100,)
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='OPDSalePayementscreated_by')
	def __str__(self):
		return self.receipt_no

class PharmacySaleOPDchild(models.Model):
	op_sales_no = models.ForeignKey('pharmacy.PharmacySaleOPDParent', on_delete=models.CASCADE, related_name='%(class)s_op_sales_no')
	sales_date = models.DateTimeField(auto_now_add=True,)
	item_id = models.ForeignKey('pharmacy.InventoryItemMaster', on_delete=models.CASCADE, related_name='%(class)s_item_id')
	batch_no = models.CharField(max_length=50,)
	expiry_date = models.DateField()
	selling_type = models.CharField(max_length=50,choices=[('Whole', 'Whole'), ('Pieces', 'Pieces')],)
	pack_size = models.ForeignKey('pharmacy.ItemPackSizeMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_pack_size')
	mrp = models.FloatField(default="0.0", )
	selling_rate = models.FloatField(default="0.0", )
	quantity = models.PositiveIntegerField(default="0.0", )
	discount = models.IntegerField(default="0.0", )
	discount_amount = models.FloatField(default="0.0", )
	tax = models.FloatField(default="0.0", )
	discount_type = models.CharField(max_length=50,blank=True, null=True ,choices=[('Amount', 'Amount'), ('Percentage', 'Percentage')],)
	final_amount = models.FloatField(default="0.0", )
	location = models.ForeignKey('pharmacy.LocationMaster', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')
	created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='PharmacySaleOPDchildcreated_by')
	created_at=models.DateTimeField(auto_now_add=True)
	updated_at=models.DateTimeField(auto_now=True)
	def __str__(self):
		return self.sales_date

class DummyTable(models.Model):
	itemname = models.CharField(max_length=100,)
	itemcode = models.CharField(max_length=100,)
	pack_size = models.CharField(max_length=100,)
	def __str__(self):
		return self.itemname
