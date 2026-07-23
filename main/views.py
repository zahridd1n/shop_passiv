from django.shortcuts import render, redirect
from . import models
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def index(request):
    service  = models.Service.objects.all()
    products = models.Product.objects.all().order_by('-id')[:8]
    context = {
        "service": service,
        "products": products,
    }
    if request.user.is_authenticated:
        wishlist_ids = models.Wishlist.objects.filter(user=request.user).values_list('product_id', flat=True)
        context["wishlist_ids"] = wishlist_ids

    return render(request, 'index.html', context=context)



def product_detail(request, product_id):
    product = models.Product.objects.get(id=product_id)
    context = {
        "product": product,
    }
    return render(request, 'detail.html', context=context)


def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        password_confirm = request.POST.get('password_confirm')

        if password == password_confirm:
            user = models.User.objects.create_user(username=username, phone=phone, password=password)
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('index')
        else:
            return redirect('register')

    return render(request, "register.html")



def log_in(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')
        else:
            return redirect('login')

    return render(request, "login.html")


@login_required(login_url='login')
def log_out(request):
    logout(request)
    return redirect('index')


@login_required(login_url='login')
def add_wishlist(request, id):
    product = models.Product.objects.get(id=id)
    item = models.Wishlist.objects.create(product=product, user=request.user)
    return redirect('index')

@login_required(login_url='login')
def delete_wishlist(request, id):
    product = models.Product.objects.get(id=id)
    item = models.Wishlist.objects.filter(product=product, user=request.user).first()
    if item:
        item.delete()
    return redirect('index')

@login_required(login_url='login')
def wishlist(request):
    if request.user.is_authenticated:
        wishlist_items = models.Wishlist.objects.filter(user=request.user)
        return render(request, 'wishlist.html', {'wishlist_items': wishlist_items})
    return redirect('login')


@login_required(login_url='login')
def cart(request):
    cart = models.Cart.objects.filter(user= request.user,status="0").first()
    if not cart:
        cart = models.Cart.objects.create(user=request.user,status="0")

    cart_product = models.CartProduct.objects.filter(cart = cart)

    context = {
        'cart':cart,
        "cart_product":cart_product,
    }

    return render(request, 'cart.html', context=context)


@login_required(login_url='login')
def add_to_cart(request,id):
    product = models.Product.objects.get(id=id)
    cart = models.Cart.objects.filter(user= request.user,status="0").first()
    if not cart:
        cart = models.Cart.objects.create(user=request.user,status="0")

    cart_product = models.CartProduct.objects.filter(cart = cart)

    if product in cart_product:
        item = models.CartProduct.objects.filter(cart = cart, product=product)
        item.count +=1
        item.save()
        return redirect('cart')

    models.CartProduct.objects.create(cart = cart, product=product, count=1)
    return redirect('cart')



@login_required(login_url='login')
def cart_product_pilus(request, id):
    cart_product = models.CartProduct.objects.get(id=id)
    cart_product.count += 1
    cart_product.save()
    return redirect('cart')


@login_required(login_url='login')
def cart_product_minus(request, id):
    cart_product = models.CartProduct.objects.get(id=id)
    if cart_product.count==1:
        cart_product.delete()
        return redirect('cart')

    cart_product.count-=1
    cart_product.save()
    return redirect('cart')


@login_required(login_url='login')
def cart_product_delete(request, id):
    cart_product = models.CartProduct.objects.get(id=id)
    cart_product.delete()
    return redirect('cart')


