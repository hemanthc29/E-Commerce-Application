from django.urls import path
from . import views

urlpatterns = [
    # Customer APIs
    path('customers/add/', views.add_customer, name='add_customer'),
    path('customers/', views.get_customers, name='get_customers'),
    path('customers/update/<int:id>/', views.update_customer, name='update_customer'),
    path('customers/delete/<int:id>/', views.delete_customer, name='delete_customer'),

    # Category APIs
    path('categories/add/', views.add_category, name='add_category'),
    path('categories/', views.get_categories, name='get_categories'),
    path('categories/update/<int:id>/', views.update_category, name='update_category'),
    path('categories/delete/<int:id>/', views.delete_category, name='delete_category'),

    # Product APIs
    path('products/add/', views.add_product, name='add_product'),
    path('products/', views.get_products, name='get_products'),
    path('products/update/<int:id>/', views.update_product, name='update_product'),
    path('products/delete/<int:id>/', views.delete_product, name='delete_product'),

    # Shopping Cart APIs
    path('cart/add/', views.add_cart, name='add_cart'),
    path('cart/', views.get_cart, name='get_cart'),
    path('cart/update/<int:id>/', views.update_cart, name='update_cart'),
    path('cart/delete/<int:id>/', views.delete_cart, name='delete_cart'),

    # Order APIs
    path('orders/add/', views.add_order, name='add_order'),
    path('orders/', views.get_orders, name='get_orders'),
    path('orders/update/<int:id>/', views.update_order, name='update_order'),
    path('orders/delete/<int:id>/', views.delete_order, name='delete_order'),
]
