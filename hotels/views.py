from django.shortcuts import render
from .models import *
# Create your views here.

def hotel_list(request):
    data=Hotels.objects.all()
    return render(request,'hotel_list.html',{'data':data})

def search_hotels(request):
    query=request.GET['r']
    data=Hotels.objects.filter(hotel_name__icontains=query)
    return render(request,'search.html',{'data':data})