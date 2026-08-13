from django.contrib import admin
from .models import *

# Register your models here.
class HotelsAdmin(admin.ModelAdmin):
    list_display=['hotel_id','hotel_name','hotel_description','hotel_address','hotel_phone','hotel_image','hotel_rating','hotel_cusine','hotel_is_open']

admin.site.register(Hotels,HotelsAdmin)