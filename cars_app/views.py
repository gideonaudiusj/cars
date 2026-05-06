from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Car, Customer, Sale
from .forms import CarForm, CustomerForm, SaleForm

from django.db.models import Q

def home(request):
    cars = Car.objects.filter(quantity__gt=0, status='published')
    query = request.GET.get('q')
    brand = request.GET.get('brand')
    fuel_type = request.GET.get('fuel_type')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if query:
        cars = cars.filter(Q(make__icontains=query) | Q(model__icontains=query))
    if brand:
        cars = cars.filter(make__iexact=brand)
    if fuel_type:
        cars = cars.filter(fuel_type=fuel_type)
    if min_price:
        cars = cars.filter(price__gte=min_price)
    if max_price:
        cars = cars.filter(price__lte=max_price)

    brands = Car.objects.filter(status='published').values_list('make', flat=True).distinct()
    fuel_types = Car.objects.filter(status='published').values_list('fuel_type', flat=True).distinct()

    return render(request, 'cars_app/home.html', {
        'cars': cars,
        'brands': brands,
        'fuel_types': fuel_types,
        'query': query,
        'selected_brand': brand,
        'selected_fuel': fuel_type,
        'min_price': min_price,
        'max_price': max_price,
    })

def car_list(request):
    cars = Car.objects.all()
    return render(request, 'cars_app/car_list.html', {'cars': cars})

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'cars_app/car_detail.html', {'car': car})

@login_required
def car_create(request):
    if request.method == 'POST':
        form = CarForm(request.POST)
        if form.is_valid():
            car = form.save(commit=False)
            if 'publish' in request.POST:
                car.status = 'published'
            else:
                car.status = 'draft'
            car.save()
            return redirect('car_list')
    else:
        form = CarForm()
    return render(request, 'cars_app/car_form.html', {'form': form})

@login_required
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'cars_app/customer_list.html', {'customers': customers})

@login_required
def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_list')
    else:
        form = CustomerForm()
    return render(request, 'cars_app/customer_form.html', {'form': form})

@login_required
def sale_list(request):
    sales = Sale.objects.all()
    return render(request, 'cars_app/sale_list.html', {'sales': sales})

@login_required
def sale_create(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            car = form.cleaned_data['car']
            if car.quantity > 0:
                sale = form.save()
                # Reduce quantity
                car.quantity -= 1
                car.save()
                return redirect('sale_list')
            else:
                form.add_error('car', 'This car is out of stock.')
    else:
        form = SaleForm()
    return render(request, 'cars_app/sale_form.html', {'form': form})
