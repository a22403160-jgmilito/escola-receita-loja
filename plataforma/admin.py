from django.contrib import admin
from .models import Professor, Curso, Aluno

admin.site.register(Professor)
admin.site.register(Curso)
admin.site.register(Aluno)