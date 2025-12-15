from django.urls import path,include
from .views import *
from .script import *

urlpatterns = [
    path('authorize/', gmeet_authorize, name='gmeet_authorize'),
    path('oauth2callback/', gmeet_callback, name='gmeet_callback'),
   

]
