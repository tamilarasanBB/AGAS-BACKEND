from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin


@admin.register(MachineNameLive)
class MachineNameLiveAdmin(admin.ModelAdmin):
    list_display = ["machine_name", "description"]


@admin.register(MachineNameTemp)
class MachineNameTempAdmin(admin.ModelAdmin):
    list_display = ["machine_name", "description"]


@admin.register(ClinicalDepartmentLive)
class ClinicalDepartmentLiveAdmin(admin.ModelAdmin):
    list_display = ["clinical_department", "description"]


@admin.register(ClinicalDepartmentTemp)
class ClinicalDepartmentTempAdmin(admin.ModelAdmin):
    list_display = ["clinical_department", "description"]


@admin.register(HospitalMasterLive)
class HospitalMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["hospital_name", "description"]


@admin.register(HospitalMasterTemp)
class HospitalMasterTempAdmin(admin.ModelAdmin):
    list_display = ["hospital_name", "description"]


@admin.register(CoPayMasterLive)
class CoPayMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["co_pay", "description", "remark"]


@admin.register(CoPayMasterTemp)
class CoPayMasterTempAdmin(admin.ModelAdmin):
    list_display = ["co_pay", "description", "remark"]


@admin.register(BillingGroupLive)
class BillingGroupLiveAdmin(admin.ModelAdmin):
    list_display = ["billing_group_id", "billing_group"]


@admin.register(BillingGroupAudit)
class BillingGroupLiveAdmin(admin.ModelAdmin):
    list_display = ["billing_group_id", "billing_group"]


@admin.register(BillingGroupTemp)
class BillingGroupTempAdmin(admin.ModelAdmin):
    list_display = ["billing_group_id", "billing_group"]


@admin.register(OTMasterLive)
class OTMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["ot_name", "description"]


@admin.register(OTMasterTemp)
class OTMasterTempAdmin(admin.ModelAdmin):
    list_display = ["ot_name", "description"]


@admin.register(ServiceDepartmentLive)
class ServiceDepartmentLiveAdmin(ImportExportModelAdmin):
    list_display = ["service_department", "description"]


@admin.register(ServiceDepartmentTemp)
class ServiceDepartmentTempAdmin(admin.ModelAdmin):
    list_display = ["service_department", "description"]


@admin.register(ServiceSubDepartmentLive)
class ServiceSubDepartmentLiveAdmin(ImportExportModelAdmin):
    list_display = ["service_sub_department", "description"]


@admin.register(ServiceSubDepartmentTemp)
class ServiceSubDepartmentTempAdmin(admin.ModelAdmin):
    list_display = ["service_sub_department", "description"]


@admin.register(RoomNumberMasterLive)
class RoomNumberMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["room_no", "description"]


@admin.register(RoomNumberMasterTemp)
class RoomNumberMasterTempAdmin(admin.ModelAdmin):
    list_display = ["room_no", "description"]


@admin.register(WingMasterLive)
class WingMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["wing_name", "description"]


@admin.register(WingMasterTemp)
class WingMasterTempAdmin(admin.ModelAdmin):
    list_display = ["wing_name", "description"]


@admin.register(TariffMasterLive)
class TariffMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["tariff_name", "description"]


@admin.register(TariffMasterTemp)
class TariffMasterTempAdmin(admin.ModelAdmin):
    list_display = ["tariff_name", "description"]


@admin.register(GenderMasterLive)
class GenderMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["gender", "description"]


@admin.register(GenderMasterTemp)
class GenderMasterTempAdmin(admin.ModelAdmin):
    list_display = ["gender", "description"]


@admin.register(BloodMasterLive)
class BloodMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["blood_group_id", "blood_group", "blood_group_description"]


@admin.register(BloodMasterTemp)
class BloodMasterTempAdmin(admin.ModelAdmin):
    list_display = ["blood_group_id", "blood_group", "blood_group_description"]


@admin.register(GroupMasterLive)
class GroupMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["group_id", "group_name"]


@admin.register(GroupMasterTemp)
class GroupMasterTempAdmin(admin.ModelAdmin):
    list_display = ["group_id", "group_name"]


@admin.register(LocationMasterLive)
class LocationMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["location_name", "description"]


@admin.register(LocationMasterTemp)
class LocationMasterTempAdmin(admin.ModelAdmin):
    list_display = ["location_name", "description"]


@admin.register(DesignationLive)
class DesignationLiveAdmin(admin.ModelAdmin):
    list_display = ["designation", "description"]


@admin.register(DesignationTemp)
class DesignationTempAdmin(admin.ModelAdmin):
    list_display = ["designation", "description"]


@admin.register(DietTypeMasterLive)
class DietTypeMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["diet_type", "description"]


@admin.register(DietTypeMasterTemp)
class DietTypeMasterTempAdmin(admin.ModelAdmin):
    list_display = ["diet_type", "description"]


@admin.register(TitleMasterLive)
class TitleMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["initial", "description"]


