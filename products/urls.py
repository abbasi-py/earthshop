from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    # Categories
    path('add-category/', views.add_category, name='add_category'),
    path('categories/', views.category_list, name='category_list'),
    path("", views.product_list, name="list"), 
    # Products
    path('add-product/', views.add_product, name='add_product'),
    path('list/', views.product_list, name='product_list'),
    path('update/<int:pk>/', views.update_product, name='update_product'),
    path('delete/<int:pk>/', views.delete_product, name='delete_product'),
]
