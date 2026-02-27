from django.shortcuts import render
from .models import Doctors

# Create your views here.
def home(request):
    data = Doctors.objects.all()
    return render(request,'home.html',{'data':data})