from django.db import models

# COMPONENTE 1: ORIGEN
class LoteCultivo(models.Model):
    variedad = models.CharField(max_length=50, default="Mango Orgánico")
    finca_origen = models.CharField(max_length=100)
    fecha_cosecha = models.DateField()
    cantidad_kg = models.DecimalField(max_digits=10, decimal_places=2)
    codigo_trazabilidad = models.CharField(max_length=20, unique=True)
    
    def __str__(self):
        return f"Lote {self.codigo_trazabilidad} - {self.finca_origen}"

# COMPONENTE 2: TRANSFORMACIÓN (Relacionado al Lote)
class ProcesoTransformacion(models.Model):
    TIPOS = [
        ('LAVADO', 'Lavado y Desinfección'),
        ('EMPAQUE', 'Empaquetado'),
        ('CALIDAD', 'Control de Calidad'),
    ]
    
    lote = models.ForeignKey(LoteCultivo, on_delete=models.CASCADE, related_name='procesos')
    tipo_proceso = models.CharField(max_length=20, choices=TIPOS)
    fecha_proceso = models.DateTimeField(auto_now_add=True)
    responsable = models.CharField(max_length=100)
    resultado_aprobado = models.BooleanField(default=True)
    observaciones = models.TextField(blank=True)

    def __str__(self):
        return f"{self.tipo_proceso} - {self.lote.codigo_trazabilidad}"

# COMPONENTE 3: LOGÍSTICA (Relacionado al Lote ya procesado)
class LogisticaEnvio(models.Model):
    lote = models.OneToOneField(LoteCultivo, on_delete=models.CASCADE)
    fecha_salida = models.DateField()
    temperatura_transporte = models.DecimalField(max_digits=4, decimal_places=1, help_text="Grados Celsius")
    destino_supermercado = models.CharField(max_length=100)
    placa_camion = models.CharField(max_length=20)
    
    def __str__(self):
        return f"Envío a {self.destino_supermercado}"