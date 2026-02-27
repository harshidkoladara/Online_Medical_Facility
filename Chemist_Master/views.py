from django.shortcuts import render,redirect
from django.http import request,HttpResponseRedirect,HttpResponse
from Chemist_Master.models import ChemistRegister
from med.models import Medicine
from med.forms import MedicineForm
from Chemist_Master.forms import ChemistRegisterform
# from practice.decorator import status
 
# @status
def chemist_signin(request):
    if request.method=="POST":
        print(request.POST['cid'])
        try:
            m = ChemistRegister.objects.get(cid=request.POST['cid'])
            if m.chemistpwd == request.POST['chemistpwd']:
                request.session['user'] = m.cid
                return redirect('chemist:ch_index')
            else:
                return HttpResponse("<h2><a href=''>You have entered wrong password </a></h2>")
        except:
            return HttpResponse("<h2><a href=''>no username found.</a></h2>")
    return render(request,'chemist_signin.html')

def Uploaded_Medi(request):
    if 'user' in request.session:
        chem = ChemistRegister.objects.get(cid=request.session['user'])
        med = Medicine.objects.filter(chemist=chem)
        return render(request,'upload_medi.html',{'med':med})
    else:
        return redirect('chemist:ch_signin')
    
def update_med(request,id):
    if 'user' in request.session:
        medi = Medicine.objects.get(id=id)  
        form = MedicineForm(request.POST or None, instance = medi)  
        if form.is_valid():  
            form.save()  
            return redirect('chemist:Uploaded_Medi')
        return render(request,'edit.html', {'medi': form}) 
    else:
        return redirect('chemist:ch_signin')
 

def delete_med(request,id):
    if 'user' in request.session:
        med = Medicine.objects.get(id=id)
        med.delete()
        return redirect('chemist:Uploaded_Medi')
    else:
        return redirect('chemist:ch_signin')

def chemist_index(request):
    if 'user' in request.session:
        return render(request,'chemist_index.html')
    else:
        return redirect('chemist:ch_signin')

def chemist_signup(request):
    obj=ChemistRegisterform(request.POST,request.FILES)
    if obj.is_valid():
        obj.save()
        return HttpResponseRedirect('/signin/')
    return render(request,'chemist_signup.html',{'obj':obj})

def logout(request):
    if 'user' in request.session:
        del request.session['user']
        return redirect('chemist:ch_signin')
    else:
        return redirect('chemist:ch_signin')

def medi(request):
    if 'user' in request.session:
        if request.POST:
            m_nm = request.POST['m_name']
            batch = request.POST['batch'] 
            mfg = request.POST['mfg']
            qty = request.POST['qty']
            rate = request.POST['rate']
            amount = request.POST['amount']
            formulation = request.POST['formulation']
            
            obj = Medicine()
            user = ChemistRegister.objects.get(cid=request.session['user'])
            
            obj.chemist = user
            obj.m_name = m_nm
            obj.batch = batch
            obj.mfg = mfg
            obj.quantity = qty
            obj.rate = rate
            obj.amount = amount
            obj.formulation = formulation
            obj.save()
            return redirect('chemist:Uploaded_Medi')
        return render(request,'medindex1.html')
    else:
        return redirect('chemist:ch_signin')