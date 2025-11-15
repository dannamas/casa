from django.urls import path
from . import views
urlpatterns = [
     path('saludo/', views.saludo),
     path('principal/', views.primeraVista,name='vistaPrincipal'),
     path('secundaria/', views.segundaVista,name='vistaSecundaria'),
]     