from django.shortcuts import render
from .models import Lojas, Cliente, ValeCompras, DistribuicaoVC
from .forms import ClienteForm, LojasForm, DistribuicaoVCForm
import random
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone

class SemValesDisponiveis(Exception):
    pass

def home_view(request):
    return render(request, 'home.html')

def cadastro_cliente(request, tipo):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    cliente = form.save()
                    atribuir_vale(cliente)
            except SemValesDisponiveis:
                form.add_error(None, "Nenhuma loja com vales disponíveis hoje.")
            else:
                return render(request, 'cadastro_sucesso.html', {'tipo': tipo, 'vale': vale})
    else:
        form = ClienteForm()
    return render(request, 'cadastro_cliente.html', {'form': form, 'tipo': tipo})
    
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

@transaction.atomic
def atribuir_vale(cliente):
    if cliente.temVC == True:
        raise ValueError("Cliente já possui um vale compras.")

    hoje = timezone.localdate()

    distribuicoes_hoje = DistribuicaoVC.objects.filter(dataEXPD=hoje).select_related('loja')
    
    lojas_vivas = []
    
    for D in distribuicoes_hoje:
        issued_today = ValeCompras.objects.filter(loja=D.loja, dataEXPD=hoje).count()
        if D.quantidade - issued_today > 0:
            lojas_vivas.append((D.loja, issued_today))
        
    if not lojas_vivas:
        raise SemValesDisponiveis("Nenhuma loja com vales disponíveis hoje.")

    smallest = min(issued_today for _, issued_today in lojas_vivas)
    candidates = []
    
    for loja, issued_today in lojas_vivas:
        if issued_today == smallest:
            candidates.append(loja)
            
    chosen  = random.choice(candidates)  
    
    vale = ValeCompras.objects.create(loja=chosen, cliente=cliente)
    cliente.temVC = True
    cliente.save(update_fields=['temVC'])
    return vale