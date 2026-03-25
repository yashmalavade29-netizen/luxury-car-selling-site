from django.db import models

FUEL_CHOICES = [('Petrol', 'Petrol'), ('Diesel', 'Diesel'), ('Electric', 'Electric'), ('Hybrid', 'Hybrid')]
CATEGORY_CHOICES = [('Sedan', 'Sedan'), ('SUV', 'SUV'), ('Sports', 'Sports Car'), ('Coupe', 'Coupe'), ('Convertible', 'Convertible'), ('Hatchback', 'Hatchback')]
TRANSMISSION_CHOICES = [('Automatic', 'Automatic'), ('Manual', 'Manual')]

class Car(models.Model):
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=12, decimal_places=0)
    km_run = models.IntegerField()
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, default='Petrol')
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES, default='Automatic')
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='Sedan')
    seats = models.IntegerField(default=5)
    doors = models.IntegerField(default=4)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='cars/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_sold = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} {self.name} ({self.year})"

    class Meta:
        ordering = ['-created_at']
