from django.db import models

class User(models.Model):
    uid = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=15)

    class Meta:
        db_table = 'user'

class PetEssential(models.Model):
    CATEGORY_CHOICES = [
        ('Food', 'Food & Nutrition'),
        ('Toys', 'Toys & Entertainment'),
        ('Grooming', 'Grooming & Care'),
        ('Accessories', 'Beds & Accessories'),
    ]
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=50)
    image = models.ImageField(upload_to='essentials/', null=True, blank=True) 
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Food')

    def __str__(self):
        return self.name