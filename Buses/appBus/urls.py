from django.urls import path
from . import views

urlpatterns = [
    # Cuando el usuario vaya a /formulario/, llama a la función formulario_vista
    path('formulario/', views.formulario_vista, name='appBus'),
    path('', views.formulario_vista, name='inicio'),
]