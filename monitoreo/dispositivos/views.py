from django.shortcuts import render
from .models import Empleado, Producto, Venta

def inicio(request):
    return render(request, "inicio.html")

def lista_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, "empleados.html", {"empleados": empleados})

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, "productos.html", {"productos": productos})

def resumen_ventas(request):
    ventas = Venta.objects.all()
    return render(request, "ventas.html", {"ventas": ventas})
