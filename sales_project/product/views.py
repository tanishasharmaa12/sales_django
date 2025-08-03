from django.shortcuts import render, redirect
from .models import Product, Order, Bill
from customer.models import Customer

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

def product_create(request):
    if request.method == 'POST':
        name = request.POST['name']
        price = request.POST['price']
        Product.objects.create(name=name, price=price)
        return redirect('product-list')
    return render(request, 'product_form.html')

def order_list(request):
    orders = Order.objects.all()
    return render(request, 'product/order_list.html', {'orders': orders})

def order_create(request):
    customers = Customer.objects.all()
    products = Product.objects.all()
    if request.method == 'POST':
        customer_id = request.POST['customer']
        product_id = request.POST['product']
        quantity = request.POST['quantity']
        Order.objects.create(
            customer_id=customer_id,
            product_id=product_id,
            quantity=quantity
        )
        return redirect('order-list')
    return render(request, 'order_form.html', {
        'customers': customers,
        'products': products
    })
    

def bill_create(request):           #to create bill
    customers = Customer.objects.all()
    products = Product.objects.all()

    if request.method == 'POST':
        customer_id = request.POST.get('customer')

        if not customer_id:
            return render(request, 'bill_form.html', {
                'customers': customers,
                'products': products,
                'error': 'Please select a customer.'
            })

        try:
            customer = Customer.objects.get(id=customer_id)
        except Customer.DoesNotExist:
            return render(request, 'bill_form.html', {
                'customers': customers,
                'products': products,
                'error': 'Selected customer does not exist.'
            })

        order_ids = []
        for product in products:
            qty_str = request.POST.get(f'qty_{product.id}')
            try:
                qty = int(qty_str)
            except (TypeError, ValueError):
                qty = 0

            if qty > 0:
                order = Order.objects.create(product=product, quantity=qty)
                order_ids.append(order.id)

        if order_ids:
            bill = Bill.objects.create(customer=customer)
            bill.orders.set(Order.objects.filter(id__in=order_ids))
            return redirect('bill-list')  # Ensure this URL/view exists

        return render(request, 'bill_form.html', {
            'customers': customers,
            'products': products,
            'error': 'Please select at least one product with quantity > 0.'
        })

    return render(request, 'bill_form.html', {'customers': customers, 'products': products})

def bill_list(request):
    bills = Bill.objects.all().order_by('-date')
    return render(request, 'bill_list.html', {'bills': bills})
  
