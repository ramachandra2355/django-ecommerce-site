from django.shortcuts import render, redirect
from django.urls import reverse
from django.conf import settings
from django.http import HttpResponse

# Hardcoded product data
PRODUCTS = {
    'phone': {'name': 'phone', 'price': 10000, 'image': 'store/images/smartphone.jpg'},
    'laptop': {'name': 'laptop', 'price': 60000, 'image': 'store/images/laptop.webp'},
    'Earbuds': {'name': 'Earbuds', 'price': 2000, 'image': 'store/images/buds.webp'},
    'Charger': {'name': 'Charger', 'price': 1000, 'image': 'store/images/charger.jpg'},
    'Headphone': {'name': 'Headphone', 'price': 4000, 'image': 'store/images/headphone.jpg'},
    'smarttv': {'name': 'Smarttv', 'price': 22000, 'image': 'store/images/smart_tv.webp'},
    'smartwatch': {'name': 'smartwatch', 'price': 22000, 'image': 'store/images/smartwatch.webp'},
}

def home(request):
    return render(request, 'store\home.html', {'products': PRODUCTS})

from django.shortcuts import redirect
from django.views.decorators.http import require_POST

# Hardcoded product data
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def add_to_cart(request, product_id):
    if request.method == "POST":
        print(f"Add to cart called with: {product_id}") 
        cart = request.session.get("cart", {})
        product = PRODUCTS.get(product_id)

        if product:
            print(f"Product found: {product['name']}")
            if product_id in cart:
                cart[product_id]["quantity"] += 1
            else:
                cart[product_id] = {
                    'id': product_id,
                    'price': product['price'],
                    'image': product['image'],
                    'quantity': 1
                }
            request.session["cart"] = cart
            request.session.modified = True

    return redirect("home")
#request.session['cart'] = {}  # ⚠️ Reset session cart
def cart_view(request):
    cart = request.session.get('cart', {})

    total_price = 0
    cart_items = []

    for product_name, item in cart.items():
        if isinstance(item, dict) and 'price' in item and 'quantity' in item:
            item_total = item['price'] * item['quantity']
            total_price += item_total
            cart_items.append({
                'id': product_name,
                'price': item['price'],
                'quantity': item['quantity'],
                'total': item_total,
                'image': item.get('image', 'store/images/default.jpg')
            })
        else:
            print(f"Invalid item in cart: {product_name} -> {item}")

    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

def update_quantity(request, product_id, action):
    cart = request.session.get('cart', {})
    if product_id in cart:
        if action == 'increment':
            cart[product_id]['quantity'] += 1
        elif action == 'decrement':
            cart[product_id]['quantity'] -= 1
            if cart[product_id]['quantity'] <= 0:
                del cart[product_id]
        request.session['cart'] = cart
    return redirect('cart')
def clear_cart(request):
    request.session['cart'] = {}
    request.session.modified = True
    return redirect('home')
def checkout_view(request):
    cart = request.session.get('cart', {})
    total_price = 0
    for item in cart.values():
        total_price += item['price'] * item['quantity']

    return render(request, 'store/checkout.html', {'total_price': total_price})


def payment_success(request):
    # Clear cart after fake payment
    request.session['cart'] = {}
    request.session.modified = True
    return render(request, 'store/success.html')
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import UserDetail

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if not username or not password or not confirm:
            messages.error(request, "All fields are required.")
        elif password != confirm:
            messages.error(request, "Passwords do not match.")
        elif UserDetail.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
        else:
            UserDetail.objects.create(username=username, password=password)
            messages.success(request, "Registration successful. Please login.")
            return redirect('login')

    return render(request, 'store/register.html')



def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'store\login.html')


def logout_view(request):
    logout(request)
    return redirect('login')

