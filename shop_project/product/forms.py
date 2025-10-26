from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'image', 'quantity']
        labels = {
            'name': 'product name',
            'price': 'product price',
            'image': 'product image',
            'quantity': 'in stock',
        }
        help_texts = {
            'name': 'Enter the product name',
            'price': 'Price in EGP',
            'quantity': 'Quantity',
        }

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price <= 0:
            raise forms.ValidationError('Price must be a positive number')
        return price
