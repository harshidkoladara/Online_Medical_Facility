from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from Chemist_Master.models import ChemistRegister
from med.models import Medicine
from med.forms import MedicineForm
from Chemist_Master.forms import ChemistRegisterform


def chemist_signin(request):
    if request.method == "POST":
        cid = request.POST.get('cid', '').strip()
        pwd = request.POST.get('chemistpwd', '').strip()
        try:
            m = ChemistRegister.objects.get(cid__iexact=cid)
            if m.chemistpwd == pwd:
                request.session['user'] = m.cid
                return redirect('chemist:ch_index')
            else:
                return render(request, 'chemist_signin.html', {'error': 'Invalid password entered.', 'cid': cid})
        except ChemistRegister.DoesNotExist:
            return render(request, 'chemist_signin.html', {'error': 'No chemist account found with this email.', 'cid': cid})
    return render(request, 'chemist_signin.html')


def Uploaded_Medi(request):
    if 'user' in request.session and ChemistRegister.objects.filter(cid__iexact=request.session['user']).exists():
        try:
            chem = ChemistRegister.objects.get(cid__iexact=request.session['user'])
            med = Medicine.objects.filter(chemist=chem)
            return render(request, 'upload_medi.html', {'med': med})
        except ChemistRegister.DoesNotExist:
            return redirect('chemist:ch_signin')
    else:
        if 'user' in request.session:
            del request.session['user']
        return redirect('chemist:ch_signin')


def update_med(request, id):
    if 'user' in request.session and ChemistRegister.objects.filter(cid__iexact=request.session['user']).exists():
        medi_obj = get_object_or_404(Medicine, id=id)
        form = MedicineForm(request.POST or None, instance=medi_obj)
        if request.method == "POST" and form.is_valid():
            form.save()
            return redirect('chemist:Uploaded_Medi')
        return render(request, 'edit.html', {'medi': form})
    else:
        if 'user' in request.session:
            del request.session['user']
        return redirect('chemist:ch_signin')


def delete_med(request, id):
    if 'user' in request.session and ChemistRegister.objects.filter(cid__iexact=request.session['user']).exists():
        med_obj = get_object_or_404(Medicine, id=id)
        med_obj.delete()
        return redirect('chemist:Uploaded_Medi')
    else:
        if 'user' in request.session:
            del request.session['user']
        return redirect('chemist:ch_signin')


def chemist_index(request):
    if 'user' in request.session and ChemistRegister.objects.filter(cid__iexact=request.session['user']).exists():
        return render(request, 'chemist_index.html')
    else:
        if 'user' in request.session:
            del request.session['user']
        return redirect('chemist:ch_signin')


def chemist_signup(request):
    if request.method == "POST":
        obj = ChemistRegisterform(request.POST, request.FILES)
        if obj.is_valid():
            obj.save()
            return redirect('chemist:ch_signin')
        return render(request, 'chemist_signup.html', {'obj': obj})
    else:
        obj = ChemistRegisterform()
    return render(request, 'chemist_signup.html', {'obj': obj})


def logout(request):
    if 'user' in request.session:
        del request.session['user']
    return redirect('chemist:ch_signin')


def medi(request):
    if 'user' not in request.session or not ChemistRegister.objects.filter(cid__iexact=request.session['user']).exists():
        if 'user' in request.session:
            del request.session['user']
        return redirect('chemist:ch_signin')

    if request.method == "POST":
        m_nm = request.POST.get('m_name', '').strip()
        batch = request.POST.get('batch', '').strip()
        mfg = request.POST.get('mfg', '').strip()
        qty = request.POST.get('qty', '0').strip()
        rate = request.POST.get('rate', '0').strip()
        amount = request.POST.get('amount', '0').strip()
        formulation = request.POST.get('formulation', '').strip()

        try:
            user = ChemistRegister.objects.get(cid__iexact=request.session['user'])
            Medicine.objects.create(
                chemist=user,
                m_name=m_nm,
                batch=batch,
                mfg=mfg,
                quantity=int(qty) if qty.isdigit() else 0,
                rate=float(rate) if rate.replace('.', '', 1).isdigit() else 0.0,
                amount=float(amount) if amount.replace('.', '', 1).isdigit() else 0.0,
                formulation=formulation
            )
            return redirect('chemist:Uploaded_Medi')
        except ChemistRegister.DoesNotExist:
            return redirect('chemist:ch_signin')

    return render(request, 'medindex1.html')