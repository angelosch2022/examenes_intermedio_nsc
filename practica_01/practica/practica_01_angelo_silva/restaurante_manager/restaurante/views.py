from django.shortcuts import render
from .models import Plato

# Create your views here.
def index(request):
    return render(request, 'index.html')

def platos_list(request):
    data = [
        {
            'nombre': 'Ceviche de mariscos',
            'precio': 35.50
        },
        {
            'nombre': 'Lomo saltado',
            'precio': 29.90
        },
        {
            'nombre': 'Ají de gallina',
            'precio': 10.00
        },
        {
            'nombre': 'Ceviche de pollo',
            'precio': 11.00
        },
        {
            'nombre': 'Tiradito',
            'precio': 14.50
        },
        {
            'nombre': 'Anticuchos',
            'precio': 13.00
        },
        {
            'nombre': 'Papa a la huancaína',
            'precio': 9.50
        }
    ]
    return render(request, 'platos_list.html', {'data': data})