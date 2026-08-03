from django import forms
from Chemist_Master.models import ChemistRegister


class ChemistRegisterform(forms.ModelForm):
    chemistpwd = forms.CharField(widget=forms.PasswordInput(), label='Password')

    class Meta:
        model = ChemistRegister
        fields = '__all__'