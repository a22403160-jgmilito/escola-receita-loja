from django.contrib import admin
from .models import Categoria, Produto, Endereco, Cliente, Pedido, ItemPedido

admin.site.register(Categoria)
admin.site.register(Produto)
admin.site.register(Endereco)
admin.site.register(Cliente)
admin.site.register(Pedido)
admin.site.register(ItemPedido)