@admin.register(TitleMasterTemp)
class TitleMasterTempAdmin(admin.ModelAdmin):
    list_display = ["initial", "description"]


@admin.register(CountryMasterLive)
class CountryMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["country", "description"]


@admin.register(CountryMasterTemp)
class CountryMasterTempAdmin(admin.ModelAdmin):
    list_display = ["country", "description"]


@admin.register(DepartmentMasterLive)
class DepartmentMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["department_name", "description"]


@admin.register(DepartmentMasterTemp)
class DepartmentMasterTempAdmin(admin.ModelAdmin):
    list_display = ["department_name", "description"]


@admin.register(PaymentModeLive)
class PaymentModeLiveAdmin(admin.ModelAdmin):
    list_display = ["payment_mode", "description"]


@admin.register(PaymentModeTemp)
class PaymentModeTempAdmin(admin.ModelAdmin):
    list_display = ["payment_mode", "description"]


@admin.register(InventoryItemMasterLive)
class InventoryItemMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["name", "desc"]


@admin.register(InventoryItemMasterTemp)
class InventoryItemMasterTempAdmin(admin.ModelAdmin):
    list_display = ["name", "desc"]


@admin.register(BedChargeLive)
class BedChargeLiveAdmin(admin.ModelAdmin):
    list_display = ["ward_type", "ward_cat", "bed_no", "bed_charge"]


@admin.register(BedChargeTemp)
class BedChargeTempAdmin(admin.ModelAdmin):
    list_display = ["ward_type", "ward_cat", "bed_no", "bed_charge"]


@admin.register(ScheduleMasterLive)
class ScheduleMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["schedule_name", "description"]


@admin.register(ScheduleMasterTemp)
class ScheduleMasterTempAdmin(admin.ModelAdmin):
    list_display = ["schedule_name", "description"]


@admin.register(MaritalStatusMasterLive)
class MaritalStatusMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["marital_status", "description"]


@admin.register(MaritalStatusMasterTemp)
class MaritalStatusMasterTempAdmin(admin.ModelAdmin):
    list_display = ["marital_status", "description"]


@admin.register(ReferredByMasterLive)
class ReferredByMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["staff_name", "description"]


@admin.register(ReferredByMasterTemp)
class ReferredByMasterTempAdmin(admin.ModelAdmin):
    list_display = ["staff_name", "description"]


@admin.register(RelationMasterLive)
class RelationMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["relation_name", "description"]


@admin.register(RelationMasterTemp)
class RelationMasterTempAdmin(admin.ModelAdmin):
    list_display = ["relation_name", "description"]


@admin.register(VisitTypeMasterLive)
class VisitTypeMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["visit_type", "description"]


@admin.register(VisitTypeMasterTemp)
class VisitTypeMasterTempAdmin(admin.ModelAdmin):
    list_display = ["visit_type", "description"]


@admin.register(ServiceCategoryLive)
class ServiceCategoryLiveAdmin(ImportExportModelAdmin):
    list_display = ["service_category", "description"]


@admin.register(ServiceCategoryTemp)
class ServiceCategoryTempAdmin(admin.ModelAdmin):
    list_display = ["service_category", "description"]


@admin.register(ServiceSubCategoryLive)
class ServiceSubCategoryLiveAdmin(ImportExportModelAdmin):
    list_display = ["service_sub_category", "description"]


@admin.register(ServiceSubCategoryTemp)
class ServiceSubCategoryTempAdmin(admin.ModelAdmin):
    list_display = ["service_sub_category", "description"]


@admin.register(PermanentAccessMasterLive)
class PermanentAccessMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]


@admin.register(PermanentAccessMasterTemp)
class PermanentAccessMasterTempAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]


@admin.register(AccessSiteLive)
class AccessSiteLiveAdmin(admin.ModelAdmin):
    list_display = ["access_site", "description"]


@admin.register(AccessSiteTemp)
class AccessSiteTempAdmin(admin.ModelAdmin):
    list_display = ["access_site", "description"]


@admin.register(DialysisStatusMasterLive)
class DialysisStatusMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["dialysis_status", "description"]


@admin.register(DialysisStatusMasterTemp)
class DialysisStatusMasterTempAdmin(admin.ModelAdmin):
    list_display = ["dialysis_status", "description"]


@admin.register(ClosingAttendentLive)
class ClosingAttendentLiveAdmin(admin.ModelAdmin):
    list_display = ["closing_attendent", "description"]


@admin.register(ClosingAttendentTemp)
class ClosingAttendentTempAdmin(admin.ModelAdmin):
    list_display = ["closing_attendent", "description"]


@admin.register(CompletionStatusMasterLive)
class CompletionStatusMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["completion_status", "description"]


@admin.register(CompletionStatusMasterTemp)
class CompletionStatusMasterTempAdmin(admin.ModelAdmin):
    list_display = ["completion_status", "description"]


@admin.register(DialysisShiftMasterLive)
class DialysisShiftMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["dialysis_shift1", "description"]


