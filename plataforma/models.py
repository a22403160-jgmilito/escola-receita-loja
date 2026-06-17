from django.db import models

class Professor(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Curso(models.Model):
    nome = models.CharField(max_length=100)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE, related_name="cursos")

    def __str__(self):
        return self.nome


class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    numero = models.IntegerField()
    fotografia = models.ImageField(upload_to="alunos/", null=True, blank=True)
    cursos = models.ManyToManyField(Curso, related_name="alunos")

    def __str__(self):
        return self.nome