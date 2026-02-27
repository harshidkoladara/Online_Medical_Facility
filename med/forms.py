from django import forms
from med.models import Medicine

class MedicineForm(forms.ModelForm):
    
    class Meta:
        model = Medicine
        fields = "__all__"

class searchForm(forms.Form):
    search = forms.CharField(max_length= 20,label = "Please Do search Here")
