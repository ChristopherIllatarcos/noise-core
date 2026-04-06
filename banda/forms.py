from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import Pedido

class RegistroForm(forms.Form):
    # Definimos los campos que tienes en el HTML para que Django los valide
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput)

    # Validación de que las claves sean iguales
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm and password != password_confirm:
            raise ValidationError("Las claves no coinciden en el ritual.")
        
        return cleaned_data

    # Guardar el usuario (El "Pacto")
    def save(self):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )
        return user
    

class CheckoutForm(forms.ModelForm):
    # Definimos las opciones de tallas para el menú desplegable
    OPCIONES_TALLA = [
        ('', 'Selecciona tu talla (Si compras Merch)'),
        ('S', 'S'),
        ('M', 'M'),
        ('L', 'L'),
        ('XL', 'XL'),
        ('XXL', 'XXL'),
        ('CD', 'Solo CDs (No aplica talla)'),
    ]

    # Agregamos el campo talla explícitamente para controlar el Select
    talla = forms.ChoiceField(
        choices=OPCIONES_TALLA,
        required=False, # False por si solo compran CDs
        label="Talla de la prenda"
    )

    class Meta:
        model = Pedido
        # Agregamos 'region' y 'talla' a la lista
        fields = ['nombre_completo', 'rut', 'email', 'telefono', 'direccion', 'comuna', 'region', 'talla']
        
        widgets = {
            'nombre_completo': forms.TextInput(attrs={'placeholder': 'Nombre y Apellido'}),
            'rut': forms.TextInput(attrs={'placeholder': '12.345.678-9'}),
            'email': forms.EmailInput(attrs={'placeholder': 'tu@email.com'}),
            'telefono': forms.TextInput(attrs={'placeholder': '+569...'}),
            'direccion': forms.TextInput(attrs={'placeholder': 'Calle, número, depto'}),
            'comuna': forms.TextInput(attrs={'placeholder': 'Comuna'}),
            'region': forms.TextInput(attrs={'placeholder': 'Región'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Este bucle aplica el estilo Noise Core a TODOS los campos, incluido el nuevo de talla
        for field in self.fields:
            self.fields[field].widget.attrs.update({
                'style': 'width: 100%; background: #000; border: 1px solid #444; color: white; padding: 10px; margin-bottom: 10px; border-radius: 0;',
            })