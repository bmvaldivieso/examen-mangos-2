from django import forms
from .models import LoteCultivo, ProcesoTransformacion, LogisticaEnvio

class LoteForm(forms.Form):
    variedad = forms.CharField(max_length=50)
    finca_origen = forms.CharField(max_length=100)
    fecha_cosecha = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    cantidad_kg = forms.DecimalField(max_digits=10, decimal_places=2)

class ProcesoForm(forms.ModelForm):
    class Meta:
        model = ProcesoTransformacion
        exclude = ['lote', 'fecha_proceso']
    
class EnvioForm(forms.ModelForm):
    class Meta:
        model = LogisticaEnvio
        exclude = ['lote']
        widgets = {'fecha_salida': forms.DateInput(attrs={'type': 'date'})}