from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
import re


# 🏠 HOME PAGE
def home(request):
    products = Product.objects.all()
    return render(request, 'store/home.html', {'products': products})


# 🛒 ADD TO CART
def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart = request.session.get('cart', {})

    product_id = str(product.id)
    cart[product_id] = cart.get(product_id, 0) + 1

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('home')


# ❌ REMOVE FROM CART
def remove_from_cart(request, id):
    cart = request.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:
        cart[product_id] -= 1
        if cart[product_id] <= 0:
            del cart[product_id]

    request.session['cart'] = cart
    request.session.modified = True

    return redirect('cart')


# 🧺 CART PAGE (SAFE VERSION ⭐ IMPORTANT FIX)
def cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for product_id, qty in cart.items():
        product = Product.objects.filter(id=product_id).first()

        if product:
            subtotal = product.price * qty
            total += subtotal

            items.append({
                'product': product,
                'qty': qty,
                'subtotal': subtotal
            })

    request.session['total'] = total

    return render(request, 'store/cart.html', {
        'items': items,
        'total': total
    })


# 💳 CHECKOUT
def checkout(request):
    total = request.session.get('total', 0)
    return render(request, 'store/checkout.html', {'total': total})


# 💰 PAYMENT PAGE
def payment_page(request):
    total = request.session.get('total', 0)
    return render(request, 'store/payment.html', {'total': total})


# ✅ PAYMENT SUCCESS
def payment_success(request):

    if request.method == "POST":

        method = request.POST.get("method")

        # 💳 CARD
        if method == "card":
            card_number = request.POST.get("card_number", "")
            name = request.POST.get("name", "")

            if not card_number.isdigit() or len(card_number) != 16:
                return render(request, "store/payment.html", {
                    "total": request.session.get("total", 0),
                    "error": "❌ Invalid Card Number (16 digits required)"
                })

            if not re.match(r"^[A-Za-z ]+$", name):
                return render(request, "store/payment.html", {
                    "total": request.session.get("total", 0),
                    "error": "❌ Invalid Name"
                })

        # 💰 UPI
        elif method == "upi":
            upi = request.POST.get("upi", "")

            if "@" not in upi:
                return render(request, "store/payment.html", {
                    "total": request.session.get("total", 0),
                    "error": "❌ Invalid UPI ID"
                })

        # ✅ SUCCESS
        request.session['paid'] = True
        request.session['cart'] = {}
        request.session.modified = True

        return render(request, "store/success.html")

    return redirect("payment_page")