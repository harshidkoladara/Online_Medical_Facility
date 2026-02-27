from django.shortcuts import render, redirect
from django.http import request, HttpResponseRedirect, HttpResponse
from .models import UserRegister
from .forms import UserRegisterForm
from Chemist_Master.models import ChemistRegister
from med.models import Medicine
from geopy.geocoders import Nominatim
import os
import sys
import webbrowser
import geoposition


# from practice.decorator import status

# @status


def signin(request):
    if request.method == "POST":
        try:
            m = UserRegister.objects.get(uid=request.POST['uid'])

            if m.userpwd == request.POST['userpwd']:
                request.session['user'] = m.uid
                return HttpResponseRedirect('/Userindex/')

            else:
                return HttpResponse("<h2><a href=''>You have entered wrong password </a></h2>")
        except:
            return HttpResponse("<h2><a href=''>no username found.</a></h2>")
    return render(request, 'signin.html')


def index(request):
    if 'user' in request.session:
        return render(request, 'index.html')
    else:
        return redirect('user:signin')


def index1(request):
    if 'user' in request.session:
        return render(request, 'index1.html')
    else:
        return redirect('user:signin')


def signup(request):
    obj = UserRegisterForm(request.POST)
    if obj.is_valid():
        obj.save()
        return HttpResponseRedirect('/signin/')
    return render(request, 'signup.html', {'obj': obj})


def search(request):
    if 'user' in request.session:

        if request.POST:
            serch = request.POST['search']
            try:
                med = Medicine.objects.get(m_name=serch)
                print('1')
                if med:
                    global loc
                    chem = ChemistRegister.objects.get(cid=med.chemist)
                    geolocator = Nominatim()
                    city = chem.chemistaddress + ', ' + chem.chemistarea + ', ' + chem.chemistcity
                    if geolocator.geocode(city) == None:
                        city = chem.chemistarea + ', ' + chem.chemistcity

                    print(city)
                    loc = geolocator.geocode(city)

                    print("latitude is :-", loc.latitude,
                          "\nlongtitude is:-", loc.longitude)
                    return render(request, 'search.html', {'chem': chem, 'search': serch, 'loc' : loc})
                else:
                    print('wrong')
            except:
                return render(request, 'search.html', {'chem': chem, 'search': serch, 'loc': loc})
                return HttpResponse("Medicine not found in stores.")
        return render(request, 'search.html')
    else:
        return redirect('signin')


def show_map(request):
    # os.system("google-chrome https://www.google.nl/maps/place/" + "Ahmedabad" + "/&amp;")
    chrome = "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe %s"
    webbrowser.get(chrome).open("https://www.google.nl/maps/place/" +
                                str((loc.latitude, loc.longitude)) + "/&amp")
    return render(request, 'search.html')
