from django.shortcuts import render
from . import models


def index(request):
    service  = models.Service.objects.all()
    products = models.Product.objects.all().order_by('-id')[:8]

    context = {
        "service": service,
        "products": products,
    }
    return render(request, 'index.html', context=context)



def product_detail(request, product_id):
    product = models.Product.objects.get(id=product_id)
    context = {
        "product": product,
    }
    return render(request, 'detail.html', context=context)