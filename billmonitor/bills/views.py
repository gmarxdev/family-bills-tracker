from django.shortcuts import render, redirect, get_object_or_404
from .models import Bill
from .forms import BillForm
from django.db.models import Sum
from django.db.models.functions import TruncMonth, TruncYear

def home(request):
    water_bills = Bill.objects.filter(bill_type='Water').order_by('-year', '-month')[:5]
    electricity_bills = Bill.objects.filter(bill_type='Electricity').order_by('-year', '-month')[:5]
    
    return render(request, 'bills/home.html', {
        'water_bills': water_bills,
        'electricity_bills': electricity_bills
    })

def all_bills(request):
    bills = Bill.objects.all().order_by('-year', '-month')
    return render(request, 'all_bills.html', {'bills': bills})

def add_bill(request):
    if request.method == 'POST':
        form = BillForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BillForm()
    return render(request, 'add_bill.html', {'form': form})

def edit_bill(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    if request.method == 'POST':
        form = BillForm(request.POST, instance=bill)
        if form.is_valid():
            form.save()
            return redirect('all_bills')
    else:
        form = BillForm(instance=bill)
    return render(request, 'edit_bill.html', {'form': form})

def delete_bill(request, bill_id):
    bill = get_object_or_404(Bill, id=bill_id)
    if request.method == 'POST':
        bill.delete()
        return redirect('all_bills')
    return render(request, 'delete_bill.html', {'bill': bill})

def view_bills(request):
    electricity_bills = Bill.objects.filter(bill_type='Electricity').order_by('-year', '-month')
    water_bills = Bill.objects.filter(bill_type='Water').order_by('-year', '-month')

    return render(request, 'bills/view_bills.html', {
        'electricity_bills': electricity_bills,
        'water_bills': water_bills,
    })