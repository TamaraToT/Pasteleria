
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme

from .models import Linea, Producto, Encargo
from .forms import EncargoForm, RegistroForm

from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .serializers import (
    LineaSerializer,
    ProductoSerializer,
    EncargoSerializer,
    ProductoActualizarSerializer
)
from .models import Linea, Producto


def inicio(request):
    productos = Producto.objects.filter(disponible=True)
    lineas = Linea.objects.all()

    buscar = request.GET.get('buscar')
    linea_id = request.GET.get('linea')

    if buscar:
        productos = productos.filter(nombre__icontains=buscar)

    if linea_id:
        productos = productos.filter(linea_id=linea_id)

    return render(request, 'inicio.html', {
        'productos': productos,
        'lineas': lineas
    })


def detalle_producto(request, id):
    producto = get_object_or_404(
        Producto,
        id=id,
        disponible=True
    )

    return render(request, 'detalle.html', {
        'producto': producto
    })


@login_required(login_url='ingresar')
def crear_encargo(request, id):
    producto = get_object_or_404(
        Producto,
        id=id,
        disponible=True
    )

    if producto.stock <= 0:
        return redirect(
            'detalle_producto',
            id=producto.id
        )

    if request.method == 'POST':
        formulario = EncargoForm(
            request.POST,
            producto=producto
        )

        if formulario.is_valid():
            encargo = formulario.save(commit=False)

            encargo.producto = producto
            encargo.usuario = request.user
            encargo.nombre_cliente = (
                request.user.first_name or request.user.username
            )
            encargo.correo = request.user.email

            if encargo.cantidad > producto.stock:
                formulario.add_error(
                    'cantidad',
                    f'Solo quedan {producto.stock} unidades disponibles.'
                )
            else:
                producto.stock -= encargo.cantidad
                producto.save()

                encargo.save()

                return redirect(
                    'comprobante',
                    codigo=encargo.codigo
                )

    else:
        formulario = EncargoForm(producto=producto)

    return render(request, 'encargo.html', {
        'formulario': formulario,
        'producto': producto
    })


@login_required(login_url='ingresar')
def comprobante(request, codigo):
    encargo = get_object_or_404(
        Encargo,
        codigo=codigo,
        usuario=request.user
    )

    total = encargo.producto.precio * encargo.cantidad

    return render(request, 'comprobante.html', {
        'encargo': encargo,
        'total': total
    })


@login_required(login_url='ingresar')
def mis_encargos(request):
    encargos = Encargo.objects.filter(
        usuario=request.user
    ).select_related(
        'producto'
    ).order_by('-fecha_encargo')

    for encargo in encargos:
        encargo.total = encargo.producto.precio * encargo.cantidad

    return render(request, 'mis_encargos.html', {
        'encargos': encargos
    })


def registro(request):
    if request.method == 'POST':
        formulario = RegistroForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('ingresar')
    else:
        formulario = RegistroForm()

    return render(request, 'registro.html', {
        'formulario': formulario
    })


def ingresar(request):
    siguiente = request.POST.get(
        'next',
        request.GET.get('next', '')
    )

    if request.method == 'POST':
        formulario = AuthenticationForm(
            request,
            data=request.POST
        )

        if formulario.is_valid():
            usuario = formulario.get_user()
            login(request, usuario)

            if url_has_allowed_host_and_scheme(
                siguiente,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure()
            ):
                return redirect(siguiente)

            return redirect('inicio')
    else:
        formulario = AuthenticationForm(request)

    return render(request, 'ingresar.html', {
        'formulario': formulario,
        'next': siguiente
    })


@login_required
def salir(request):
    if request.method == 'POST':
        logout(request)

    return redirect('inicio')

class LineaAPIList(generics.ListAPIView):
    queryset = Linea.objects.all()
    serializer_class = LineaSerializer
    permission_classes = [AllowAny]


class ProductoAPIList(generics.ListAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [AllowAny]

    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['linea']
    search_fields = ['nombre', 'descripcion']


class ProductoAPIDetail(generics.RetrieveUpdateAPIView):
    queryset = Producto.objects.all()

    def get_permissions(self):
        if self.request.method in ['GET', 'HEAD', 'OPTIONS']:
            return [AllowAny()]

        return [IsAdminUser()]

    def get_serializer_class(self):
        if self.request.method in ['PATCH', 'PUT']:
            return ProductoActualizarSerializer

        return ProductoSerializer


class EncargoAPIList(generics.ListCreateAPIView):
    serializer_class = EncargoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Encargo.objects.filter(
            usuario=self.request.user
        ).select_related('producto').order_by('-fecha_encargo')

class EncargoAPIDetail(generics.RetrieveAPIView):
    serializer_class = EncargoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Encargo.objects.filter(
            usuario=self.request.user
        ).select_related('producto')