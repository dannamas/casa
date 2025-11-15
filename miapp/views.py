from django.shortcuts import render
from django.http import HttpResponse

# ESTA ES LA FUNCIÓN QUE DEBE EXISTIR:
def saludo(request):
    return HttpResponse("¡Hola desde Django!") 
    # Opcionalmente, usa: return render(request, 'index.html')

def primeraVista (request):
    return render(request,'index.html')
    
def segundaVista (request):
    return render(request,'index2.html')