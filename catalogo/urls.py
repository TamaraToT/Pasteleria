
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

    # API REST pública
    path(
        'api/lineas/',
        views.LineaAPIList.as_view(),
        name='api_lineas'
    ),

    path(
        'api/productos/',
        views.ProductoAPIList.as_view(),
        name='api_productos'
    ),

    path(
        'api/productos/<int:pk>/',
        views.ProductoAPIDetail.as_view(),
        name='api_producto_detalle'
    ),
    path('api/encargos/', views.EncargoAPIList.as_view(), name='api_encargos'),
    path('api/encargos/<int:pk>/', views.EncargoAPIDetail.as_view(), name='api_encargo_detalle'),
]
