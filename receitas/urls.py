from django.urls import path
from . import views

urlpatterns = [
    path("receitas/", views.lista_receitas, name="lista_receitas"),
    path("utilizadores/", views.lista_utilizadores, name="lista_utilizadores"),
]