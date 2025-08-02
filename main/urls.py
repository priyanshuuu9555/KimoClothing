from django.urls import path
from . import views

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),

    # Category Pages
    path('men/', views.men_products, name='men'),
    path('women/', views.women_products, name='women'),
    path('kids/', views.kids_products, name='kids'),

    # Product Selection & Flow
    path('cart/<int:product_id>/', views.cart_view, name='cart'),
    path('address/', views.address_view, name='address'),
    path('payment/', views.payment_view, name='payment'),

    # Authentication
    path('account/', views.account_login_register, name='account'),  # Use this for login/register
    path('logout/', views.logout_view, name='logout'),

    # Profile (after login)
    path('profile/', views.account_profile_view, name='profile'),
]
