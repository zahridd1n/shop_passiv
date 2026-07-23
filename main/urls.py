from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'),
    path('detail/<int:product_id>/', views.product_detail, name='product_detail'),
    path('register/', views.register, name='register'),
    path('login/', views.log_in, name='login'),
    path('logout/', views.log_out, name='logout'),
    path('add-wishlist/<int:id>/', views.add_wishlist, name='add_wishlist'),
    path('delete-wishlist/<int:id>/', views.delete_wishlist, name='delete_wishlist'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('cart/', views.cart, name='cart'),
    path('add-cart/<int:id>/', views.add_to_cart, name='add_cart'),
    path('pilus/<int:id>/', views.cart_product_pilus, name='cart_product_pilus'),
    path('minus/<int:id>/', views.cart_product_minus, name='cart_product_minus'),
    path('delete/<int:id>/', views.cart_product_delete, name='cart_product_delete'),



]