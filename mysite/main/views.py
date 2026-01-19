from django.shortcuts import render
from .models import Products

def product_list(request):
    products = Products.objects.all()
    return render(request, 'store/product.html', {'products': products})

