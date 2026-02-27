from django import forms
from Chemist_Master.models import ChemistRegister


class ChemistRegisterform(forms.ModelForm):
    class Meta:
        model=ChemistRegister
        fields='__all__'