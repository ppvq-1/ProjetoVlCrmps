from django.shortcuts import render
from .models import Lojas, Cliente, ValeCompras
from .forms import ClienteForm, LojasForm, ValeComprasForm

def home_view(request):
    return render(request, 'home.html')

def cadastro(request, tipo):
    if tipo == 'cliente':
        form = ClienteForm(request.POST or None)
        if form.is_valid():
            form.save()
            return render(request, 'cadastro_sucesso.html', {'tipo': tipo})
        return render(request, 'cadastro_cliente.html', {'form': form})
    
    elif tipo == 'loja':
        form = LojasForm(request.POST or None)
        if form.is_valid():
            form.save()
            return render(request, 'cadastro_sucesso.html', {'tipo': tipo})
        return render(request, 'cadastro_loja.html', {'form': form})
    
    elif tipo == 'vale_compras':
        form = ValeComprasForm(request.POST or None)
        if form.is_valid():
            form.save()
            return render(request, 'cadastro_sucesso.html', {'tipo': tipo})
        return render(request, 'cadastro_vale_compras.html', {'form': form})
    
    else:
        return render(request, 'erro_tipo_invalido.html')
    
def listar_lojas(request):
    lojas = Lojas.objects.all()
    return render(request, 'listar_lojas.html', {'lojas': lojas})

def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_clientes.html', {'clientes': clientes})