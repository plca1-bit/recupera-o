from django.contrib import admin
from django.urls import path
from loja.views import registrar_venda

urlpatterns = [
    path('admin/', admin.site.urls),
    # Essa rota espera o ID da empresa na URL, ex: /loja/1/
    path('loja/<int:empresa_id>/', registrar_venda, name='registrar_venda'),
]
