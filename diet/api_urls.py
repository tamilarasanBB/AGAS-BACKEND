from django.urls import path,include
from .views import *
from .api_views import *

urlpatterns = [
    
    path('dietfoods/', DietFoodsListCreateAPIView.as_view()),
    path('dietfoods/<str:code>/', DietFoodsRetrieveUpdateDeleteAPIView.as_view()),

    # Doctor Prescriptions
    path('doctorprescriptions/', DoctorPrescriptionListCreateAPIView.as_view()),
    path('doctorprescriptions/<str:code>/', DoctorPrescriptionRetrieveUpdateDeleteAPIView.as_view()),

    # Food Charts
    path('foodcharts/', FoodChartListCreateAPIView.as_view()),
    path('foodcharts/<str:code>/', FoodChartRetrieveUpdateDeleteAPIView.as_view()),
    
]