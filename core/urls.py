from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('crear-lote/', views.crear_lote, name='crear_lote'),
    path('lote/<int:lote_id>/', views.ver_trazabilidad, name='ver_trazabilidad'),
    path('lote/<int:lote_id>/proceso/', views.agregar_proceso, name='agregar_proceso'),
    path('lote/<int:lote_id>/envio/', views.agregar_envio, name='agregar_envio'),
]