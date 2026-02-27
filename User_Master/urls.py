from django.urls import path
from User_Master import views



urlpatterns = [
    path('signin/',views.signin,name="signin"),
    path('signup/',views.signup,name="signup"),
    path('search/',views.search,name="search"),
    path('',views.index,name="index"),
    path('Userindex/',views.index1,name="Userindex"),
    path('map', views.show_map, name="show_map"),
    
]