@admin.register(DialysisShiftMasterTemp)
class DialysisShiftMasterTempAdmin(admin.ModelAdmin):
    list_display = ["dialysis_shift1", "description"]


@admin.register(DialyzerRatingMasterLive)
class DialyzerRatingMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["dialyzer_rating", "description"]


@admin.register(DialyzerRatingMasterTemp)
class DialyzerRatingMasterTempAdmin(admin.ModelAdmin):
    list_display = ["dialyzer_rating", "description"]


@admin.register(BruitThrillLive)
class BruitThrillLiveAdmin(admin.ModelAdmin):
    list_display = ["bruit_thrill", "description"]


@admin.register(BruitThrillTemp)
class BruitThrillTempAdmin(admin.ModelAdmin):
    list_display = ["bruit_thrill", "description"]


@admin.register(DialysisAccessMasterLive)
class DialysisAccessMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["dialysis_access", "description"]


@admin.register(DialysisAccessMasterTemp)
class DialysisAccessMasterTempAdmin(admin.ModelAdmin):
    list_display = ["dialysis_access", "description"]


@admin.register(DialysisDurationLive)
class DialysisDurationLiveAdmin(admin.ModelAdmin):
    list_display = ["duration", "description"]


@admin.register(DialysisDurationTemp)
class DialysisDurationTempAdmin(admin.ModelAdmin):
    list_display = ["duration", "description"]


@admin.register(PrimaryDialysisTheropistLive)
class PrimaryDialysisTheropistLiveAdmin(admin.ModelAdmin):
    list_display = ["pri_dial_therop", "description"]


@admin.register(PrimaryDialysisTheropistTemp)
class PrimaryDialysisTheropistTempAdmin(admin.ModelAdmin):
    list_display = ["pri_dial_therop", "description"]


@admin.register(SecondryDialysisTheropistLive)
class SecondryDialysisTheropistLiveAdmin(admin.ModelAdmin):
    list_display = ["sec_dial_therop", "description"]


@admin.register(SecondryDialysisTheropistTemp)
class SecondryDialysisTheropistTempAdmin(admin.ModelAdmin):
    list_display = ["sec_dial_therop", "description"]


@admin.register(AssetTypeLive)
class AssetTypeLiveAdmin(admin.ModelAdmin):
    list_display = ["asset_type", "description"]


@admin.register(AssetTypeTemp)
class AssetTypeTempAdmin(admin.ModelAdmin):
    list_display = ["asset_type", "description"]


@admin.register(IsoUfLive)
class IsoUfLiveAdmin(admin.ModelAdmin):
    list_display = ["iso_uf", "description"]


@admin.register(IsoUfTemp)
class IsoUfTempAdmin(admin.ModelAdmin):
    list_display = ["iso_uf", "description"]


@admin.register(DialysateTypeLive)
class DialysateTypeLiveAdmin(admin.ModelAdmin):
    list_display = ["dialysis_type", "description"]


@admin.register(DialysateTypeTemp)
class DialysateTypeTempAdmin(admin.ModelAdmin):
    list_display = ["dialysis_type", "description"]


@admin.register(NeedleTypeLive)
class NeedleTypeLiveAdmin(admin.ModelAdmin):
    list_display = ["needle_type", "description"]


@admin.register(NeedleTypeTemp)
class NeedleTypeTempAdmin(admin.ModelAdmin):
    list_display = ["needle_type", "description"]


@admin.register(DialyzerLive)
class DialyzerLiveAdmin(admin.ModelAdmin):
    list_display = ["dialyzer", "description"]


@admin.register(DialyzerTemp)
class DialyzerTempAdmin(admin.ModelAdmin):
    list_display = ["dialyzer", "description"]


@admin.register(RatingLive)
class RatingLiveAdmin(admin.ModelAdmin):
    list_display = ["rating", "description"]


@admin.register(RatingTemp)
class RatingTempAdmin(admin.ModelAdmin):
    list_display = ["rating", "description"]


@admin.register(AnticoagulationLive)
class AnticoagulationLiveAdmin(admin.ModelAdmin):
    list_display = ["anticoagulation_name", "description"]


@admin.register(AnticoagulationTemp)
class AnticoagulationTempAdmin(admin.ModelAdmin):
    list_display = ["anticoagulation_name", "description"]


@admin.register(HeparinTypeLive)
class HeparinTypeLiveAdmin(admin.ModelAdmin):
    list_display = ["heparine_name", "description"]


@admin.register(HeparinTypeTemp)
class HeparinTypeTempAdmin(admin.ModelAdmin):
    list_display = ["heparine_name", "description"]


@admin.register(PreEquipPreparationMasterLive)
class PreEquipPreparationMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]


@admin.register(PostEquipPreparationMasterLive)
class PostEquipPreparationMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["post_equip_name", "description"]


@admin.register(PreEquipPreparationMasterTemp)
class PreEquipPreparationMasterTempAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]


@admin.register(FrequencyMasterLive)
class FrequencyMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["frequency_name", "description"]


