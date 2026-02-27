from django.shortcuts import render,redirect
from django.http import HttpResponse
from med.forms import MedicineForm
from med.models import Medicine
from .forms import searchForm
from django import views
# Create your views here.

def show1(request):
    abc=Medicine.objects.all()
    return render(request,"show.html",{'a': abc})

def show(request,para):  
    
    medi = Medicine.objects.all() if para == None else Medicine.objects.filter(m_name__icontains = para) 
    form = searchForm(data = request.POST) 

    return render(request,"search.html",{'medi':medi,'form': form})  
  

def update(request, id):  
    medi = Medicine.objects.get(id=id)  
    form = MedicineForm(request.POST or None, instance = medi)  
    if form.is_valid():  
        form.save()  
        return redirect("/med/show")  
    return render(request,'edit.html', {'medi': form})  

def destroy(request, id):  
    medi = Medicine.objects.get(id=id)  
    medi.delete()  
    return redirect("/med/show")  

def mediProfileList(request,  para = None):
    abc=Medicine.objects.all() if para == None else Medicine.objects.filter(name__icontains = para)
    return render(request,'viewprofile.html',{'profiles' : abc})

class Search(views.View):

    def get(self, request, *args, **kwargs):
        form = searchForm(initial={'search' : ''})
        return render(request,'search.html',{'form': form})

    def post(self, request, *args, **kwargs):
        form = searchForm(data = request.POST)
        if form.is_valid():
            return redirect('profilesearch',para = form.cleaned_data['search'])   
        else:
            return render(request,'search.html',{'form': form})
