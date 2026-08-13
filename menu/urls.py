from django.urls import path
from .views import *

app_name='menu'

urlpatterns=[
    path('menu_list/<str:id>',menu_list,name='menu_list'),

]