@admin.register(FrequencyMasterTemp)
class FrequencyMasterTempAdmin(admin.ModelAdmin):
    list_display = ["frequency_name", "description"]


@admin.register(DialysisDayMasterLive)
class DialysisDayMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["dialysis_day1", "description"]


@admin.register(DialysisDayMasterTemp)
class DialysisDayMasterTempAdmin(admin.ModelAdmin):
    list_display = ["dialysis_day1", "description"]


@admin.register(WeeklyFrequencyLive)
class WeeklyFrequencyLiveAdmin(admin.ModelAdmin):
    list_display = ["weekly_frequency", "description"]


@admin.register(WeeklyFrequencyTemp)
class WeeklyFrequencyTempAdmin(admin.ModelAdmin):
    list_display = ["weekly_frequency", "description"]


@admin.register(DialysisMembraneMasterLive)
class DialysisMembraneMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["dialysis_membrance", "description"]


@admin.register(DialysisMembraneMasterTemp)
class DialysisMembraneMasterTempAdmin(admin.ModelAdmin):
    list_display = ["dialysis_membrance", "description"]


@admin.register(WardNameLive)
class WardNameLiveAdmin(admin.ModelAdmin):
    list_display = ["ward_name", "description"]


@admin.register(WardNameTemp)
class WardNameTempAdmin(admin.ModelAdmin):
    list_display = ["ward_name", "description"]


@admin.register(NursingStationCounterLive)
class NursingStationCounterLiveAdmin(admin.ModelAdmin):
    list_display = ["counter_name", "description"]


@admin.register(NursingStationCounterTemp)
class NursingStationCounterTempAdmin(admin.ModelAdmin):
    list_display = ["counter_name", "description"]


@admin.register(FloorMasterLive)
class FloorMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["wing_name", "floor_name", "description"]


@admin.register(FloorMasterTemp)
class FloorMasterTempAdmin(admin.ModelAdmin):
    list_display = ["wing_name", "floor_name", "description"]


@admin.register(BillingGroupTariffLinkLive)
class BillingGroupTariffLinkLiveAdmin(admin.ModelAdmin):
    list_display = ["tariff", "billing_group_name"]


@admin.register(BillingGroupTariffLinkTemp)
class BillingGroupTariffLinkTempAdmin(admin.ModelAdmin):
    list_display = ["tariff", "billing_group_name"]


@admin.register(BranchMasterLive)
class BranchMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["group_id", "branch_id", "branch_name", "branch_type"]


@admin.register(BranchMasterTemp)
class BranchMasterTempAdmin(admin.ModelAdmin):
    list_display = ["group_id", "branch_id", "branch_name", "branch_type"]


@admin.register(CannulationNurseLive)
class CannulationNurseLiveAdmin(admin.ModelAdmin):
    list_display = ["nurse_name", "description", "location"]


@admin.register(CannulationNurseTemp)
class CannulationNurseTempAdmin(admin.ModelAdmin):
    list_display = ["nurse_name", "description", "location"]


@admin.register(CompanySettingLive)
class CompanySettingLiveAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "email_id",
        "phone_no",
        "doctor_sign",
        "head_office_location",
    ]


@admin.register(CompanySettingTemp)
class CompanySettingTempAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "email_id",
        "phone_no",
        "doctor_sign",
        "head_office_location",
    ]


@admin.register(LocationLogoMasterLive)
class LocationLogoMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "location",
        "header_logo",
        "footer_logo",
        "report_logo",
        "location_logo",
    ]


@admin.register(LocationLogoMasterTemp)
class LocationLogoMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "location",
        "header_logo",
        "footer_logo",
        "report_logo",
        "location_logo",
    ]


@admin.register(TPAMasterLive)
class TPAMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "tpa_name",
        "description",
        "comment",
        "con_person_name",
        "email_id",
        "location",
    ]


@admin.register(TPAMasterTemp)
class TPAMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "tpa_name",
        "description",
        "comment",
        "con_person_name",
        "email_id",
        "location",
    ]


@admin.register(StateMasterLive)
class StateMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["country", "state", "description"]


@admin.register(StateMasterTemp)
class StateMasterTempAdmin(admin.ModelAdmin):
    list_display = ["country", "state", "description"]


@admin.register(ServiceMasterLive)
class ServiceMasterLiveAdmin(ImportExportModelAdmin):
    list_display = [
        "service_name",
        "service_category",
        "service_sub_category",
        "service_department",
        "service_sub_department",
        "service_title",
        "service_short_name",
        "unit",
        "consent_name",
        "emergency_percentage",
        "service_type",
        "card_discount_per",
        "billing_group_service_code",
        "charges",
    ]


@admin.register(ServiceMasterTemp)
class ServiceMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "service_name",
        "service_category",
        "service_sub_category",
        "service_department",
        "service_sub_department",
        "service_title",
        "service_short_name",
        "unit",
        "consent_name",
        "emergency_percentage",
        "service_type",
        "card_discount_per",
        "billing_group_service_code",
        "charges",
    ]


