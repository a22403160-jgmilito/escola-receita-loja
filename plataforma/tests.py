from django.test import TestCase
from .models import Professor, Curso

class ProfessorCursoTestCase(TestCase):

    def test_criar_professor(self):
        professor = Professor.objects.create(nome="Prof. Silva")
        self.assertEqual(professor.nome, "Prof. Silva")

    def test_recuperar_professor(self):
        Professor.objects.create(nome="Prof. Ana")
        professor = Professor.objects.get(nome="Prof. Ana")
        self.assertEqual(professor.nome, "Prof. Ana")

    def test_criar_curso(self):
        professor = Professor.objects.create(nome="Prof. João")
        curso = Curso.objects.create(nome="Python Avançado", professor=professor)
        self.assertEqual(curso.nome, "Python Avançado")

    def test_associacao_professor_curso(self):
        professor = Professor.objects.create(nome="Prof. Maria")
        curso = Curso.objects.create(nome="Django REST", professor=professor)
        # verifica que o curso está associado ao professor correto
        self.assertEqual(curso.professor, professor)
        # verifica pelo related_name que o professor tem o curso
        self.assertIn(curso, professor.cursos.all())