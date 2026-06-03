from django.contrib import admin
from .models import Empresa, Venda

# Registra os modelos para eles aparecerem na tela que você está vendo
admin.site.register(Empresa)
admin.site.register(Venda)
