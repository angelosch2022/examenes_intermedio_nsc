from django.urls import path
from . import views

urlpatterns = [
    path('platos_list/', views.platos_list, name='platos_list'),
    path('estadisticas_pedidos/', views.estadisticas_pedidos, name='estadisticas_pedidos'),
    path('lista_pedidos_vc/', views.ListaPedidosView.as_view(), name='lista_pedidos_vc'),
    path('detalle_pedido_vc/<int:pk>/', views.DetallePedidoView.as_view(), name='detalle_pedido_vc'),
    path('create_pedido_vc/', views.RegistroPedidoView.as_view(), name='create_pedido_vc'),
    path('update_pedido_vc/<int:pk>/', views.ActualizarPedidoView.as_view(), name='update_pedido_vc'),
    path('delete_pedido_vc/<int:pk>/', views.EliminarPedidoView.as_view(), name='delete_pedido_vc'),
]