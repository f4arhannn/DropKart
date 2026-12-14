from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.db import transaction, IntegrityError
from .models import Customer

def signout(request):
    logout(request)
    return redirect('Home')

def show_account(request):
    if request.method == 'POST' and 'register' in request.POST:
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        try:
            with transaction.atomic():   # both are saved, or neither
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password
                )
                Customer.objects.create(

                    user=user,
                    name=username,
                    phone=phone,
                    address=address
                )
            messages.success(request, "Account created successfully")
        except IntegrityError:
            messages.error(request, "Username already taken")
        except Exception:
            messages.error(request, "Invalid details")

    if request.method == 'POST' and 'login' in request.POST:
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('Home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'account.html')