from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Product, Order

from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Product, Order


@login_required
def dashboard(request):
    products = Product.objects.count()
    orders = Order.objects.count()
    return render(request, 'dashboard.html', {
        'products': products,
        'orders': orders
    })


def home(request):
    return render(request, 'registration/index.html')


def Alljewellery(request):
    return render(request, 'All-jewellery.html')


def Bangles(request):   # spelling fix
    return render(request, 'Bangles.html')



# @login_required
# def dashboard(request):
#     products = Product.objects.count()
#     orders = Order.objects.count()
#     return render(request, 'dashboard.html', {
#         'products': products,
#         'orders': orders
#     })



# def dashboard(request):
#     return render(request, 'registration/dashboard.html')


# def home(request):
#     return render(request, 'registration/index.html')


# def Alljewellery(request):
#     return render(request,'All-jewellery.html')


# def Bangeles(request):
#     return render(request,'Bangeles.html')
    