from django import forms
from clinic.models import Product  

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["product_name", "quantity", "price_per_item"]