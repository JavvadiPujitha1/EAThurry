from django.urls import path
from .views import *
app_name='cart'

urlpatterns=[
    path('viewcart/',viewcart,name='viewcart'),
    path('addtocart/<int:item_id>/',addtocart,name='addtocart'),
    path('remove_from_cart/<int:id>',remove_from_cart,name='remove_from_cart'),
    path('delete_item/<int:id>',delete_item,name='delete_item'),

]