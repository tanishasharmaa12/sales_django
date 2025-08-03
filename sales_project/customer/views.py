from django.shortcuts import render, redirect
from .models import Customer

def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'customer_list.html', {'customers': customers})

def customer_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')

        if name and email:
            Customer.objects.create(name=name, email=email)
            return redirect('customer-list')
    
    return render(request, 'customer_form.html')


