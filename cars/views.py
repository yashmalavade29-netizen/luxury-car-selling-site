from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Q
from .models import Car
from .forms import CarForm

def home(request):
    featured_cars = Car.objects.filter(is_featured=True, is_sold=False)[:6]
    all_cars = Car.objects.filter(is_sold=False)
    brands = Car.objects.values_list('brand', flat=True).distinct()
    return render(request, 'cars/home.html', {
        'featured_cars': featured_cars,
        'all_cars': all_cars,
        'brands': brands,
        'total_cars': all_cars.count(),
    })

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    related = Car.objects.filter(brand=car.brand, is_sold=False).exclude(pk=pk)[:3]
    return render(request, 'cars/car_detail.html', {'car': car, 'related': related})

def stock(request):
    cars = Car.objects.filter(is_sold=False)
    brand = request.GET.get('brand', '')
    fuel = request.GET.get('fuel', '')
    category = request.GET.get('category', '')
    search = request.GET.get('search', '')
    if brand: cars = cars.filter(brand__icontains=brand)
    if fuel: cars = cars.filter(fuel_type=fuel)
    if category: cars = cars.filter(category=category)
    if search: cars = cars.filter(Q(name__icontains=search) | Q(brand__icontains=search))
    brands = Car.objects.values_list('brand', flat=True).distinct()
    return render(request, 'cars/stock.html', {'cars': cars, 'brands': brands})

# ── CUSTOM ADMIN PANEL ──
@staff_member_required
def admin_dashboard(request):
    cars = Car.objects.all()
    return render(request, 'cars/admin_dashboard.html', {'cars': cars})

@staff_member_required
def car_add(request):
    form = CarForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Car added successfully!')
        return redirect('admin_dashboard')
    return render(request, 'cars/car_form.html', {'form': form, 'title': 'Add New Car'})

@staff_member_required
def car_edit(request, pk):
    car = get_object_or_404(Car, pk=pk)
    form = CarForm(request.POST or None, request.FILES or None, instance=car)
    if form.is_valid():
        form.save()
        messages.success(request, 'Car updated successfully!')
        return redirect('admin_dashboard')
    return render(request, 'cars/car_form.html', {'form': form, 'title': f'Edit {car}', 'car': car})

@staff_member_required
def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        car.delete()
        messages.success(request, 'Car deleted.')
        return redirect('admin_dashboard')
    return render(request, 'cars/car_confirm_delete.html', {'car': car})
