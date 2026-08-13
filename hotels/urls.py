from django.urls import path
from .views import *

app_name='hotels'

urlpatterns=[
    path('hotel_list/',hotel_list,name='hotel_list'),
    path('search/',search_hotels,name='search'),

]