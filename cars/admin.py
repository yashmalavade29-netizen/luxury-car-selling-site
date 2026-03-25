from django.contrib import admin
from .models import Car

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['brand', 'name', 'year', 'price', 'km_run', 'fuel_type', 'is_featured', 'is_sold']
    list_filter = ['brand', 'fuel_type', 'category', 'is_featured', 'is_sold']
    search_fields = ['name', 'brand']
    list_editable = ['is_featured', 'is_sold']
