from django.contrib import admin
from .models import *
from import_export.admin import ImportExportModelAdmin

@admin.register(DietFoodsLive)
class DietFoodsLiveAdmin(admin.ModelAdmin):
    list_display = ['diettype', 'food_time', 'dietfood', 'food_type', 'protein', 'fats', 'carbohydrate', 'calories', 'measure', 'status', 'description']

@admin.register(DietFoodsTemp)
class DietFoodsTempAdmin(admin.ModelAdmin):
    list_display=['diettype', 'food_time', 'dietfood', 'food_type', 'protein', 'fats', 'carbohydrate', 'calories', 'measure', 'status', 'description']
        

@admin.register(DoctorPrescriptionLive)
class DoctorPrescriptionLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'consultant', 'patient_weight', 'patient_height', 'bmi', 'food_prefer_type', 'allergy_there', 'allergy_foods', 'from_date', 'to_date', 'patient_type', 'diet_type', 'lifestyle', 'adjust_weight', 'protein_requirement', 'body_type', 'health', 'goals']

@admin.register(DoctorPrescriptionTemp)
class DoctorPrescriptionTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'consultant', 'patient_weight', 'patient_height', 'bmi', 'food_prefer_type', 'allergy_there', 'allergy_foods', 'from_date', 'to_date', 'patient_type', 'diet_type', 'lifestyle', 'adjust_weight', 'protein_requirement', 'body_type', 'health', 'goals']
        

@admin.register(FoodChartLive)
class FoodChartLiveAdmin(admin.ModelAdmin):
    list_display = ['uhid', 'admission_id', 'date', 'dietician_name', 'timing', 'food', 'measure', 'protein', 'fats', 'carbohydrate', 'calories', 'total', 'description', 'status']

@admin.register(FoodChartTemp)
class FoodChartTempAdmin(admin.ModelAdmin):
    list_display=['uhid', 'admission_id', 'date', 'dietician_name', 'timing', 'food', 'measure', 'protein', 'fats', 'carbohydrate', 'calories', 'total', 'description', 'status']
        