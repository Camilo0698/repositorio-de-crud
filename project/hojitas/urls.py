from django.urls import path #PARA ACCEDER A LAS URLS 
from . import views #ACCEDER A LAS VISTAS

urlpatterns=[
    path('', views.inicio,name='inicio'),
    path('nosotros', views.nosotros, name='nosotros'),
    #ACCEDEREMOS PARA LA VIEW
    path('hojas', views.hojas, name='hojas'),
]