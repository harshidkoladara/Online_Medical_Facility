from django import forms
from User_Master.models import UserRegister

class UserRegisterForm(forms.ModelForm):
    class Meta:
        model=UserRegister
        fields='__all__'