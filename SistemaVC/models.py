from django.db import models

class Lojas (models.Model):
    nome = models.CharField(max_length = 200, blank = False, unique = True)
    totalR = models.DecimalField(max_digits = 10, decimal_places = 2, blank = False)
    qntVC = models.CharField(max_length = 3, blank = False)
    totalVC = models.CharField(max_length = 4, blank = False)
    # totalR = total em R$ | VC = Vale Compras | qntVC = quantidade de VC | totalVC = total em VC
    
class Cliente (models.Model):
    nome = models.CharField(max_length = 200, blank = False)
    telefone = models.CharField(max_length = 20, unique = True)
    cpf = models.CharField(max_length= 11, blank = False, unique = True)
    email = models.EmailField(unique = True)
    cidade = models.CharField(max_length = 200, blank = False)
    temVC = models.BooleanField(default = False)
    # temVC = tem vale compras
    
class ValeCompras (models.Model):
    loja = models.ForeignKey(Lojas, on_delete=models.CASCADE)
    dataEXPD = models.DateField(blank = False, timezone = True, auto_now_add = True)
    cliente = models.OneToOneField(Cliente, on_delete=models.CASCADE)
    # dataEXPD = data de expedição do vale compras | cpfCliente = CPF do cliente que recebeu o vale compras
    
class DistribuicaoVC (models.Model):
    loja = models.ForeignKey(Lojas, on_delete=models.CASCADE)
    dataEXPD = models.DateField(blank = False, timezone = True, auto_now_add = True)
    quantidade = models.PositiveIntegerField(blank = True)
    # dataEXPD = data de expedição do vale compras | cpfCliente = CPF do cliente que recebeu o vale compras