from ninja import Schema
from typing import List, Optional

# Schemas de Professor
class ProfessorIn(Schema):
    nome: str

class ProfessorOut(ProfessorIn):
    id: int

# Schemas de Curso
class CursoIn(Schema):
    nome: str
    professor: int  # recebe o id do professor

class CursoOut(Schema):
    id: int
    nome: str
    professor: ProfessorOut

# Schema de Aluno (sem cursos, para usar dentro de CursoOutComAlunos)
class AlunoOutSimples(Schema):
    id: int
    nome: str

# Schema de Curso com lista de alunos inscritos (exercício 4)
class CursoOutComAlunos(Schema):
    id: int
    nome: str
    professor: ProfessorOut
    alunos: List[AlunoOutSimples]

class ErrorSchema(Schema):
    detail: str

class CursoUpdateNome(Schema):
    nome: str