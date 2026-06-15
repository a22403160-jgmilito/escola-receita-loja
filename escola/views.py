from django.shortcuts import render, get_object_or_404
from .models import Curso, Estudante

def lista_por_curso(request):
    cursos = Curso.objects.select_related("professor").prefetch_related("estudantes")
    return render(request, "escola/lista_por_curso.html", {"cursos": cursos})


def detalhe_estudante(request, id):
    estudante = get_object_or_404(Estudante, id=id)
    cursos = estudante.cursos.all().select_related("professor")
    return render(request, "escola/detalhe_estudante.html", {"estudante": estudante, "cursos": cursos})


def lista_por_estudante(request):
    estudantes = Estudante.objects.prefetch_related("cursos")
    return render(request, "escola/lista_por_estudante.html", {"estudantes": estudantes})


def detalhe_curso(request, id):
    curso = get_object_or_404(Curso, id=id)
    estudantes = curso.estudantes.all()
    return render(request, "escola/detalhe_curso.html", {"curso": curso, "estudantes": estudantes})