@admin.register(RoomMasterLive)
class RoomMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["wing_name", "floor_name", "room_number", "description"]


@admin.register(RoomMasterTemp)
class RoomMasterTempAdmin(admin.ModelAdmin):
    list_display = ["wing_name", "floor_name", "room_number", "description"]


@admin.register(DoctorTableLive)
class DoctorTableLiveAdmin(admin.ModelAdmin):
    list_display = [
        "doctor_name",
        "doctor_belongs_to",
        "doctor_email_address",
        "doctor_profile_image",
        "doctor_sign_image",
        "doctor_appointment",
        "doctor_address",
        "doctor_date_of_birth",
        "doctor_department",
        "doctor_fee",
        "doctor_registration_no",
        "registration_expire_date",
        "doctor_register_by",
        "experience",
    ]


@admin.register(DoctorTableTemp)
class DoctorTableTempAdmin(admin.ModelAdmin):
    list_display = [
        "doctor_name",
        "doctor_belongs_to",
        "doctor_email_address",
        "doctor_profile_image",
        "doctor_sign_image",
        "doctor_appointment",
        "doctor_address",
        "doctor_date_of_birth",
        "doctor_department",
        "doctor_fee",
        "doctor_registration_no",
        "registration_expire_date",
        "doctor_register_by",
    ]


@admin.register(ReportSettingLive)
class ReportSettingLiveAdmin(admin.ModelAdmin):
    list_display = [
        "company_name",
        "report_id",
        "doctor_sign",
        "old_report_doctor_sign",
        "location",
    ]


@admin.register(ReportSettingTemp)
class ReportSettingTempAdmin(admin.ModelAdmin):
    list_display = [
        "company_name",
        "report_id",
        "doctor_sign",
        "old_report_doctor_sign",
        "location",
    ]


@admin.register(DistrictMasterLive)
class DistrictMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["state", "district", "description"]


@admin.register(DistrictMasterTemp)
class DistrictMasterTempAdmin(admin.ModelAdmin):
    list_display = ["state", "district", "description"]


@admin.register(OpdPackageMasterLive)
class OpdPackageMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "package_name",
        "package_amount",
        "service_department",
        "service_sub_department",
        "description",
    ]


# @admin.register(OpdPackageMasterTemp)
# class OpdPackageMasterTempAdmin(admin.ModelAdmin):
#     list_display=['package_name', 'package_amount', 'service_department', 'service_sub_department', 'description']


@admin.register(OpdPackageServiceLive)
class OpdPackageServiceLiveAdmin(admin.ModelAdmin):
    list_display = [
        "package_name",
        "service_name",
        "service_department",
        "service_sub_department",
        "description",
    ]


# @admin.register(OpdPackageServiceTemp)
# class OpdPackageServiceTempAdmin(admin.ModelAdmin):
#     list_display=['package_id', 'service_name', 'quantity', 'discount', 'rate', 'net_amount', 'package_status']


@admin.register(ProfileMasterLive)
class ProfileMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["profile_name", "profile_amount", "description"]


@admin.register(ProfileMasterTemp)
class ProfileMasterTempAdmin(admin.ModelAdmin):
    list_display = ["profile_name", "profile_amount", "description"]


@admin.register(RadiologyTemplateMasterLive)
class RadiologyTemplateMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["service", "content"]


@admin.register(RadiologyTemplateMasterTemp)
class RadiologyTemplateMasterTempAdmin(admin.ModelAdmin):
    list_display = ["service", "content"]


@admin.register(ServiceTestLive)
class ServiceTestLiveAdmin(admin.ModelAdmin):
    list_display = [
        "test_name",
        "infant_range",
        "chield_range",
        "male_range",
        "female_range",
        "units",
        "methodology",
    ]


@admin.register(ServiceTestTemp)
class ServiceTestTempAdmin(admin.ModelAdmin):
    list_display = [
        "test_name",
        "infant_range",
        "chield_range",
        "male_range",
        "female_range",
        "units",
        "methodology",
    ]


@admin.register(AdmissionWardTypeLive)
class AdmissionWardTypeLiveAdmin(admin.ModelAdmin):
    list_display = ["floor_name", "room_number", "ward_type", "description"]


@admin.register(AdmissionWardTypeTemp)
class AdmissionWardTypeTempAdmin(admin.ModelAdmin):
    list_display = ["floor_name", "room_number", "ward_type", "description"]


@admin.register(DoctorScheduleTableLive)
class DoctorScheduleTableLiveAdmin(admin.ModelAdmin):
    list_display = [
        "select_doctor",
        "doctor_schedule_date",
        "doctor_schedule_start_time",
        "doctor_schedule_end_time",
        "average_consulting_time",
    ]


@admin.register(DoctorScheduleTableTemp)
class DoctorScheduleTableTempAdmin(admin.ModelAdmin):
    list_display = [
        "select_doctor",
        "doctor_schedule_date",
        "doctor_schedule_start_time",
        "doctor_schedule_end_time",
        "average_consulting_time",
    ]


@admin.register(CityMasterLive)
class CityMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["district", "city", "description"]


