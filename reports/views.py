from django.shortcuts import render
from django.utils import timezone
import datetime

def index(request):
    return render(request, 'reports/index.html')

def monthly_report(request):
    return render(request, 'reports/sales_report.html')



def sales_report(request):
    # Example sales data
    months = ["January", "February", "March", "April", "May", "June", "July"]
    sales = [-40, 60, 40, -20, -60, -30, 45]

    context = {
        "months": months,
        "sales": sales
    }
    return render(request, "reports/sales_report.html", context)




def sales_report2(request):
    months = ["January", "February", "March", "April", "May", "June", "July", "August"]
    dataset1 = [-40, 60, 30, 80, -20, 90, -10, 40]  # Example sales for Dataset 1
    dataset2 = [80, 70, -50, 60, 55, -30, -70, -5]  # Example sales for Dataset 2

    context = {
        "months": months,
        "dataset1": dataset1,
        "dataset2": dataset2,
    }
    return render(request, "reports/sales_report2.html", context)
