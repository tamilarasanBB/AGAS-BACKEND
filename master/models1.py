

class MachineName(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	machine_name = models.CharField(max_length=100,)
	description = models.TextField()


class ClinicalDepartment(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    clinical_department = models.CharField(max_length=100,)
    description = models.TextField(blank=True, null=True,)
    qr_code_images = models.ImageField(upload_to=department_qr_upload_path, blank=True, null=True)
    floor = models.ForeignKey('master.FloorMasterLive', on_delete=models.SET_NULL, null=True, blank=True)
    room_no = models.ForeignKey('master.RoomMasterLive', on_delete=models.SET_NULL, null=True, blank=True)
    wing = models.ForeignKey('master.WingMasterLive', on_delete=models.SET_NULL, null=True, blank=True)

    location = models.CharField(max_length=255, blank=True, null=True)
    landmark = models.CharField(max_length=255, blank=True, null=True)



class HospitalMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	hospital_name = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

	class Meta:
		abstract = True


class CoPayMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	co_pay = models.FloatField()
	description = models.TextField()
	remark = models.TextField(blank=True, null=True,)


class BillingGroup(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	billing_group_id = models.CharField(max_length=50,unique=False ,)
	billing_group = models.CharField(max_length=100,)


class OTMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ot_name = models.CharField(max_length=50,)
	description = models.TextField()
 
 
class ServiceDepartment(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	service_department = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)
	isactive = models.BooleanField(default=True, )


class ServiceSubDepartment(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	service_sub_department = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)



class RoomNumberMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	room_no = models.IntegerField(unique=False ,)
	description = models.TextField(blank=True, null=True,)



class WingMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	wing_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)


class TariffMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	tariff_name = models.CharField(max_length=255,unique=False ,)
	description = models.TextField(blank=True, null=True,)
 
class GroupMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	group_id = models.IntegerField(primary_key=False ,)
	group_name = models.CharField(max_length=200,)
 
class Designation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	designation = models.CharField(max_length=200,)
	description = models.TextField(blank=True, null=True,)


class DietTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	diet_type = models.CharField(max_length=100,)
	description = models.TextField()


class TitleMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	initial = models.CharField(max_length=50,)
	description = models.TextField(blank=True, null=True,)

class CountryMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	country = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

class DepartmentMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    department_name = models.CharField(max_length=100,unique=False ,)
    description = models.TextField(blank=True, null=True,)

class PaymentMode(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	payment_mode = models.CharField(max_length=100,)
	description = models.CharField(max_length=200,blank=True, null=True ,)

class InventoryItemMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	name = models.CharField(max_length=100,)
	desc = models.CharField(max_length=100,blank=True, null=True ,)

class InventoryItemMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	name = models.CharField(max_length=100,)
	desc = models.CharField(max_length=100,blank=True, null=True ,)


class BedCharge(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ward_type = models.CharField(max_length=100,)
	ward_cat = models.CharField(max_length=100,)
	bed_no = models.CharField(max_length=100,)
	bed_charge = models.CharField(max_length=100,)



class ScheduleMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	schedule_name = models.CharField(max_length=100,)
	description = models.TextField()



class MaritalStatusMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	marital_status = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class ReferredByMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	staff_name = models.CharField(max_length=100,)
	description = models.CharField(max_length=500,)


class RelationMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	relation_name = models.CharField(max_length=200,)
	description = models.TextField(blank=True, null=True,)
 
class VisitTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	visit_type = models.CharField(max_length=100,unique=False ,)
	description = models.TextField()

class ServiceCategory(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	service_category = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class ServiceSubCategory(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	service_sub_category = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class PermanentAccessMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	name = models.CharField(max_length=100,)
	description = models.TextField()

class AccessSite(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	access_site = models.CharField(max_length=100,)
	description = models.TextField()

class DialysisStatusMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialysis_status = models.CharField(max_length=100,)
	description = models.TextField()

class ClosingAttendent(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	closing_attendent = models.CharField(max_length=100,)
	description = models.TextField()

class CompletionStatusMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	completion_status = models.CharField(max_length=100,)
	description = models.TextField()
 
class DialysisShiftMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialysis_shift1 = models.CharField(max_length=50,)
	description = models.TextField()
 
 
class DialyzerRatingMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialyzer_rating = models.CharField(max_length=60,)
	description = models.TextField()


class BruitThrill(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bruit_thrill = models.CharField(max_length=100,)
	description = models.TextField()


class DialysisAccessMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialysis_access = models.CharField(max_length=100,)
	description = models.TextField()


class DialysisDuration(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	duration = models.CharField(max_length=50,)
	description = models.TextField()


class PrimaryDialysisTheropist(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	pri_dial_therop = models.CharField(max_length=100,)
	description = models.TextField()

class SecondryDialysisTheropist(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	sec_dial_therop = models.CharField(max_length=100,)
	description = models.TextField()
 
class AssetType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	asset_type = models.CharField(max_length=100,)
	description = models.TextField()

class IsoUf(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	iso_uf = models.CharField(max_length=60,)
	description = models.TextField()

class DialysateType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialysis_type = models.CharField(max_length=100,)
	description = models.TextField()

class NeedleType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	needle_type = models.CharField(max_length=100,)
	description = models.TextField()

class Dialyzer(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialyzer = models.CharField(max_length=100,)
	description = models.TextField()

class Rating(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	rating = models.CharField(max_length=100,)
	description = models.TextField()

class Anticoagulation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	anticoagulation_name = models.CharField(max_length=100,)
	description = models.TextField()
class HeparinType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	heparine_name = models.CharField(max_length=100,)
	description = models.TextField()


class PreEquipPreparationMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	name = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class FrequencyMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	frequency_name = models.CharField(max_length=50,)
	description = models.TextField(blank=True, null=True,)

class DialysisDayMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialysis_day1 = models.CharField(max_length=50,)
	description = models.TextField()
 
class WeeklyFrequency(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	weekly_frequency = models.CharField(max_length=50,)
	description = models.TextField()

class DialysisMembraneMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	dialysis_membrance = models.CharField(max_length=50,)
	description = models.TextField()

class WardName(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ward_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

class NursingStationCounter(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	counter_name = models.CharField(max_length=100,unique=False ,)
	inactive = models.BooleanField()
	description = models.TextField(blank=True, null=True,)

class FloorMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing_name')
	floor_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

class BillingGroupTariffLink(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	tariff = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff')
	billing_group_name = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_billing_group_name')
	inactive = models.BooleanField()

class BranchMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	group_id = models.ForeignKey('master.GroupMasterLive', on_delete=models.CASCADE, related_name='%(class)s_group_id')
	branch_id = models.IntegerField(primary_key=False ,)
	branch_name = models.CharField(max_length=200,)
	branch_type = models.CharField(max_length=200,choices=[('HOSPITAL', 'Hospital'), ('CLINIC', 'Clinic'), ('PHARMACY', 'Pharmacy'), ('LAB', 'Lab')],)

class CannulationNurse(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	nurse_name = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')

class CompanySetting(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	name = models.CharField(max_length=100,)
	email_id = models.EmailField()
	phone_no = models.PositiveBigIntegerField()
	doctor_sign = models.CharField(max_length=3,choices=[('Yes', 'Yes'), ('No', 'No')],default="No", )
	head_office_location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_head_office_location')

class LocationLogoMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_location')
	header_logo = models.ImageField(upload_to="logos/header/", blank=True, null=True,)
	footer_logo = models.ImageField(upload_to="logos/footer/", blank=True, null=True,)
	report_logo = models.ImageField(upload_to="logos/report/", blank=True, null=True,)
	location_logo = models.ImageField(upload_to="logos/location/", blank=True, null=True,)

class TPAMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	tpa_name = models.CharField(max_length=100,blank=True, null=True ,)
	description = models.CharField(max_length=100,)
	comment = models.TextField(blank=True, null=True,)
	con_person_name = models.CharField(max_length=100,blank=True, null=True ,)
	email_id = models.EmailField(blank=True, null=True,)
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')

class StateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	country = models.ForeignKey('master.CountryMasterLive', on_delete=models.CASCADE, related_name='%(class)s_country')
	state = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)


class ServiceMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True ,)
	service_name = models.CharField(max_length=100,blank=True, null=True ,)
	service_category = models.ForeignKey('master.ServiceCategoryLive', on_delete=models.CASCADE, related_name='%(class)s_service_category',blank=True, null=True)
	service_sub_category = models.ForeignKey('master.ServiceSubCategoryLive', on_delete=models.CASCADE, related_name='%(class)s_service_sub_category',blank=True, null=True)
	service_department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_service_department',blank=True, null=True)
	service_sub_department = models.ForeignKey('master.ServiceSubDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_service_sub_department',blank=True, null=True)
	service_title = models.CharField(max_length=100,)
	service_short_name = models.CharField(max_length=100,)
	unit = models.IntegerField(blank=True, null=True ,)
	consent = models.BooleanField(blank=True, null=True ,)
	consent_name = models.CharField(max_length=100,blank=True, null=True ,)
	ipd = models.BooleanField()
	nursing_charges = models.BooleanField()
	opd = models.BooleanField()
	preventing_health_check_up = models.BooleanField()
	discount = models.BooleanField()
	outsource = models.BooleanField()
	emergency = models.BooleanField()
	emergency_percentage = models.FloatField(blank=True, null=True,)
	tally_ledger = models.BooleanField()
	inactive = models.BooleanField()
	due_not_allowed = models.BooleanField()
	is_procedure = models.BooleanField()
	editable_serv_charge = models.BooleanField()
	service_type = models.CharField(max_length=100,choices=[('ipd_package', 'Ipd_package'), ('opd_package', 'Opd_package'), ('Profile', 'Profile'), ('service', 'Service')],blank=True, null=True )
	card_discount_per = models.FloatField(blank=True, null=True,)
	billing_group_service_code = models.CharField(max_length=100,blank=True, null=True ,)
	charges = models.FloatField(blank=True, null=True,default="0.0", )


class RoomMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing_name')
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
	room_number = models.CharField(max_length=40,)
	description = models.TextField(blank=True, null=True,)



class DoctorTable(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    doctor_name = models.CharField(max_length=100,)
    # doctor_belongs_to = models.ForeignKey('master.BranchMasterLive', on_delete=models.CASCADE, related_name='%(class)s_doctor_belongs_to')
    doctor_belongs_to = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='%(class)s_doctor_belongs_to',null=True, blank=True)
    doctor_email_address = models.EmailField()
    doctor_phone_no = models.PositiveIntegerField(blank=True,null=True)
    doctor_profile_image = models.ImageField(upload_to="images/", blank=True, null=True,)
    doctor_sign_image = models.ImageField(upload_to="images/", blank=True, null=True,)
    doctor_appointment = models.DateField(blank=True, null=True,)
    doctor_address = models.TextField(blank=True, null=True,)
    doctor_location = models.TextField(blank=True, null=True,)
    doctor_date_of_birth = models.DateField(blank=True, null=True,)
    cleanical_department = models.ForeignKey('master.ClinicalDepartmentLive',on_delete=models.SET_NULL, related_name='%(class)s_doctor_department',blank=True, null=True)
    doctor_department = models.CharField(max_length=100,null=True,blank=True)
    doctor_fee = models.FloatField(blank=True, null=True,default="0.0", )
    doctor_registration_no = models.CharField(max_length=200,blank=True, null=True ,)
    registration_expire_date = models.DateField(blank=True, null=True,)
    doctor_register_by = models.CharField(max_length=200,blank=True, null=True ,)
    location = models.ForeignKey('master.LocationMasterLive', on_delete=models.SET_NULL,blank=True,null=True, related_name='%(class)s_location')
    doctor_online_fee = models.FloatField(blank=True, null=True,default="0.0", )
    experience = models.CharField(max_length=100,null=True,blank=True)
    language = models.CharField(max_length=100,null=True,blank=True)
    doctor_qualification = models.TextField(blank=True, null=True,)
    doctor_about = models.TextField(blank=True, null=True,)


class ReportSetting(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	company_name = models.ForeignKey('master.CompanySettingLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_company_name')
	report_id = models.CharField(max_length=100,blank=True, null=True ,)
	doctor_sign = models.CharField(max_length=3,choices=[('Yes', 'Yes'), ('No', 'No')],default="No", )
	old_report_doctor_sign = models.CharField(max_length=3,blank=True, null=True ,choices=[('Yes', 'Yes'), ('No', 'No')],default="Yes", )
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, related_name='%(class)s_location')


class DistrictMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	state = models.ForeignKey('master.StateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_state')
	district = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)

class OpdPackageMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	package_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_package_name')
	package_amount = models.FloatField(blank=True, null=True,)
	service_department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_department')
	service_sub_department = models.ForeignKey('master.ServiceSubDepartmentLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_sub_department')
	description = models.TextField(blank=True, null=True,)

class OpdPackageService(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	package_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_package_name')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_name')
	service_department = models.CharField(max_length=50,blank=True, null=True)
	service_sub_department = models.CharField(max_length=50,blank=True, null=True)
	description = models.TextField(blank=True, null=True,)

class ProfileMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	profile_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_profile_name')
	profile_amount = models.FloatField(blank=True, null=True,)
	description = models.TextField(blank=True, null=True,)


class RadiologyTemplateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service')
	content = models.TextField()

class ServiceTest(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	test_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_test_name')
	infant_range = models.CharField(max_length=100,blank=True, null=True ,)
	chield_range = models.CharField(max_length=100,blank=True, null=True ,)
	male_range = models.CharField(max_length=100,blank=True, null=True ,)
	female_range = models.CharField(max_length=100,blank=True, null=True ,)
	units = models.CharField(max_length=100,)
	methodology = models.CharField(max_length=100,)


class AdmissionWardType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
	room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
	ward_type = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

class DoctorScheduleTable(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	select_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_select_doctor01')
	doctor_schedule_date = models.DateField(null=True,blank=True)
	doctor_schedule_start_time = models.TimeField()
	doctor_schedule_end_time = models.TimeField()
	average_consulting_time = models.TimeField()
 
class CityMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	district = models.ForeignKey('master.DistrictMasterLive', on_delete=models.CASCADE, related_name='%(class)s_district')
	city = models.CharField(max_length=500,)
	description = models.TextField(blank=True, null=True,)
 
class OpdPackageServiceMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	package_id = models.CharField(max_length=100,)
	package_name = models.ForeignKey('master.OpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package_name')
	total_services = models.IntegerField()
	before_total_amt = models.FloatField()
	total_discount = models.FloatField()
	after_total_amt = models.FloatField()


class OpdPackageServiceTemp_temp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	package_id = models.CharField(max_length=100,)
	package_name = models.ForeignKey('master.OpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package_name')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	quantity = models.IntegerField()
	discount = models.FloatField()
	rate = models.FloatField()
	net_amount = models.FloatField()
 
class LabTemplateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	profile_name = models.ForeignKey('master.ProfileMasterLive', on_delete=models.CASCADE, related_name='%(class)s_profile_name')
	content = models.TextField()
 

class ProfileService(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	profile_id = models.CharField(max_length=100,)
	profile_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_profile_name')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	infant_range = models.CharField(max_length=100,blank=True, null=True ,)
	child_range = models.CharField(max_length=100,blank=True, null=True ,)
	male_range = models.CharField(max_length=100,blank=True, null=True ,)
	female_range = models.CharField(max_length=100,blank=True, null=True ,)
	units = models.CharField(max_length=100,blank=True, null=True ,)
	outsource = models.BooleanField(default=False, )


class ProfileService(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	profile_id = models.CharField(max_length=100,)
	profile_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_profile_name')
	service_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_name')
	infant_range = models.CharField(max_length=100,blank=True, null=True ,)
	child_range = models.CharField(max_length=100,blank=True, null=True ,)
	male_range = models.CharField(max_length=100,blank=True, null=True ,)
	female_range = models.CharField(max_length=100,blank=True, null=True ,)
	units = models.CharField(max_length=100,blank=True, null=True ,)
	outsource = models.BooleanField(default=False, )

class AdmissionWardCate(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
	room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_ward_type')
	category_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

class CorporateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	corporate_id = models.IntegerField()
	corporate_name = models.CharField(max_length=255,unique=False ,)
	valid_upto = models.DateField()
	email_id = models.EmailField()
	remark = models.CharField(max_length=200,blank=True, null=True ,)
	cash_credit = models.CharField(max_length=30,blank=True, null=True ,choices=[('Cash', 'Cash'), ('Credit', 'Credit')],)
	inactive = models.BooleanField()
	office_location_name = models.CharField(max_length=200,)
	auth_person = models.CharField(max_length=200,)
	designation = models.ForeignKey('master.DesignationLive', on_delete=models.CASCADE, related_name='%(class)s_designation')
	address = models.TextField()
	city = models.ForeignKey('master.CityMasterLive', on_delete=models.CASCADE, related_name='%(class)s_city')
	pin_code = models.IntegerField()
	fax = models.CharField(max_length=100,blank=True, null=True ,)
 

class BedMaster(models.Model):
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    wing_name = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing_name')
    floor_name = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor_name')
    room_number = models.ForeignKey('master.RoomMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_number')
    bed_no = models.CharField(max_length=30,)
    ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_ward_type')
    ward_category = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, related_name='%(class)s_ward_category')
    bed_location = models.CharField(max_length=100,choices=[('WINDOWS SIDE', 'Windows side'), ('CENTER', 'Center'), ('LEFT SIDE', 'Left side'), ('RIGHT SIDE', 'Right side')],)
    status = models.CharField(max_length=100,choices=[('Active', 'Active'), ('Inactive', 'Inactive'), ('occupied', 'Occupied'), ('un_occupied', 'Un_occupied')],default="Active",null=True,blank=True)
    description = models.TextField(blank=True, null=True,)

class IpdPackageMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	package_name = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_package_name')
	department = models.ForeignKey('master.ServiceDepartmentLive', on_delete=models.CASCADE, related_name='%(class)s_department')
	req_ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_type')
	req_ward_cate = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_req_ward_cate')
	package_amount = models.FloatField(default="0.0", )
	duration = models.IntegerField()
	status = models.CharField(max_length=50,choices=[('active', 'Active'), ('inactive', 'Inactive')],)
	description = models.TextField(blank=True, null=True,)

class ProfileChargeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	tariff_id = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_id')
	profile_id = models.ForeignKey('master.ProfileMasterLive', on_delete=models.CASCADE, related_name='%(class)s_profile_id')
	profile_charge = models.CharField(max_length=50,)
	applicable_date = models.DateField()
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_type')
	ward_category = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_category')
	service_category = models.ForeignKey('master.ServiceCategoryLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_category')
	service_sub_category = models.ForeignKey('master.ServiceSubCategoryLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_service_sub_category')
	desc = models.CharField(max_length=100,blank=True, null=True ,)
	ipd_opd = models.CharField(max_length=100,blank=True, null=True ,)
	inactive = models.BooleanField(blank=True, null=True,default=False, )

class RoomDefination(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, related_name='%(class)s_ward_type')
	ward_name = models.ForeignKey('master.WardNameLive', on_delete=models.CASCADE, related_name='%(class)s_ward_name')
	ward_cate = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, related_name='%(class)s_ward_cate')
	wing = models.ForeignKey('master.WingMasterLive', on_delete=models.CASCADE, related_name='%(class)s_wing')
	floor = models.ForeignKey('master.FloorMasterLive', on_delete=models.CASCADE, related_name='%(class)s_floor')
	department = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_department')
	nursing_counter = models.ForeignKey('master.NursingStationCounterLive', on_delete=models.CASCADE, related_name='%(class)s_nursing_counter')
	room_no = models.ForeignKey('master.RoomNumberMasterLive', on_delete=models.CASCADE, related_name='%(class)s_room_no')
	gender = models.ForeignKey('master.GenderMasterLive', on_delete=models.CASCADE, related_name='%(class)s_gender')
	bed_charge_not_applicable = models.BooleanField()
	inactive = models.BooleanField()

class ServiceChargeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE,blank=True, null=True)
	tariff_name = models.ForeignKey('master.TariffMasterLive', on_delete=models.CASCADE, related_name='%(class)s_tariff_name',blank=True, null=True)
	service_service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service_service',blank=True, null=True)
	service_charge = models.FloatField(default="0", )
	applicable_date = models.DateField()
	ward_type = models.ForeignKey('master.AdmissionWardTypeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_type')
	ward_category = models.ForeignKey('master.AdmissionWardCateLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_ward_category')
	desc = models.CharField(max_length=100,blank=True, null=True ,)
	ipd_opd = models.CharField(max_length=100,blank=True, null=True ,choices=[('IPD', 'Ipd'), ('OPD', 'Opd')],)
	inactive = models.BooleanField(blank=True, null=True,default=False, )
	location = models.ForeignKey('master.LocationMasterLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_location')



class BillingGroupCorporateMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	corporate_name = models.ForeignKey('master.CorporateMasterLive', on_delete=models.CASCADE, related_name='%(class)s_corporate_name')
	biiling_group = models.ForeignKey('master.BillingGroupLive', on_delete=models.CASCADE, related_name='%(class)s_biiling_group')
	inactive = models.BooleanField()

class IpdPackageMain(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package')
	duration = models.IntegerField()
	status = models.CharField(max_length=50,)
	refernce_id = models.CharField(max_length=50,)

class IpdPackageSub(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ipd_package_main = models.ForeignKey('master.IpdPackageMainLive', on_delete=models.CASCADE, related_name='%(class)s_ipd_package_main')
	package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package')
	service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service')
	medicine = models.ForeignKey('master.InventoryItemMasterLive', on_delete=models.CASCADE, blank=True, null=True, related_name='%(class)s_medicine')
	bed_charge = models.ForeignKey('master.BedChargeLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_bed_charge')
	qty = models.IntegerField()
	discount = models.FloatField(default="0.0", )
	rate = models.FloatField(default="0.0", )
	net_amount = models.FloatField(default="0.0", )

class IpdPackageTemp(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	package = models.ForeignKey('master.IpdPackageMasterLive', on_delete=models.CASCADE, related_name='%(class)s_package')
	service = models.ForeignKey('master.ServiceMasterLive', on_delete=models.CASCADE, related_name='%(class)s_service')
	qty = models.IntegerField()
	discount = models.FloatField(default="0.0", )
	rate = models.FloatField(default="0.0", )
	net_amount = models.FloatField(default="0.0", )


class HolidayMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	holiday_id = models.IntegerField(blank=True, null=True,)
	holiday_type = models.CharField(max_length=200,)
	holiday_date = models.DateField()
	description = models.TextField(blank=True, null=True,)

class WardType(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	ward_type = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class ShiftMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	shift_name = models.CharField(max_length=100,)
	description = models.TextField()

class DiagnosisMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	diagnosis_id = models.IntegerField(unique=False ,)
	diagnosis_name = models.CharField(max_length=200,unique=False ,)
	icd_10_code = models.CharField(max_length=50,)
	icd_11_code = models.CharField(max_length=50,)

class BedLocation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	location_name = models.CharField(max_length=100,unique=False ,)
	description = models.TextField(blank=True, null=True,)

class ProlongedBleedingAtPuncturedSites(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	prolonged = models.CharField(max_length=60,)
	description = models.TextField()

class BankMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	bank_id = models.IntegerField()
	bank_name = models.CharField(max_length=100,)

class MostCommonDocumentTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	document_type = models.CharField(max_length=200,)
	description = models.TextField(blank=True, null=True,)

class VolumeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	volume = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class InsDocument(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	doc_name = models.CharField(max_length=100,)
	description = models.CharField(max_length=100,)

class PatientTypeMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	patient_type = models.CharField(max_length=100,)
	description = models.TextField()

class SampleMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	sample_name = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class WardCategory(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	category = models.CharField(max_length=100,)
	description = models.TextField(blank=True, null=True,)

class TemporaryAccessMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	name = models.CharField(max_length=100,)
	description = models.TextField()

class PostEquipPreparationMaster(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	post_equip_name = models.CharField(max_length=100,)
	description = models.CharField(max_length=100,blank=True, null=True ,)

class PostEquipPreparation(models.Model):
	code = models.CharField(max_length=50)
	branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
	uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_uhid')
	visit_id = models.ForeignKey('registration.PatientVisitMainsLive', on_delete=models.CASCADE, blank=True, null=True,related_name='%(class)s_visit_id')
	post_preparation = models.ManyToManyField('master.PostEquipPreparationMasterLive', related_name='%(class)s_post_preparation')

class DialysisDishchargeMedicine(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    main_id=models.ForeignKey(PostDialysisDischargeSheetLive,on_delete=models.CASCADE)
    med_name=models.CharField(max_length=100,null=True,blank=True)
    dosage=models.CharField(max_length=100,null=True,blank=True)

class DialysisPrescription(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    main_id=models.ForeignKey(PostDialysisDischargeSheetLive,on_delete=models.CASCADE)
    namw1=models.CharField(max_length=100)
    name2=models.CharField(max_length=100)

class PostDialysisDishchargeMedicine(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    main_id=models.ForeignKey(PostDialysisDischargeSheetLive,on_delete=models.CASCADE)
    post_med_name=models.ForeignKey('master.InventoryItemMasterLive',on_delete=models.CASCADE,null=True,blank=True)
    outs_ource_med_name=models.CharField(max_length=100,null=True,blank=True)
    
class DoctorScheduleTimeTable(models.Model):
    DAY_CHOICES = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]

    CONSULTATION_TYPE_CHOICES = [
        ('Online', 'Online'),
        ('In-Person', 'In-Person'),
        ('Both', 'Both Online & In-Person'),
    ]
    code = models.CharField(max_length=50)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE,null=True,blank=True)
    select_doctor = models.ForeignKey('master.DoctorTableLive', on_delete=models.CASCADE, related_name='%(class)s_select_doctor')
    doctor_schedule_day = models.CharField(max_length=10, choices=DAY_CHOICES)
    doctor_schedule_date = models.DateField(null=True,blank=True)
    doctor_schedule_start_time = models.TimeField()
    doctor_schedule_end_time = models.TimeField()
    average_consulting_time = models.TimeField()
    consultation_type = models.CharField(max_length=20, choices=CONSULTATION_TYPE_CHOICES)


class DoctorSlotTable(models.Model):
    doctor = models.ForeignKey('DoctorScheduleTimeTableLive', on_delete=models.CASCADE, related_name='slots')
    slot_start_time = models.TimeField()
    slot_end_time = models.TimeField()
    token_number = models.PositiveIntegerField()  # Token like 1, 2, 3...
    is_booked = models.BooleanField(default=False)
    is_break = models.BooleanField(default=False)  # optional, if used for break slot identification
    include_break_time = models.BooleanField(default=False)
    break_start_time = models.TimeField(blank=True, null=True)
    break_end_time = models.TimeField(blank=True, null=True)
    
    
    

class DialysisDishchargeMedicine(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    main_id=models.ForeignKey(PostDialysisDischargeSheetLive,on_delete=models.CASCADE)
    med_name=models.CharField(max_length=100,null=True,blank=True)
    dosage=models.CharField(max_length=100,null=True,blank=True)

class DialysisPrescription(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    main_id=models.ForeignKey(PostDialysisDischargeSheetLive,on_delete=models.CASCADE)
    namw1=models.CharField(max_length=100)
    name2=models.CharField(max_length=100)

class PostDialysisDishchargeMedicine(models.Model):
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    main_id=models.ForeignKey(PostDialysisDischargeSheetLive,on_delete=models.CASCADE)
    post_med_name=models.ForeignKey('master.InventoryItemMasterLive',on_delete=models.CASCADE,null=True,blank=True)
    outs_ource_med_name=models.CharField(max_length=100,null=True,blank=True)
    

class BasicInfo(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE)
    age = models.IntegerField()
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2)
    height_cm = models.DecimalField(max_digits=5, decimal_places=2)
    bmi = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    bp_systolic = models.IntegerField()
    bp_diastolic = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

class ReproductiveHistory(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE)
    gravida = models.IntegerField()
    para = models.IntegerField()
    abortions = models.IntegerField()
    live_births = models.IntegerField()
    pregnancy_status = models.CharField(max_length=50, choices=[('Pregnant', 'Pregnant'), ('Not Pregnant', 'Not Pregnant'),('Postpartum','Postpartum')])
    last_menstrual_period = models.DateField(null=True, blank=True)
    menstrual_cycle_regular = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)


class MedicalHistory(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', on_delete=models.CASCADE)
    chronic_conditions = models.CharField(max_length=50,choices=[
    ('Diabetes', 'Diabetes'),
    ('Hypertension', 'Hypertension'),
    ('Epilepsy', 'Epilepsy'),('Asthma','Asthma'),('Thyroid Disorder','Thyroid Disorder'),('Heart Disease','Heart Disease'),('Kidney Disease','Kidney Disease'),('Mental Health Condition','Mental Health Condition')
], blank=True, null=True)
    allergies = models.TextField(blank=True)
    prior_pregnancy_complications = models.CharField(max_length=50,choices=[('Gestational Diabetes', 'Gestational Diabetes'),
    ('Preeclampsia', 'Preeclampsia'),('Postpartum Hemorrhage','Postpartum Hemorrhage'),('Eclampsia','Eclampsia'),('Placenta Previa','Placenta Previa'),('Preterm Labor','Preterm Labor')
    ], blank=True, null=True)
    current_medications = models.TextField(blank=True)
    prenatal_supplements = models.TextField(blank=True)
    immunizations = models.CharField(max_length=50,choices=[('Tetanus', 'Tetanus'),
    ('Influenza', 'Influenza'),('Covid19','Covid19'),('Hepatitis B','Hepatitis B'),('Rubella','Rubella')], blank=True, null=True)
    symptoms = models.ManyToManyField('Symptom')
    created_at = models.DateTimeField(auto_now_add=True)

class Lifestyle(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', related_name='EstimateBillSub_created_by',on_delete=models.CASCADE)
    contraception_history = models.CharField(max_length=50,choices=[('Oral Contraceptives', 'Oral Contraceptives'),
    ('IUD', 'IUD'),
    ('Implant', 'Implant'),('Injection','Injection'),('Barrier Methods','Barrier Methods'),('Natural Methods','Natural Methods'),('Sterilization','Sterilization'),('None','None')], blank=True, null=True)
    physical_activity_minutes_per_week = models.IntegerField(blank=True, null=True)
    breast_self_exam_frequency = models.CharField(max_length=50, choices=[('Monthly', 'Monthly'),
    ('Occasionally', 'Occasionally'),
    ('Rarely', 'Rarely'),('Never','Never')], blank=True)
    nutrition_habits = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class SocialFactors(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive', related_name='patient_created_by',on_delete=models.CASCADE)
    insurance_status = models.CharField(max_length=50, choices=[('Insured', 'Insured'),
    ('Uninsured', 'Uninsured'),('Government Coverage','Government Coverage'),('Unknown','Unknown')], blank=True)
    employment_status = models.CharField(max_length=50, choices=[('Employed', 'Employed'),
    ('Unemployed', 'Unemployed'),('Student', 'Student'),('Retired','Retired'),('Other','Other')], blank=True)
    education_level = models.CharField(max_length=50, choices=[('None', 'None'),
    ('Primary Education', 'Primary Education'),
    ('Secondary Education', 'Secondary Education'),
    ('Vocational Training', 'Vocational Training'),('University', 'University'),('Postgraduate','Postgraduate')], blank=True)
    distance_to_clinic_km = models.DecimalField(max_digits=5, decimal_places=2)
    menopause_status = models.CharField(max_length=50, choices=[('Pre-menopause', 'Pre-menopause'),('Perimenopause', 'Perimenopause'),
    ('Post-menopause', 'Post-menopause'),('Unknown', 'Unknown')], default='Unknown')
    created_at = models.DateTimeField(auto_now_add=True)

class WomenHealthScreening(models.Model):
    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive',related_name='patient_one_created_by', on_delete=models.CASCADE)
    screening_date = models.DateField(auto_now_add=True)
    basic_info = models.OneToOneField(BasicInfo, on_delete=models.CASCADE)
    reproductive_history = models.OneToOneField(ReproductiveHistory, on_delete=models.CASCADE)
    medical_history = models.OneToOneField(MedicalHistory, on_delete=models.CASCADE)
    lifestyle = models.OneToOneField(Lifestyle, on_delete=models.CASCADE)
    social_factors = models.OneToOneField(SocialFactors, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)


class Symptom(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)


class ScreeningSymptom(models.Model):
    screening = models.ForeignKey(MedicalHistory, on_delete=models.CASCADE, related_name='screening_symptoms')
    symptom = models.ForeignKey(Symptom, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class ANCVisit(models.Model):
    RISK_STATUS_CHOICES = [
        ('Normal', 'Normal'),
        ('High Risk', 'High Risk'),
        ('Critical', 'Critical'),
    ]

    patient = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive',related_name='anvc_visit', on_delete=models.CASCADE)
    visit_number = models.IntegerField()
    visit_date = models.DateField()
    gestational_age_weeks = models.IntegerField()
    weight = models.DecimalField(max_digits=5, decimal_places=2)
    bp_systolic = models.IntegerField()
    bp_diastolic = models.IntegerField()
    fundal_height_cm = models.DecimalField(max_digits=5, decimal_places=2)
    fetal_heart_rate_bpm = models.IntegerField()
    ultrasound_performed = models.BooleanField(default=False)

    # Flags
    danger_signs = models.ManyToManyField('DangerSign')
    lab_tests_ordered = models.ManyToManyField('LabTest')
    education_topics = models.ManyToManyField('EducationTopic')

    counseling_provided = models.TextField(blank=True)
    visit_findings = models.TextField(blank=True)
    special_instructions = models.TextField(blank=True)
    next_visit_date = models.DateField(null=True, blank=True)

    risk_status = models.CharField(max_length=20, choices=RISK_STATUS_CHOICES, default='Normal')
    created_at = models.DateTimeField(auto_now_add=True)

class DangerSign(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class LabTest(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class EducationTopic(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)


class PatientEducationContent(models.Model):
    patient_uhid = models.ForeignKey('registration.PatientsRegistrationsAllInOneLive',related_name='patienthistory', on_delete=models.CASCADE)
    content_type = models.CharField(max_length=50, choices=[
        ('Video', 'Video'),
        ('Brochure', 'Brochure'),
        ('Infographic', 'Infographic'),
        ('Article', 'Article'),
        ('Webinar', 'Webinar'),
    ])
    category = models.CharField(max_length=100,choices= [
        ('Prenatal Care', 'Prenatal Care'),
        ('Nutrition', 'Nutrition'),
        ('Mental Health', 'Mental Health'),
        ('Family Planning', 'Family Planning'),
        ('Breastfeeding', 'Breastfeeding'),
        ('Postnatal Care', 'Postnatal Care'),
    ]) 
    content_title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    
    delivery_method = models.CharField(max_length=50, choices=[
        ('SMS', 'SMS'),
        ('Email', 'Email'),
        ('WhatsApp', 'WhatsApp'),
        ('In Person', 'In Person'),
        ('Mobile App', 'Mobile App'),
    ])
    priority_level = models.CharField(max_length=10, choices=[
        ('English', 'English'),
        ('Swahili', 'Swahili'),
        ('Kikuyu', 'Kikuyu'),
        ('Luo', 'Luo'),
    ])
    
    gestational_age_weeks = models.PositiveIntegerField()
    language = models.CharField(max_length=50)
    
    created_at = models.DateTimeField(auto_now_add=True)
    delivered = models.BooleanField(default=False)

class EducationDeliveryLog(models.Model):
    education_content = models.ForeignKey(PatientEducationContent, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=[('Sent', 'Sent'), ('Failed', 'Failed'), ('Pending', 'Pending')])
    delivery_timestamp = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True)







