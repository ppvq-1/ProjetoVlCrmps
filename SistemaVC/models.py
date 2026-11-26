from django.db import models

class Lojas (models.Model):
    nome = models.CharField(max_lengt = 200, blank = False, unique = True)
    qntVC = models.CharField(max_length = 4, blank = False)
    
class Cliente (models.Model):
    nome = models.CharField(max_length = 200, blank = False)
    telefone = models.CharField(max_length = 20, unique = True)
    cpf = models.CharField(max_length= 11, blank = False, unique = True)
    email = models.EmailField(unique = False)
    temVC = models.BooleanField(default = False)