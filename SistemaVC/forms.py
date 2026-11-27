from django import forms
from .models import Lojas, Cliente, ValeCompras
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User




SIM_NAO = [(True, 'Sim'), (False, 'Não')]




class ClienteForm(forms.ModelForm):
    
    temVC = forms.ChoiceField(choices=SIM_NAO, widget=forms.RadioSelect)
    # temVC = tem vale compras
    
    class Meta:
        model = Cliente
        fields = ['nome', 'telefone', 'cpf', 'email', 'cidade', 'temVC']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Perfil.objects.filter(email = email).exists():
            raise forms.ValidationError('Email registrado a outro usuario')
        return email
    
    
        
class LojasForm(forms.ModelForm):
    class Meta:
        model = Lojas
        fields = ['nome', 'totalR', 'qntVC', 'totalVC']
        # totalR = total em R$ | VC = Vale Compras | qntVC = quantidade de VC | totalVC = total em VC
        
        
        
        
class ValeComprasForm(forms.ModelForm):
    class Meta:
        model = ValeCompras
        fields = ['loja', 'dataEXPD', 'cpfCliente']
        # dataEXPD = data de expedição do vale compras | cpfCliente = CPF do cliente que recebeu o vale compras