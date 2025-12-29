from django.shortcuts import render, redirect
from .models import Medicine, Patient, Bill, BillItem
from datetime import date, timedelta
from django.db.models import Sum
from django.contrib import messages
from django.contrib.auth import logout



def medicine_list(request):
    medicines = Medicine.objects.all()

    today = date.today()
    for med in medicines:
        # Expiry status
        if med.expiry_date < today:
            med.expiry_status = "Expired"
        elif med.expiry_date <= today + timedelta(days=30):
            med.expiry_status = "Near Expiry"
        else:
            med.expiry_status = "Safe"

        # Stock status
        if med.stock == 0:
            med.stock_status = "Out of Stock"
        elif med.stock <= 10:
            med.stock_status = "Low Stock"
        else:
            med.stock_status = "Available"

    return render(request, 'pharmacy/medicine_list.html', {'medicines': medicines})


def dashboard(request):
    total_medicines = Medicine.objects.count()

    expired = Medicine.objects.filter(expiry_date__lt=date.today()).count()
    near_expiry = Medicine.objects.filter(
        expiry_date__range=[date.today(), date.today() + timedelta(days=30)]
    ).count()

    low_stock = Medicine.objects.filter(stock__lte=10).count()

    context = {
        'total_medicines': total_medicines,
        'expired': expired,
        'near_expiry': near_expiry,
        'low_stock': low_stock,
    }

    return render(request, 'pharmacy/dashboard.html', context)


def create_bill(request):
    medicines = Medicine.objects.all()
    patients = Patient.objects.all()

    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        medicine_id = request.POST.get('medicine')
        quantity = int(request.POST.get('quantity'))

        patient = Patient.objects.get(id=patient_id)
        medicine = Medicine.objects.get(id=medicine_id)

        # ❌ Validation 1: Quantity check
        if quantity <= 0:
            messages.error(request, "Quantity must be greater than zero.")
            return redirect('billing')

        # ❌ Validation 2: Stock availability
        if quantity > medicine.stock:
            messages.error(
                request,
                f"Only {medicine.stock} units available for {medicine.name}."
            )
            return redirect('billing')

        # ❌ Validation 3: Expiry check
        if medicine.expiry_date < date.today():
            messages.error(
                request,
                f"{medicine.name} is expired and cannot be sold."
            )
            return redirect('billing')

        subtotal = medicine.price * quantity

        # ✅ Create Bill
        bill = Bill.objects.create(
            patient=patient,
            total_amount=subtotal
        )

        # ✅ Create Bill Item
        BillItem.objects.create(
            bill=bill,
            medicine=medicine,
            quantity=quantity,
            price=medicine.price,
            subtotal=subtotal
        )

        # ✅ Reduce stock
        medicine.stock -= quantity
        medicine.save()

        return redirect('invoice', bill_id=bill.id)

    return render(request, 'pharmacy/billing.html', {
        'patients': patients,
        'medicines': medicines
    })


def invoice(request, bill_id):
    bill = Bill.objects.get(id=bill_id)
    items = BillItem.objects.filter(bill=bill)

    return render(request, 'pharmacy/invoice.html', {
        'bill': bill,
        'items': items
    })


def monthly_sales_report(request):
    bills = []
    total_sales = 0

    if request.method == 'POST':
        month = int(request.POST.get('month'))

        bills = Bill.objects.filter(bill_date__month=month)
        total_sales = bills.aggregate(Sum('total_amount'))['total_amount__sum'] or 0

    return render(request, 'pharmacy/monthly_report.html', {
        'bills': bills,
        'total_sales': total_sales
    })


def expiry_report(request):
    today = date.today()
    near_limit = today + timedelta(days=30)

    expired_medicines = Medicine.objects.filter(expiry_date__lt=today)
    near_expiry_medicines = Medicine.objects.filter(
        expiry_date__range=[today, near_limit]
    )

    return render(request, 'pharmacy/expiry_report.html', {
        'expired_medicines': expired_medicines,
        'near_expiry_medicines': near_expiry_medicines
    })


def patient_wise_report(request):
    patients = Patient.objects.all()
    bills = []
    total_amount = 0

    if request.method == 'POST':
        patient_id = request.POST.get('patient')
        bills = Bill.objects.filter(patient_id=patient_id)
        total_amount = bills.aggregate(Sum('total_amount'))['total_amount__sum'] or 0

    return render(request, 'pharmacy/patient_report.html', {
        'patients': patients,
        'bills': bills,
        'total_amount': total_amount
    })


def logout_view(request):
    logout(request)
    return redirect('/admin/login/')




