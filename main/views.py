from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from urllib.parse import unquote, urlparse

from .models import Product, Cart  # Cart is optional

# ========== Home + Product Listings ==========

def home(request):
    return render(request, 'main/home.html')

def men_products(request):
    products = Product.objects.filter(category='men')
    return render(request, 'main/men.html', {'products': products})

def women_products(request):
    products = Product.objects.filter(category='women')
    return render(request, 'main/women.html', {'products': products})

def kids_products(request):
    products = Product.objects.filter(category='kids')
    return render(request, 'main/kids.html', {'products': products})

# ========== Cart View (Product Details Page) ==========

@login_required(login_url='/accounts/')
def cart_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    options = ['S', 'M', 'L', 'XL']  # example sizes
    return render(request, 'main/cart.html', {'product': product, 'options': options})

# ========== Address Page ==========

def address_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        pincode = request.POST.get('pincode')

        return render(request, 'main/payment.html', {
            'fullname': fullname,
            'phone': phone,
            'address': address,
            'city': city,
            'state': state,
            'pincode': pincode,
        })

    return render(request, 'main/address.html')

# ========== Payment Page ==========

def payment_view(request):
    return render(request, 'main/payment.html')

# ========== Cart Logic ==========

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_detail')

@login_required
def cart_detail(request):
    cart_items = Cart.objects.filter(user=request.user)
    return render(request, 'main/cart_detail.html', {'cart_items': cart_items})

# ========== Login + Register View (Combined) ==========

from urllib.parse import unquote, urlparse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages

def account_login_register(request):
    raw_next = request.GET.get('next') or request.POST.get('next') or '/'
    raw_next = unquote(raw_next)

    # Break redirect loop if path contains 'account'
    parsed_path = urlparse(raw_next).path
    if 'account' in parsed_path.lower():
        next_url = '/'
    else:
        next_url = raw_next

    if request.method == 'POST':
        if 'login' in request.POST:
            username = request.POST.get('login_username')
            password = request.POST.get('login_password')
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                return redirect(next_url)
            else:
                messages.error(request, 'Invalid login credentials.')

        elif 'register' in request.POST:
            username = request.POST.get('register_username')
            email = request.POST.get('register_email')
            password = request.POST.get('register_password')

            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists.')
            else:
                user = User.objects.create_user(username=username, email=email, password=password)
                login(request, user)
                return redirect(next_url)

    return render(request, 'main/account.html', {'next': next_url})


# ========== Logout View ==========

def logout_view(request):
    logout(request)
    return redirect('account')

# ========== Profile View ==========

@login_required(login_url='/accounts/')
def account_profile_view(request):
    return render(request, 'main/profile.html', {'user': request.user})
