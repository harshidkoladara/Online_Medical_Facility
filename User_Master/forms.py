from django import forms
from User_Master.models import UserRegister


class UserRegisterForm(forms.ModelForm):
    userpwd = forms.CharField(widget=forms.PasswordInput(), label='Password')

    class Meta:
        model = UserRegister
        fields = '__all__'