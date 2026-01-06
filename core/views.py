from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import LoteForm, ProcesoForm, EnvioForm
from .services import TrazabilidadService
from django.core.exceptions import ValidationError
from .models import LoteCultivo

# LISTAR Y CREAR LOTES (INICIO)
def dashboard(request):
    lotes = TrazabilidadService.listar_lotes()  # ✅
    return render(request, 'core/dashboard.html', {'lotes': lotes})

def crear_lote(request):
    if request.method == 'POST':
        form = LoteForm(request.POST)
        if form.is_valid():
            try:
                TrazabilidadService.crear_lote_origen(form.cleaned_data)
                return redirect('dashboard')
            except ValidationError as e:
                messages.error(request, e.message)
    else:
        form = LoteForm()

    return render(request, 'core/form_generic.html', {
        'form': form,
        'title': 'Registrar Cosecha (Origen)'
    })

# GESTIÓN DE PROCESOS
def agregar_proceso(request, lote_id):
    if request.method == 'POST':
        form = ProcesoForm(request.POST)
        if form.is_valid():
            try:
                # DELEGAMOS AL SERVICIO
                TrazabilidadService.registrar_proceso(lote_id, form.cleaned_data)
                return redirect('ver_trazabilidad', lote_id=lote_id)
            except ValidationError as e:
                messages.error(request, str(e))
    else:
        form = ProcesoForm()
    return render(request, 'core/form_generic.html', {'form': form, 'title': 'Agregar Transformación'})

# GESTIÓN DE LOGÍSTICA
def agregar_envio(request, lote_id):
    if request.method == 'POST':
        form = EnvioForm(request.POST)
        if form.is_valid():
            try:
                TrazabilidadService.registrar_envio(lote_id, form.cleaned_data)
                return redirect('ver_trazabilidad', lote_id=lote_id)
            except ValidationError as e:
                messages.error(request, str(e))
    else:
        form = EnvioForm()
    return render(request, 'core/form_generic.html', {'form': form, 'title': 'Registrar Logística'})

# VISTA FINAL DE TRAZABILIDAD
def ver_trazabilidad(request, lote_id):
    # El servicio empaqueta toda la info
    data = TrazabilidadService.obtener_historia_completa(lote_id)
    return render(request, 'core/trazabilidad.html', data)