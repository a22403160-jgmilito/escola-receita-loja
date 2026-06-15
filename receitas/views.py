from django.shortcuts import render
from .models import Receita, Utilizador

def lista_receitas(request):
    receitas = Receita.objects.select_related("autor").prefetch_related("ingredientes")
    return render(request, "receitas/lista_receitas.html", {"receitas": receitas})


def lista_utilizadores(request):
    utilizadores = Utilizador.objects.prefetch_related("receitas", "receitas_favoritas")
    return render(request, "receitas/lista_utilizadores.html", {"utilizadores": utilizadores})