@admin.register(CityMasterTemp)
class CityMasterTempAdmin(admin.ModelAdmin):
    list_display = ["district", "city", "description"]


@admin.register(OpdPackageServiceMainLive)
class OpdPackageServiceMainLiveAdmin(admin.ModelAdmin):
    list_display = [
        "package_id",
        "package_name",
        "total_services",
        "before_total_amt",
        "total_discount",
        "after_total_amt",
    ]


@admin.register(OpdPackageServiceMainTemp)
class OpdPackageServiceMainTempAdmin(admin.ModelAdmin):
    list_display = [
        "package_id",
        "package_name",
        "total_services",
        "before_total_amt",
        "total_discount",
        "after_total_amt",
    ]


@admin.register(OpdPackageServiceTempLive)
class OpdPackageServiceTempLiveAdmin(admin.ModelAdmin):
    list_display = [
        "package_id",
        "package_name",
        "service_name",
        "quantity",
        "discount",
        "rate",
        "net_amount",
    ]


@admin.register(OpdPackageServiceTempTemp)
class OpdPackageServiceTempTempAdmin(admin.ModelAdmin):
    list_display = [
        "package_id",
        "package_name",
        "service_name",
        "quantity",
        "discount",
        "rate",
        "net_amount",
    ]


@admin.register(LabTemplateMasterLive)
class LabTemplateMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["profile_name", "content"]


@admin.register(LabTemplateMasterTemp)
class LabTemplateMasterTempAdmin(admin.ModelAdmin):
    list_display = ["profile_name", "content"]


@admin.register(ProfileServiceLive)
class ProfileServiceLiveAdmin(admin.ModelAdmin):
    list_display = [
        "profile_id",
        "service_name",
        "infant_range",
        "child_range",
        "male_range",
        "female_range",
        "units",
    ]


@admin.register(ProfileServiceTemp)
class ProfileServiceTempAdmin(admin.ModelAdmin):
    list_display = [
        "profile_id",
        "service_name",
        "infant_range",
        "child_range",
        "male_range",
        "female_range",
        "units",
    ]


@admin.register(AdmissionWardCateLive)
class AdmissionWardCateLiveAdmin(admin.ModelAdmin):
    list_display = [
        "floor_name",
        "room_number",
        "ward_type",
        "category_name",
        "description",
    ]


@admin.register(AdmissionWardCateTemp)
class AdmissionWardCateTempAdmin(admin.ModelAdmin):
    list_display = [
        "floor_name",
        "room_number",
        "ward_type",
        "category_name",
        "description",
    ]


@admin.register(CorporateMasterLive)
class CorporateMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "corporate_id",
        "corporate_name",
        "valid_upto",
        "email_id",
        "remark",
        "cash_credit",
        "office_location_name",
        "auth_person",
        "designation",
        "address",
        "city",
        "pin_code",
        "fax",
    ]


@admin.register(CorporateMasterTemp)
class CorporateMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "corporate_id",
        "corporate_name",
        "valid_upto",
        "email_id",
        "remark",
        "cash_credit",
        "office_location_name",
        "auth_person",
        "designation",
        "address",
        "city",
        "pin_code",
        "fax",
    ]


@admin.register(BedMasterLive)
class BedMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "wing_name",
        "floor_name",
        "room_number",
        "bed_no",
        "ward_type",
        "ward_category",
        "bed_location",
        "description",
    ]


@admin.register(BedMasterTemp)
class BedMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "wing_name",
        "floor_name",
        "room_number",
        "bed_no",
        "ward_type",
        "ward_category",
        "bed_location",
        "description",
    ]


@admin.register(IpdPackageMasterLive)
class IpdPackageMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "package_name",
        "department",
        "req_ward_type",
        "req_ward_cate",
        "package_amount",
        "duration",
        "status",
        "description",
    ]


@admin.register(IpdPackageMasterTemp)
class IpdPackageMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "package_name",
        "department",
        "req_ward_type",
        "req_ward_cate",
        "package_amount",
        "duration",
        "status",
        "description",
    ]


@admin.register(ProfileChargeMasterLive)
class ProfileChargeMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "tariff_id",
        "profile_id",
        "profile_charge",
        "applicable_date",
        "ward_type",
        "ward_category",
        "service_category",
        "service_sub_category",
        "desc",
        "ipd_opd",
    ]


@admin.register(ProfileChargeMasterTemp)
class ProfileChargeMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "tariff_id",
        "profile_id",
        "profile_charge",
        "applicable_date",
        "ward_type",
        "ward_category",
        "service_category",
        "service_sub_category",
        "desc",
        "ipd_opd",
    ]


@admin.register(RoomDefinationLive)
class RoomDefinationLiveAdmin(admin.ModelAdmin):
    list_display = [
        "ward_type",
        "ward_name",
        "ward_cate",
        "wing",
        "floor",
        "department",
        "nursing_counter",
        "room_no",
        "gender",
    ]


