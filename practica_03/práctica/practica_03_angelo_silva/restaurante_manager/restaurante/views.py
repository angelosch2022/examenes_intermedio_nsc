from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from .serializers import MeseroSerializer, PlatoSerializer
from .models import Mesero, Pedido, Plato
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView

from .forms import MeseroForm

from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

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


#Examen práctico - parte 2
#2.a
def estadisticas_pedidos(request):
    platos = Plato.objects.filter(precio__gt=20).order_by('-precio')
    pedidos = Pedido.objects.filter(mesero__nacionalidad='Peruana')
    total_pedidos = pedidos.count()
    return render(request, 'pedidos/estadisticas_pedidos.html', context={'platos': platos, 'pedidos': pedidos, 'total_pedidos': total_pedidos})

#2.b
class ListaPedidosView(ListView):
    model = Pedido
    template_name = 'pedidos/lista_pedidos_vc.html'
    ordering = ['-fecha']

#2.c
class DetallePedidoView(DetailView):
    model = Pedido
    template_name = 'pedidos/detalle_pedido_vc.html'
    context_object_name = 'pedido'

#2.d
class RegistroPedidoView(CreateView):
    model = Pedido
    fields = ['fecha', 'comensal', 'mesero', 'plato']
    template_name = 'pedidos/create_pedido_vc.html'
    success_url = reverse_lazy('lista_pedidos_vc')
    #estilos 
    def get_context_data(self, **kwargs): #para darlestilo a los campos del formulario
        context = super().get_context_data(**kwargs)
        context['form'].fields['fecha'].widget.attrs.update({'class': 'form-control'})
        context['form'].fields['comensal'].widget.attrs.update({'class': 'form-control'})
        context['form'].fields['mesero'].widget.attrs.update({'class': 'form-control'})
        context['form'].fields['plato'].widget.attrs.update({'class': 'form-control'})
        return context

#2.e
class ActualizarPedidoView(UpdateView):
    model = Pedido
    fields = ['fecha', 'comensal', 'mesero', 'plato']
    template_name = 'pedidos/update_pedido_vc.html'
    success_url = reverse_lazy('lista_pedidos_vc')

    def get_context_data(self, **kwargs): #para darlestilo a los campos del formulario
        context = super().get_context_data(**kwargs)
        context['form'].fields['fecha'].widget.attrs.update({'class': 'form-control'})
        context['form'].fields['comensal'].widget.attrs.update({'class': 'form-control'})
        context['form'].fields['mesero'].widget.attrs.update({'class': 'form-control'})
        context['form'].fields['plato'].widget.attrs.update({'class': 'form-control'})
        return context

#2.f
"""f) Eliminación mediante DeleteView (2 ptos.) Implementar una vista que permita eliminar un pedido
existente. Mostrar previamente una plantilla de confirmación con opciones para confirmar o cancelar
la operación. Al confirmar, eliminar el pedido y retornar al listado; al cancelar, regresar sin eliminarlo.
Ejemplo de confirmación: ¿Está seguro de que desea eliminar el pedido N.º 003 del comensal
Carlos?
Confirmar eliminación || Cancelar"""

class EliminarPedidoView(DeleteView):
    model = Pedido
    template_name = 'pedidos/delete_pedido_vc.html'
    success_url = reverse_lazy('lista_pedidos_vc')
    def get_context_data(self, **kwargs): #par obtener el pedido para mostraerlo al eliminar
        context = super().get_context_data(**kwargs)
        context['pedido'] = self.object
        return context


""" ************** EXAMEN FINAL ***************"""
"""1. """
def meseros_mayores_25(request):
    meseros = Mesero.objects.filter(edad__gt=25).order_by('edad')
    serializer = MeseroSerializer(meseros, many=True)
    return JsonResponse(serializer.data, safe=False)

def platos_precio_mayor_50(request):
    platos = Plato.objects.filter(precio__gte=50).order_by('-precio')
    serializer = PlatoSerializer(platos, many=True)
    return JsonResponse(serializer.data, safe=False)

"""2. Implementar las vistas, URLs y plantillas correspondientes para el modelo Mesero:
• Registrar un nuevo mesero.
• Listar únicamente los meseros de nacionalidad peruana
• Actualizar los datos de un mesero
• Eliminar un mesero mediante una pantalla de confirmación"""
class MeserosPeruanosListView(ListView):
    model = Mesero
    template_name = 'meseros/listar_meseros_peruanos.html'
    context_object_name = 'meseros'

    def get_queryset(self):
        return Mesero.objects.filter(nacionalidad='Peruana')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total'] = self.get_queryset().count()
        return context

class MeseroDetailView(DetailView):
    model = Mesero
    template_name = 'meseros/detalle_mesero.html'

class MeseroCreateView(CreateView):
    model = Mesero
    form_class = MeseroForm
    template_name = 'meseros/registrar_mesero.html'
    success_url = reverse_lazy('listar_meseros_peruanos')

class MeseroUpdateView(UpdateView):
    model = Mesero
    form_class = MeseroForm
    template_name = 'meseros/actualizar_mesero.html'
    success_url = reverse_lazy('listar_meseros_peruanos')

class MeseroDeleteView(DeleteView):
    model = Mesero
    template_name = 'meseros/eliminar_mesero.html'
    success_url = reverse_lazy('listar_meseros_peruanos')
    def get_context_data(self, **kwargs): #para obtener el mesero para mostrarlo al eliminar
        context = super().get_context_data(**kwargs)
        context['mesero'] = self.object
        return context


"""5."""
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def api_registrar_mesero(request):
    if request.method == 'GET':
        meseros = Mesero.objects.all()
        serializer = MeseroSerializer(meseros, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = MeseroSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    return Response({'error': 'Método no permitido'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def api_det_act_elim_mesero(request, pk):
    try:
        mesero = Mesero.objects.get(pk=pk)
    except Mesero.DoesNotExist:
        return Response({'error': 'Mesero no encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = MeseroSerializer(mesero)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = MeseroSerializer(mesero, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        mesero.delete()
        return Response({"mensaje": "Mesero eliminado"}, status=status.HTTP_204_NO_CONTENT)
    
    return Response({'error': 'Método no permitido'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
