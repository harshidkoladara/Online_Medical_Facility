from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import guides
import csv


def CSV(request):
    # data_frame = pandas.read_csv('app1/Static/Data.csv')
    with open('guide/Static/Data.csv') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            try:
                m=guides.objects.get(mname=row['mname'])
                print(m)
            except:
                print("not same")
                p = guides(mname=row['mname'], category=row['category'],unit=row['unit'],unit_price = row['unit_price'],package_unit = row['package_unit'],package_price = row['package_price'],drug= row['drug'],per_unit = row['per_unit'],indication = row['indication'],contraindication = row['contraindication'],caution = row['caution'],side_effect = row['side_effect'])
                p.save()
    
    guide= guides.objects.all()
    return render(request, 'Medicine.html', {'key':guide})

def View(request, pk):
    guide= get_object_or_404(guides,id=pk)    
    return render(request,'view.html',{'key':guide})
