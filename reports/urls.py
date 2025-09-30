from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.index, name='list'),
    # path('monthly/', views.monthly_report, name='monthly'),
    path("sales-report/", views.sales_report, name="sales_report"),
    path("sales-report2/", views.sales_report2, name="sales_report2"),
]