from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['product', 'product_quantity', 'address']
        labels = {
            'product':'Chose product',
            'product_quantity': 'Required Quantity',
            'address': 'Address',
        }
        help_texts = {
            'product_quantity': 'Required quantity shouldn\'t be more than the avilable',
        }

    def clean(self):
        cleaned_data = super().clean()
        product = cleaned_data.get('product')
        quantity = cleaned_data.get('product_quantity')

        if product and quantity:
            if quantity > product.quantity:
                raise forms.ValidationError(
                    f"Required quantity ({quantity}) more then the available ({product.quantity})."
                )
        return cleaned_data
