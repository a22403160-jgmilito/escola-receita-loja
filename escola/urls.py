from django.urls import path
from . import views

urlpatterns = [
    path("cursos/", views.lista_por_curso, name="lista_por_curso"),
    path("cursos/<int:id>/", views.detalhe_curso, name="detalhe_curso"),
    path("estudantes/", views.lista_por_estudante, name="lista_por_estudante"),
    path("estudantes/<int:id>/", views.detalhe_estudante, name="detalhe_estudante"),
]