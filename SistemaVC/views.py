from django.shortcuts import render
from .models import Lojas, Cliente, ValeCompras
from .forms import ClienteForm, LojasForm, ValeComprasForm
import random
from django.db import transaction
from django.db.models import Count, Q
from django.utils import timezone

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

    timezone.activate(timezone.get_current_timezone())
    timezone.localdate()

    # STEP 2: get today's DistribuicaoDiaria rows (filter by data=hoje).
    # Hint: select_related('loja') avoids extra queries later.

    # STEP 3: for each of those rows, work out how many coupons the store
    # has already issued today.
    # Hint: Count('...', filter=Q(...)) on the Lojas side, or count
    # ValeCompras filtered by loja and dataEXPD=hoje.

    # STEP 4: keep only the stores where
    # (quantidade - issued today) > 0. These are the stores "still alive".

    # STEP 5: if nothing is left, raise SemValesDisponiveis.

    # STEP 6: find the smallest "issued today" number among the survivors.

    # STEP 7: keep only the stores that have that smallest number.
    # These are the candidates for this round.

    # STEP 8: pick one with random.choice(candidates).

    # STEP 9: create the ValeCompras (loja=chosen, cliente=cliente).

    # STEP 10: set cliente.temVC = True and save it.

    # STEP 11: return the chosen store (or the voucher) to the view.
    pass