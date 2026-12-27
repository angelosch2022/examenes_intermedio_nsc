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

    #EXAMEN FINAL
    path('meseros_mayores_25/', views.meseros_mayores_25, name='meseros_mayores_25'),
    path('platos_precio_mayor_50/', views.platos_precio_mayor_50, name='platos_precio_mayor_50'),

    path('listar_meseros_peruanos/', views.MeserosPeruanosListView.as_view(), name='listar_meseros_peruanos'),
    path('detalle_mesero/<int:pk>/', views.MeseroDetailView.as_view(), name='detalle_mesero'),
    path('registrar_mesero/', views.MeseroCreateView.as_view(), name='registrar_mesero'),
    path('actualizar_mesero/<int:pk>/', views.MeseroUpdateView.as_view(), name='actualizar_mesero'),
    path('eliminar_mesero/<int:pk>/', views.MeseroDeleteView.as_view(), name='eliminar_mesero'),

    path('api/meseros/', views.api_registrar_mesero, name='api_registrar_mesero'),
    path('api/meseros/<int:pk>/', views.api_det_act_elim_mesero, name='api_det_act_elim_mesero'),
]