@admin.register(RoomDefinationTemp)
class RoomDefinationTempAdmin(admin.ModelAdmin):
    list_display = [
        "ward_type",
        "ward_name",
        "ward_cate",
        "wing",
        "floor",
        "department",
        "nursing_counter",
        "room_no",
        "gender",
    ]


@admin.register(ServiceChargeMasterLive)
class ServiceChargeMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "code",
        "tariff_name",
        "service_service",
        "service_charge",
        "applicable_date",
        "ward_type",
        "ward_category",
        "desc",
        "ipd_opd",
        "branch",
        "location",
    ]


@admin.register(ServiceChargeMasterTemp)
class ServiceChargeMasterTempAdmin(admin.ModelAdmin):
    list_display = [
        "tariff_name",
        "service_service",
        "service_charge",
        "applicable_date",
        "ward_type",
        "ward_category",
        "desc",
        "ipd_opd",
        "location",
    ]


@admin.register(BillingGroupCorporateMasterLive)
class BillingGroupCorporateMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["corporate_name", "biiling_group"]


@admin.register(BillingGroupCorporateMasterTemp)
class BillingGroupCorporateMasterTempAdmin(admin.ModelAdmin):
    list_display = ["corporate_name", "biiling_group"]


@admin.register(IpdPackageMainLive)
class IpdPackageMainLiveAdmin(admin.ModelAdmin):
    list_display = ["package", "duration", "status", "refernce_id"]


@admin.register(IpdPackageMainTemp)
class IpdPackageMainTempAdmin(admin.ModelAdmin):
    list_display = ["package", "duration", "status", "refernce_id"]


@admin.register(IpdPackageSubLive)
class IpdPackageSubLiveAdmin(admin.ModelAdmin):
    list_display = [
        "ipd_package_main",
        "package",
        "service",
        "medicine",
        "bed_charge",
        "qty",
        "discount",
        "rate",
        "net_amount",
    ]


@admin.register(IpdPackageSubTemp)
class IpdPackageSubTempAdmin(admin.ModelAdmin):
    list_display = [
        "ipd_package_main",
        "package",
        "service",
        "medicine",
        "bed_charge",
        "qty",
        "discount",
        "rate",
        "net_amount",
    ]


@admin.register(IpdPackageTempLive)
class IpdPackageTempLiveAdmin(admin.ModelAdmin):
    list_display = ["package", "service", "qty", "discount", "rate", "net_amount"]


@admin.register(IpdPackageTempTemp)
class IpdPackageTempTempAdmin(admin.ModelAdmin):
    list_display = ["package", "service", "qty", "discount", "rate", "net_amount"]


@admin.register(HolidayMasterLive)
class HolidayMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["holiday_id", "holiday_type", "holiday_date", "description"]


@admin.register(HolidayMasterTemp)
class HolidayMasterTempAdmin(admin.ModelAdmin):
    list_display = ["holiday_id", "holiday_type", "holiday_date", "description"]


@admin.register(WardTypeLive)
class WardTypeLiveAdmin(admin.ModelAdmin):
    list_display = ["ward_type", "description"]


@admin.register(WardTypeTemp)
class WardTypeTempAdmin(admin.ModelAdmin):
    list_display = ["ward_type", "description"]


@admin.register(ShiftMasterLive)
class ShiftMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["shift_name", "description"]


@admin.register(ShiftMasterTemp)
class ShiftMasterTempAdmin(admin.ModelAdmin):
    list_display = ["shift_name", "description"]


@admin.register(DiagnosisMasterLive)
class DiagnosisMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["diagnosis_id", "diagnosis_name", "icd_10_code", "icd_11_code"]


@admin.register(DiagnosisMasterTemp)
class DiagnosisMasterTempAdmin(admin.ModelAdmin):
    list_display = ["diagnosis_id", "diagnosis_name", "icd_10_code", "icd_11_code"]


@admin.register(BedLocationLive)
class BedLocationLiveAdmin(admin.ModelAdmin):
    list_display = ["location_name", "description"]


@admin.register(BedLocationTemp)
class BedLocationTempAdmin(admin.ModelAdmin):
    list_display = ["location_name", "description"]


@admin.register(ProlongedBleedingAtPuncturedSitesLive)
class ProlongedBleedingAtPuncturedSitesLiveAdmin(admin.ModelAdmin):
    list_display = ["prolonged", "description"]


@admin.register(ProlongedBleedingAtPuncturedSitesTemp)
class ProlongedBleedingAtPuncturedSitesTempAdmin(admin.ModelAdmin):
    list_display = ["prolonged", "description"]


@admin.register(BankMasterLive)
class BankMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["bank_id", "bank_name"]


@admin.register(BankMasterTemp)
class BankMasterTempAdmin(admin.ModelAdmin):
    list_display = ["bank_id", "bank_name"]


@admin.register(MostCommonDocumentTypeMasterLive)
class MostCommonDocumentTypeMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["document_type", "description"]


@admin.register(MostCommonDocumentTypeMasterTemp)
class MostCommonDocumentTypeMasterTempAdmin(admin.ModelAdmin):
    list_display = ["document_type", "description"]


