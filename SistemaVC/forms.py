from django import forms
from .models import Lojas, Cliente, ValeCompras




SIM_NAO = [(True, 'Sim'), (False, 'Não')]




class ClienteForm(forms.ModelForm):
    
    temVC = forms.ChoiceField(choices=SIM_NAO, widget=forms.RadioSelect)
    # temVC = tem vale compras
    
    class Meta:
        model = Cliente
        fields = ['nome', 'telefone', 'cpf', 'email', 'cidade', 'temVC']
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Cliente.objects.filter(email = email).exists():
            raise forms.ValidationError('Email já registtrado a outro cliente')
        return email
    
    def clean_cpf(self):
        cpf = self.cleaned_data.get('cpf')
        cpf_digits = ''.join(char for char in cpf if char.isdigit())
        
        if len(cpf_digits) != 11:
            raise forms.ValidationError('CPF deve conter exatamente 11 digitos')
        
        if all(x == cpf_digits[0] for x in cpf_digits):
            raise forms.ValidationError('este CPF é inválido.')
        
        if Cliente.objects.filter(cpf = cpf_digits).exists():
            raise forms.ValidationError('CPF já registrado a outro cliente')
        
        return cpf_digits
    
    
        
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