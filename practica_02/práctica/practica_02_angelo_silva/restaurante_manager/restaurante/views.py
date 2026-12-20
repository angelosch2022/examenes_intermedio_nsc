from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Pedido, Plato
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView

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