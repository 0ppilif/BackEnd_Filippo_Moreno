from django.contrib import admin
from django.urls import path
from dispositivos import views   # 👈 para poder acceder a las otras vistas además de inicio

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name="inicio"),  # 👈 mantuve tu vista inicio con un name opcional

    # 👉 Rutas del PPT
    path("empleados/", views.lista_empleados, name="empleados"),
    path("productos/", views.lista_productos, name="productos"),
    path("ventas/", views.resumen_ventas, name="ventas"),
]
