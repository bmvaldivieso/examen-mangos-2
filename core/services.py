from .models import LoteCultivo, ProcesoTransformacion, LogisticaEnvio
from django.db import transaction
from django.core.exceptions import ValidationError
import uuid
from .repositories import LoteRepository

class TrazabilidadService:
    """
    Capa de Lógica de Negocio pura.
    Las vistas llaman a estos métodos, no a los modelos directamente.
    """

    @staticmethod
    def crear_lote_origen(data):
        codigo = f"MNG-{str(uuid.uuid4())[:8].upper()}"

        lote = LoteCultivo.objects.create(
            variedad=data['variedad'],
            finca_origen=data['finca_origen'],
            fecha_cosecha=data['fecha_cosecha'],
            cantidad_kg=data['cantidad_kg'],
            codigo_trazabilidad=codigo
        )
        return lote

    @staticmethod
    def registrar_proceso(lote_id, data):
        lote = LoteCultivo.objects.get(id=lote_id)
        
        # Regla de Negocio 2: Si el lote ya tiene un rechazo de calidad, no permitir más procesos
        procesos_previos = lote.procesos.filter(tipo_proceso='CALIDAD', resultado_aprobado=False)
        if procesos_previos.exists():
            raise ValidationError("No se pueden agregar procesos a un lote rechazado por calidad.")

        proceso = ProcesoTransformacion(
            lote=lote,
            tipo_proceso=data['tipo_proceso'],
            responsable=data['responsable'],
            resultado_aprobado=data.get('resultado_aprobado', True),
            observaciones=data.get('observaciones', '')
        )
        proceso.save()
        return proceso

    @staticmethod
    def registrar_envio(lote_id, data):
        lote = LoteCultivo.objects.get(id=lote_id)
        
        # Regla de Negocio 3: Control de Temperatura para Orgánicos (Ejemplo: max 12 grados)
        temp = float(data['temperatura_transporte'])
        if temp > 12.0:
            raise ValidationError("Alerta: La temperatura excede el límite permitido para mangos orgánicos (12°C).")

        # Regla de Negocio 4: No enviar si no pasó control de calidad
        calidad_ok = lote.procesos.filter(tipo_proceso='CALIDAD', resultado_aprobado=True).exists()
        if not calidad_ok:
            raise ValidationError("El lote no ha pasado o aprobado el Control de Calidad.")

        envio = LogisticaEnvio(
            lote=lote,
            fecha_salida=data['fecha_salida'],
            temperatura_transporte=temp,
            destino_supermercado=data['destino_supermercado'],
            placa_camion=data['placa_camion']
        )
        envio.save()
        return envio

    @staticmethod
    def obtener_historia_completa(lote_id):
        # Agrega toda la data para la vista de trazabilidad
        lote = LoteCultivo.objects.get(id=lote_id)
        procesos = lote.procesos.all().order_by('fecha_proceso')
        envio = getattr(lote, 'logisticaenvio', None)
        
        return {
            'lote': lote,
            'procesos': procesos,
            'envio': envio
        }

    @staticmethod
    def listar_lotes():
        return LoteRepository.listar()