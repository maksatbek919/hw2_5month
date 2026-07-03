from django import forms
from .models import Product, ProductImage

class ProductForm(forms.ModelForm):
    # Дополнительное поле для загрузки нескольких картинок
    images = forms.ImageField(
        widget=forms.ClearableFileInput(attrs={'multiple': True}),
        required=False,
        label="Фотографии продукта"
    )

    class Meta:
        model = Product
        fields = ['name', 'description', 'category', 'price', 'images']