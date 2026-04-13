from django.urls import path
from . import views

urlpatterns = [
    # 🏠 Home page
    path('', views.home, name='home'),

    # 🛒 Cart actions
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('remove-from-cart/<int:id>/', views.remove_from_cart, name='remove_from_cart'),

    # 🧺 Cart page
    path('cart/', views.cart, name='cart'),

    # 💳 Checkout & Payment
    path('checkout/', views.checkout, name='checkout'),
    path('payment/', views.payment_page, name='payment_page'),
    path('payment-success/', views.payment_success, name='payment_success'),
]