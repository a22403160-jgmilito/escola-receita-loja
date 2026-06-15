from django.shortcuts import render
from .models import Categoria, Cliente

def lista_por_categoria(request):
    categorias = Categoria.objects.prefetch_related("produtos")
    return render(request, "loja/lista_por_categoria.html", {"categorias": categorias})


def lista_clientes(request):
    clientes = Cliente.objects.select_related("endereco").prefetch_related("pedidos__itens__produto")
    return render(request, "loja/lista_clientes.html", {"clientes": clientes})