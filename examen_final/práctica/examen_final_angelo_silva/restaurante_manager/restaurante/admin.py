from django.contrib import admin
from .models import Mesero, Plato, Comensal, Pedido

# Register your models here.
@admin.register(Mesero)
class MeseroAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'nacionalidad', 'edad')
    search_fields = ('nombre', )
    list_filter = ('nacionalidad',)

@admin.register(Plato)
class PlatoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio')
    search_fields = ('nombre', )
    ordering = ('precio', )

@admin.register(Comensal)
class ComensalAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'dni')
    search_fields = ('nombre', 'dni')

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('fecha', 'comensal', 'mesero', 'plato')
    