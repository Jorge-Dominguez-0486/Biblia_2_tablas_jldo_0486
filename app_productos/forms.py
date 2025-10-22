from django import forms
from .models import ProductoGlobal

class ProductoForm(forms.ModelForm):
    class Meta:
        model = ProductoGlobal
        
        # --- ACTUALIZACIÓN: AÑADIR 'foto_producto' ---
        fields = ['isbn', 'nombre', 'idioma', 'precio_base_usd', 'tipo_producto', 'editorial_id', 'foto_producto']
        # --- FIN DE LA ACTUALIZACIÓN ---
        
        widgets = {
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'idioma': forms.TextInput(attrs={'class': 'form-control'}),
            'precio_base_usd': forms.NumberInput(attrs={'class': 'form-control'}),
            'tipo_producto': forms.TextInput(attrs={'class': 'form-control'}),
            'editorial_id': forms.NumberInput(attrs={'class': 'form-control'}),
            
            # --- ACTUALIZACIÓN: AÑADIR WIDGET PARA FOTO ---
            'foto_producto': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            # --- FIN DE LA ACTUALIZACIÓN ---
        }