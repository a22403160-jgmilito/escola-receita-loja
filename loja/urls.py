from django.urls import path
from . import views

urlpatterns = [
    path("categorias/", views.lista_por_categoria, name="lista_por_categoria"),
    path("clientes/", views.lista_clientes, name="lista_clientes"),
]