from django.shortcuts import render, redirect, get_object_or_404
from clinic.models import Employee, Client, Product, Procedure, Order
from clinic.forms import ProductForm
from django.contrib import messages

def dashboard(request):
    return render(request, "clinic/dashboard.html")

def employees_list(request):
    employees = Employee.objects.all()
    return render(request, "clinic/employees.html", {"employees": employees})

def clients_list(request):
    clients = Client.objects.all()
    return render(request, "clinic/clients.html", {"clients": clients})


def products_list(request):
    products = Product.objects.all()
    return render(request, "clinic/products.html", {"products": products})

def procedures_list(request):
    procedures = Procedure.objects.all()
    return render(request, "clinic/procedures.html", {"procedures": procedures})

def orders_list(request):
    orders = Order.objects.all()
    return render(request, "clinic/orders.html", {"orders": orders})
    
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Product successfully added!")
    else:
        form = ProductForm()

    return render(request, "clinic/add_product.html", {"form": form})

def edit_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            messages.success(request, "Product successfully updated!")
            return redirect('products')

    else:
        form = ProductForm(instance=product)

    return render(request, "clinic/edit_product.html", {"form": form})

def delete_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == "POST":
        product.delete()
        messages.success(request, "Product successfully deleted!")
        return redirect('products')
    return render(request, "clinic/delete_product.html", {"product": product})