from django import forms
from .models import Car, Customer, Sale

class CarForm(forms.ModelForm):
    image_1 = forms.URLField(required=False, label='Image URL 1', widget=forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://'}))
    image_2 = forms.URLField(required=False, label='Image URL 2', widget=forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://'}))
    image_3 = forms.URLField(required=False, label='Image URL 3', widget=forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://'}))
    image_4 = forms.URLField(required=False, label='Image URL 4', widget=forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://'}))

    class Meta:
        model = Car
        fields = ['make', 'model', 'year', 'price', 'mileage', 'fuel_type', 'transmission', 'description', 'quantity']
        widgets = {
            'make': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Toyota'}),
            'model': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Camry'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '2024'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '45000'}),
            'mileage': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '10000'}),
            'fuel_type': forms.Select(attrs={'class': 'form-select'}),
            'transmission': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Premium condition, loaded with options.'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '5'}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)
        urls = [self.cleaned_data.get(f'image_{i}') for i in range(1, 5)]
        instance.image_urls = [url for url in urls if url]
        if commit:
            instance.save()
        return instance

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['first_name', 'last_name', 'email', 'phone', 'address']

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['car', 'customer', 'price_sold']