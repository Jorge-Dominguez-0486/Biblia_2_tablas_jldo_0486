from django.shortcuts import render, get_object_or_404, redirect
from .models import ProductoGlobal
from .forms import ProductoForm

def listar_productos(request):
    productos = ProductoGlobal.objects.all()
    return render(request, 'listar_productos.html', {'productos': productos})

def detalle_producto(request, producto_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    return render(request, 'detalle_producto.html', {'producto': producto})

def crear_producto(request):
    if request.method == 'POST':
        # --- ACTUALIZACIÓN: AÑADIR request.FILES ---
        # (Para que el formulario acepte archivos)
        form = ProductoForm(request.POST, request.FILES)
        # --- FIN DE LA ACTUALIZACIÓN ---
        if form.is_valid():
            form.save()
            return redirect('app_productos:listar_productos')
    else:
        form = ProductoForm()
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': 'Crear Producto'})

def editar_producto(request, producto_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    if request.method == 'POST':
        # --- ACTUALIZACIÓN: AÑADIR request.FILES ---
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        # --- FIN DE LA ACTUALIZACIÓN ---
        if form.is_valid():
            form.save()
            return redirect('app_productos:detalle_producto', producto_id=producto.id)
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': 'Editar Producto'})

def borrar_producto(request, producto_id):
    producto = get_object_or_404(ProductoGlobal, pk=producto_id)
    if request.method == 'POST':
        producto.delete()
        return redirect('app_productos:listar_productos')
    return render(request, 'confirmar_borrar.html', {'producto': producto})