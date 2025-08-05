from django.urls import path
from . import views
from django.contrib import admin

urlpatterns = [
    path('', views.home, name='home'),
    path('add-to-cart/<str:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('clear-cart/', views.clear_cart, name='clear_cart'),
    #path('checkout/', views.checkout_view, name='checkout'),
    path('admin/', admin.site.urls),





    path('cart/', views.cart_view, name='cart'),
    path('update-cart/<str:product_id>/<str:action>/', views.update_quantity, name='update_quantity'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),

]

