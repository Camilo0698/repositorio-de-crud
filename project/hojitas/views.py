from django.shortcuts import render, redirect
from django.http import HttpResponse 

# Create your views here.
def inicio(request): #SOLICITUD DE LA APLICACION 
    return render(request, 'paginas/inicio.html')

def nosotros(request):
    return render(request,'paginas/nosotros.html')   #SE VA A DIRIGIR AL ARCHIVO .HTML, ACCEDE A LOS TEMPLATES Y COMO ESTA DENTRO DE OTRA CARPETA LA DIRECCIONA CON /

def hojas(request):
    return render(request, 'hojas/index.html')

def crearh(request):
    return render (request, 'hojas/crearh.html')
