from django.shortcuts import render, get_object_or_404, redirect

from .models import Linea, Producto, Encargo
from .forms import EncargoForm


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


def crear_encargo(request, id):
    producto = get_object_or_404(
        Producto,
        id=id,
        disponible=True
    )

    # Evitar encargos si el producto no tiene stock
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


def comprobante(request, codigo):
    encargo = get_object_or_404(
        Encargo,
        codigo=codigo
    )

    total = encargo.producto.precio * encargo.cantidad

    return render(request, 'comprobante.html', {
        'encargo': encargo,
        'total': total
    })
