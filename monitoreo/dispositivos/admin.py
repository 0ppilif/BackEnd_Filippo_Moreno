from django.contrib import admin
from .models import Categoria, Dispositivo, Medicion, Producto, Cliente, Venta, LineaVenta

#Registro basico (todas las tablas en el panel)
admin.site.register([Categoria, Medicion])

#Registro avanzado para Dispositivo
@admin.register(Dispositivo)
class DispositivoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "consumo_maximo", "estado", "categoria")
    list_filter = ("estado", "categoria") #filtro lateral
search_fields = ("nombre")              #Buscador por nombre

admin.site.register(Categoria)
admin.site.register(Producto)
admin.site.register(Cliente)
admin.site.register(Venta)
admin.site.register(LineaVenta)

