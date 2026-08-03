from django.shortcuts import render, get_object_or_404
from django.conf import settings
from .models import guides
import csv
import os


def CSV(request):
    csv_path = os.path.join(settings.BASE_DIR, 'guide', 'static', 'Data.csv')
    if os.path.exists(csv_path):
        with open(csv_path, encoding='utf-8', errors='ignore') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                mname = row.get('mname', '').strip()
                if not mname:
                    continue
                if not guides.objects.filter(mname=mname).exists():
                    guides.objects.create(
                        mname=mname,
                        category=row.get('category', ''),
                        unit=row.get('unit', ''),
                        unit_price=float(row.get('unit_price', 0) or 0),
                        package_unit=row.get('package_unit', ''),
                        package_price=float(row.get('package_price', 0) or 0),
                        drug=row.get('drug', ''),
                        per_unit=row.get('per_unit', ''),
                        indication=row.get('indication', ''),
                        contraindication=row.get('contraindication', ''),
                        caution=row.get('caution', ''),
                        side_effect=row.get('side_effect', '')
                    )

    guide_qs = guides.objects.all()
    return render(request, 'Medicine.html', {'key': guide_qs})


def View(request, pk):
    guide_item = get_object_or_404(guides, id=pk)
    return render(request, 'view.html', {'key': guide_item})
