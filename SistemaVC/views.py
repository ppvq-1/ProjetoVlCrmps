from django.shortcuts import render
from .models import Lojas, Cliente, ValeCompras
from .forms import ClienteForm, LojasForm, ValeComprasForm

def home_view(request):
    return render(request, 'home.html')

def cadastro_cliente(request, tipo):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'cadastro_sucesso.html', {'tipo': tipo})
    else:
        form = ClienteForm()
    return render(request, 'cadastro_cliente.html', {'form': form, 'tipo': tipo})

def processo_VC(request):
    if clientes := Cliente.objects.filter(temVC=True):
        return render(request, 'processo_VC.html', {'clientes': clientes})
    
def cadastro_loja(request, tipo):
    if request.method == 'POST':
        form = LojasForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'cadastro_sucesso.html', {'tipo': tipo})
    else:
        form = LojasForm()
    return render(request, 'cadastro_loja.html', {'form': form, 'tipo': tipo})
    
    
def listar_lojas(request):
    lojas = Lojas.objects.all()
    return render(request, 'listar_lojas.html', {'lojas': lojas})

def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_clientes.html', {'clientes': clientes})