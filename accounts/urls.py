from django.urls import path
from .views import *

app_name='accounts'

urlpatterns=[
    path('reg/',register,name='register'),
    path('login/',ulogin,name='login'),
    path('logout/',ulogout,name='logout'),

    path('profile/',profile,name='profile'),


]