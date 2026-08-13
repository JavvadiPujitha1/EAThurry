from django.contrib import admin
from .models import *
# Register your models here.
class MenuAdmin(admin.ModelAdmin):
    list_display=['menu_id','hotel','item_name','item_description','item_price','item_image','item_category','item_quantity','item_is_available']

admin.site.register(Menu,MenuAdmin)