from django.db import models

# Create your models here.
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100, help_text="product name")
    price = models.DecimalField(max_digits=8, decimal_places=2, help_text="price")
    image = models.ImageField(upload_to='products/', help_text="product image")
    quantity = models.PositiveIntegerField(help_text="in stock")

    def __str__(self):
        return self.name
