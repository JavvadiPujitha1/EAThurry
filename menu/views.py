from django.shortcuts import render
from .models import *

# Create your views here.

def menu_list(request,id):
    menus=Menu.objects.filter(hotel_id=id)
    print(menus)
    return render(request,'menu.html',{'menus':menus})