from ninja import NinjaAPI
from django.shortcuts import get_object_or_404
from typing import List, Optional
from .models import Professor, Curso
from .schemas import (
    ProfessorIn, ProfessorOut,
    CursoIn, CursoOut, CursoOutComAlunos,
    ErrorSchema
)
from .schemas import CursoUpdateNome

api = NinjaAPI(
    title="API Plataforma de Cursos",
    description="API RESTful para gestão de cursos, professores e alunos.",
    version="1.0.0",
    urls_namespace="plataforma"
)


#### Professores

@api.get("professores/",
    response={200: List[ProfessorOut]},
    tags=["Professores"],
    description="Lista todos os professores")
def lista_professores(request):
    return 200, Professor.objects.all()


@api.get("professores/{professor_id}/",
    response={200: ProfessorOut, 404: ErrorSchema},
    tags=["Professores"],
    description="Ver um professor")
def ver_professor(request, professor_id: int):
    return 200, get_object_or_404(Professor, id=professor_id)


@api.post("professores/",
    response={201: ProfessorOut},
    tags=["Professores"],
    description="Cria um novo professor")
def cria_professor(request, data: ProfessorIn):
    return 201, Professor.objects.create(**data.dict())


@api.put("professores/{professor_id}/",
    response={200: ProfessorOut, 404: ErrorSchema},
    tags=["Professores"],
    description="Atualiza professor")
def atualiza_professor(request, professor_id: int, data: ProfessorIn):
    professor = get_object_or_404(Professor, id=professor_id)
    for attr, value in data.dict().items():
        setattr(professor, attr, value)
    professor.save()
    return 200, professor


@api.delete("professores/{professor_id}/",
    response={204: None, 404: ErrorSchema},
    tags=["Professores"],
    description="Remove professor")
def apaga_professor(request, professor_id: int):
    professor = get_object_or_404(Professor, id=professor_id)
    professor.delete()
    return 204, None


#### Cursos

# exercício 5 — lista de todos os cursos
@api.get("cursos/",
    response={200: List[CursoOut]},
    tags=["Cursos"],
    description="Lista todos os cursos disponíveis")
def lista_cursos(request, sort: Optional[str] = None):
    cursos = Curso.objects.select_related("professor")
    
    if sort == "asc":
        cursos = cursos.order_by("nome")
    elif sort == "desc":
        cursos = cursos.order_by("-nome")
    
    return 200, cursos


@api.get("cursos/{curso_id}/",
    response={200: CursoOutComAlunos, 404: ErrorSchema},
    tags=["Cursos"],
    description="Ver um curso com os alunos inscritos")
def ver_curso(request, curso_id: int):
    return 200, get_object_or_404(
        Curso.objects.select_related("professor").prefetch_related("alunos"),
        id=curso_id
    )


@api.post("cursos/",
    response={201: CursoOut},
    tags=["Cursos"],
    description="Cria um novo curso")
def cria_curso(request, data: CursoIn):
    professor = get_object_or_404(Professor, id=data.professor)
    curso = Curso.objects.create(nome=data.nome, professor=professor)
    return 201, curso


@api.put("cursos/{curso_id}/",
    response={200: CursoOut, 404: ErrorSchema},
    tags=["Cursos"],
    description="Atualiza curso")
def atualiza_curso(request, curso_id: int, data: CursoIn):
    curso = get_object_or_404(Curso, id=curso_id)
    curso.nome = data.nome
    curso.professor = get_object_or_404(Professor, id=data.professor)
    curso.save()
    return 200, curso


@api.put("cursos/{curso_id}/nome/",
    response={200: CursoOut, 404: ErrorSchema},
    tags=["Cursos"],
    description="Atualiza apenas o nome de um curso")
def atualiza_nome_curso(request, curso_id: int, data: CursoUpdateNome):
    curso = get_object_or_404(Curso, id=curso_id)
    curso.nome = data.nome
    curso.save()
    return 200, curso

@api.delete("cursos/{curso_id}/",
    response={204: None, 404: ErrorSchema},
    tags=["Cursos"],
    description="Remove curso")
def apaga_curso(request, curso_id: int):
    curso = get_object_or_404(Curso, id=curso_id)
    curso.delete()
    return 204, None