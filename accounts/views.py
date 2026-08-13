from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import Account


# Create your views here.

def register(request):
    form = RegForm()

    if request.method == "POST":
        print("sdfgh")
        user = Account.objects.filter(username=request.POST['username'])

        if user.exists():
            messages.info(request, "User Already Exist")

        form = RegForm(request.POST)

        if form.is_valid():
            print("hello")
            form.save()
            return redirect('/accounts/login/')
        else:
            print('hi')
            print(form.errors)

    return render(request, 'reg.html', {'form': form})


def ulogin(request):
    print(request.user)

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )

            if user:
                login(request, user)
                return redirect('/accounts/profile/')
            else:
                messages.info(request, "username or password is invalid")
                return redirect('/accounts/login/')

    return render(request, 'login.html')


@login_required(login_url='/accounts/login/')
def profile(request):
    user = request.user
    data = Account.objects.filter(id=user.id)
    return render(request, 'profile.html', {'data': data})


@login_required(login_url='/accounts/login/')
def ulogout(request):
    logout(request)
    return redirect('/accounts/login/')