@admin.register(VolumeMasterLive)
class VolumeMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["volume", "description"]


@admin.register(VolumeMasterTemp)
class VolumeMasterTempAdmin(admin.ModelAdmin):
    list_display = ["volume", "description"]


@admin.register(InsDocumentLive)
class InsDocumentLiveAdmin(admin.ModelAdmin):
    list_display = ["doc_name", "description"]


@admin.register(InsDocumentTemp)
class InsDocumentTempAdmin(admin.ModelAdmin):
    list_display = ["doc_name", "description"]


@admin.register(PatientTypeMasterLive)
class PatientTypeMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["patient_type", "description"]


@admin.register(PatientTypeMasterTemp)
class PatientTypeMasterTempAdmin(admin.ModelAdmin):
    list_display = ["patient_type", "description"]


@admin.register(SampleMasterLive)
class SampleMasterLiveAdmin(admin.ModelAdmin):
    list_display = ["sample_name", "description"]


@admin.register(SampleMasterTemp)
class SampleMasterTempAdmin(admin.ModelAdmin):
    list_display = ["sample_name", "description"]


@admin.register(WardCategoryLive)
class WardCategoryLiveAdmin(admin.ModelAdmin):
    list_display = ["category", "description"]


@admin.register(WardCategoryTemp)
class WardCategoryTempAdmin(admin.ModelAdmin):
    list_display = ["category", "description"]


@admin.register(DoctorScheduleTimeTableLive)
class DoctorScheduleTimeTableLiveAdmin(admin.ModelAdmin):
    list_display = [
        "code",
        "select_doctor",
        "doctor_schedule_day",
        "doctor_schedule_start_time",
        "doctor_schedule_end_time",
        "average_consulting_time",
        "consultation_type",
        "is_deactivate",
    ]


@admin.register(DoctorSlotTableLive)
class DoctorSlotTableLiveAdmin(admin.ModelAdmin):
    list_display = [
        "code",
        "doctor",
        "slot_start_time",
        "slot_end_time",
        "token_number",
        "is_booked",
        "is_break",
        "is_deactivate",
    ]


@admin.register(TimeTaken)
class TimeTakenAdmin(admin.ModelAdmin):
    list_display = [
        "doctor_name",
        "patient_id",
        "start_time",
        "end_time",
        "created_by",
        "branch",
    ]


from django.contrib import admin
from .models import PrescriptionMedication, GenericMedicine


@admin.register(GenericMedicine)
class GenericMedicineAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "code",
        "branch",
        "Medicine_name",
        "description",
        "price",
        "is_deactivate",
        "created_by",
        "updated_by",
        "created_at",
        "updated_at",
    ]


# @admin.register(PrescriptionMedication)
# class PrescriptionMedicationAdmin(admin.ModelAdmin):
#     list_display = [
#         'id', 'code', 'branch',
#         'medication', 'uhid', 'doctor',
#         'dosage', 'frequency', 'duration',
#         'food_relations', 'instructions', 'additional_notes',
#         'created_by', 'updated_by', 'created_at', 'updated_at'
#     ]


@admin.register(TemporaryAccessMasterLive)
class TemporaryAccessMasterLiveAdmin(admin.ModelAdmin):
    list_display = [
        "code",
        "name",
        "description",
        "branch",
        "is_deactivate",
        "created_by",
        "updated_by",
        "created_at",
        "updated_at",
    ]
    search_fields = ["code", "name"]
    list_filter = ["branch", "is_deactivate", "created_at"]


@admin.register(SessionNoteLive)
class SessionNoteLiveAdmin(admin.ModelAdmin):
    list_display = [
        "time",
        "plan",
        "intervention",
        "is_deactivate",
        "created_by",
        "created_at",
    ]


@admin.register(DialysisDishchargeMedicine)
class DialysisDishchargeMedicineAdmin(admin.ModelAdmin):
    list_display = ["branch", "visit_id", "main_id", "med_name", "dosage"]


@admin.register(DialysisPrescription)
class DialysisPrescriptionAdmin(admin.ModelAdmin):
    list_display = ["branch", "visit_id", "main_id", "namw1", "name2"]


@admin.register(PostDialysisDishchargeMedicine)
class PostDialysisDishchargeMedicineAdmin(admin.ModelAdmin):
    list_display = [
        "branch",
        "visit_id",
        "main_id",
        "post_med_name",
        "outs_ource_med_name",
    ]


admin.site.register(PrescriptionMedication)
admin.site.register(InsuranceSchemeMaster)


# @admin.register(ServiceMasterLive)
# class ServiceMasterLiveAdmin(ImportExportModelAdmin):

#     # show all fields in the list display
#     list_display = [field.name for field in ServiceMasterLive._meta.fields]

#     # make everything searchable
#     search_fields = [field.name for field in ServiceMasterLive._meta.fields if isinstance(field, (type(ServiceMasterLive._meta.get_field('code')),))]
