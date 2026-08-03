from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from med.forms import MedicineForm, searchForm
from med.models import Medicine


def show1(request):
    abc = Medicine.objects.all()
    return render(request, "show.html", {'a': abc})


def show(request, para=None):
    medi = Medicine.objects.all() if not para else Medicine.objects.filter(m_name__icontains=para)
    form = searchForm(data=request.POST or None)
    return render(request, "med_search.html", {'medi': medi, 'form': form})


def update(request, id):
    medi_obj = get_object_or_404(Medicine, id=id)
    form = MedicineForm(request.POST or None, instance=medi_obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("med:show")
    return render(request, 'edit.html', {'medi': form})


def destroy(request, id):
    medi_obj = get_object_or_404(Medicine, id=id)
    medi_obj.delete()
    return redirect("med:show")


def mediProfileList(request, para=None):
    abc = Medicine.objects.all() if not para else Medicine.objects.filter(m_name__icontains=para)
    return render(request, 'viewprofile.html', {'profiles': abc})


class Search(View):
    def get(self, request, *args, **kwargs):
        form = searchForm(initial={'search': ''})
        return render(request, 'med_search.html', {'form': form})

    def post(self, request, *args, **kwargs):
        form = searchForm(data=request.POST)
        if form.is_valid():
            return redirect('med:profilesearch', para=form.cleaned_data['search'])
        return render(request, 'med_search.html', {'form': form})
