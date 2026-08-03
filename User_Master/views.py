from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from .models import UserRegister
from .forms import UserRegisterForm
from Chemist_Master.models import ChemistRegister
from med.models import Medicine
from geopy.geocoders import Nominatim
import urllib.parse


def signin(request):
    if request.method == "POST":
        uid = request.POST.get('uid', '').strip()
        pwd = request.POST.get('userpwd', '').strip()
        try:
            m = UserRegister.objects.get(uid__iexact=uid)
            if m.userpwd == pwd:
                request.session['user'] = m.uid
                return redirect('user:Userindex')
            else:
                return render(request, 'signin.html', {'error': 'Invalid password entered.', 'uid': uid})
        except UserRegister.DoesNotExist:
            return render(request, 'signin.html', {'error': 'No user found with this email.', 'uid': uid})
    return render(request, 'signin.html')


def index(request):
    if 'user' in request.session and UserRegister.objects.filter(uid__iexact=request.session['user']).exists():
        return redirect('user:Userindex')
    return render(request, 'index.html')


def index1(request):
    if 'user' in request.session and UserRegister.objects.filter(uid__iexact=request.session['user']).exists():
        return render(request, 'index1.html')
    else:
        if 'user' in request.session:
            del request.session['user']
        return redirect('user:signin')


def logout(request):
    if 'user' in request.session:
        del request.session['user']
    return redirect('user:signin')



def signup(request):
    if request.method == "POST":
        obj = UserRegisterForm(request.POST)
        if obj.is_valid():
            obj.save()
            return redirect('user:signin')
        return render(request, 'signup.html', {'obj': obj})
    else:
        obj = UserRegisterForm()
    return render(request, 'signup.html', {'obj': obj})


def search(request):
    if 'user' not in request.session or not UserRegister.objects.filter(uid__iexact=request.session['user']).exists():
        if 'user' in request.session:
            del request.session['user']
        return redirect('user:signin')

    if request.method == "POST":
        serch = request.POST.get('search', '').strip()
        if not serch:
            return render(request, 'search.html', {'error': 'Please enter a medicine name.'})
        
        try:
            med_objs = Medicine.objects.filter(m_name__icontains=serch)
            if med_objs.exists():
                med = med_objs.first()
                chem = med.chemist
                geolocator = Nominatim(user_agent="online_medical_facility_app")
                city = f"{chem.chemistaddress}, {chem.chemistarea}, {chem.chemistcity}"
                
                try:
                    loc = geolocator.geocode(city)
                    if loc is None:
                        city = f"{chem.chemistarea}, {chem.chemistcity}"
                        loc = geolocator.geocode(city)
                except Exception:
                    loc = None

                map_url = None
                if loc:
                    map_url = f"https://www.google.com/maps/search/?api=1&query={loc.latitude},{loc.longitude}"
                    request.session['last_search_lat'] = loc.latitude
                    request.session['last_search_lng'] = loc.longitude

                return render(request, 'search.html', {
                    'chem': chem,
                    'search': serch,
                    'loc': loc,
                    'map_url': map_url
                })
            else:
                return render(request, 'search.html', {'error': 'Medicine not found in stores.', 'search': serch})
        except Exception as e:
            return render(request, 'search.html', {'error': f'An error occurred: {str(e)}', 'search': serch})

    return render(request, 'search.html')


def show_map(request):
    lat = request.session.get('last_search_lat')
    lng = request.session.get('last_search_lng')
    if lat and lng:
        google_maps_url = f"https://www.google.com/maps/search/?api=1&query={lat},{lng}"
        return redirect(google_maps_url)
    return redirect('user:search')
