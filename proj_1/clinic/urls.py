from django.urls import path
from clinic import views


urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('employees/', views.employees_list, name='employees'),
    path('clients/', views.clients_list, name='clients'),
    path('products/', views.products_list, name='products'),
    path('procedures/', views.procedures_list, name='procedures'),
    path('orders/', views.orders_list, name='orders'),
    path('add/product/', views.add_product, name='add_product'),
    path('edit_product/<int:product_id>/', views.edit_product, name='edit_product'),
    path('delete/product/<int:product_id>/', views.delete_product, name='delete_product'),
]