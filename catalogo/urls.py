from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    path(
        'producto/<int:id>/',
        views.detalle_producto,
        name='detalle_producto'
    ),

    path(
        'producto/<int:id>/encargar/',
        views.crear_encargo,
        name='crear_encargo'
    ),

    path(
        'comprobante/<uuid:codigo>/',
        views.comprobante,
        name='comprobante'
    ),
    path('registro/', views.registro, name='registro'),

    path('ingresar/', views.ingresar, name='ingresar'),

    path('salir/', views.salir, name='salir'),

    path(
    'mis-encargos/',
    views.mis_encargos,
    name='mis_encargos'
),
]
