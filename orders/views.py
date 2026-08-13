from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from cart.models import *
from .models import *


# Create your views here.

@login_required(login_url='/accounts/login/')
def create_order(request):

    cart = CartItems.objects.filter(user=request.user)

    if cart:
        total_price = sum(
            item.item.item_price * item.quantity
            for item in cart
        )

        order = Order.objects.create(
            user=request.user,
            total_price=total_price
        )

        for i in cart:
            OrderItem.objects.create(
                order=order,
                product=i.item,
                quantity=i.quantity
            )

        cart.delete()

    else:
        return redirect('/hotels/hotel_list/')

    return redirect(f'/orders/order_detail/{order.id}')


@login_required(login_url='/accounts/login/')
def order_detail(request, order_id):
    order = Order.objects.get(
        id=order_id,
        user=request.user
    )

    return render(
        request,
        'order_detail.html',
        {'order': order}
    )


@login_required(login_url='/accounts/login/')
def myorders(request):
    orders = Order.objects.filter(user=request.user)

    return render(
        request,
        'myorders.html',
        {'orders': orders}
    )