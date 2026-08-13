from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth.decorators import login_required


# Create your views here.

@login_required(login_url='/accounts/login/')
def addtocart(request, item_id):
    cart, created = Cart.objects.get_or_create(user=request.user)

    cartitem, created = CartItems.objects.get_or_create(
        user=request.user,
        item=Menu.objects.get(menu_id=item_id)
    )

    if not created:
        cartitem.quantity += 1
        cartitem.save()

    return redirect('/cart/viewcart/')


@login_required(login_url='/accounts/login/')
def viewcart(request):
    cartitems = CartItems.objects.filter(user=request.user)
    total_price = sum(
        i.item.item_price * i.quantity
        for i in cartitems
    )

    return render(
        request,
        'viewcart.html',
        {
            'cartitems': cartitems,
            'total_price': total_price
        }
    )


@login_required(login_url='/accounts/login/')
def remove_from_cart(request, id):
    cart_item = CartItems.objects.get(
        item_id=id,
        user=request.user
    )

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect('/cart/viewcart/')


@login_required(login_url='/accounts/login/')
def delete_item(request, id):
    cart_item = CartItems.objects.get(
        item_id=id,
        user=request.user
    )

    cart_item.delete()

    return redirect('/cart/viewcart/')