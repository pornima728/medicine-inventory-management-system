from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('medicines/', views.medicine_list, name='medicine_list'),
    path('billing/', views.create_bill, name='billing'),
    path('invoice/<int:bill_id>/', views.invoice, name='invoice'),
    path('monthly-report/', views.monthly_sales_report, name='monthly_report'),
    path('expiry-report/', views.expiry_report, name='expiry_report'),
    path('patient-report/', views.patient_wise_report, name='patient_report'),
    path('logout/', views.logout_view, name='logout'),



]
