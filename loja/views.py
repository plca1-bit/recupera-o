from django.shortcuts import render, redirect, get_object_or_404
from .models import Empresa
from .forms import VendaForm

def registrar_venda(request, empresa_id):
    # Busca a empresa por ID, se não existir dá erro 404
    empresa = get_object_or_404(Empresa, id=empresa_id)
    
    if request.method == 'POST':
        form = VendaForm(request.POST)
        if form.is_valid():
            # Salva a venda no banco de dados
            form.save()
            # Recarrega a página limpa após o sucesso
            return redirect('registrar_venda', empresa_id=empresa.id)
    else:
        form = VendaForm()
        
    context = {
        'form': form,
        'empresa': empresa
    }
    return render(request, 'loja/venda.html', context)
