from django.urls import path
from Chemist_Master.views import (
    chemist_index, chemist_signup, chemist_signin,
    Uploaded_Medi, update_med, delete_med, logout, medi
)

app_name = 'chemist'

urlpatterns = [
    path('signin/', chemist_signin, name="ch_signin"),
    path('signup/', chemist_signup, name="ch_signup"),
    path('', chemist_index, name="ch_index"),
    path('Uploaded_Medi/', Uploaded_Medi, name='Uploaded_Medi'),
    path('update_med/<int:id>/', update_med, name='update_med'),
    path('delete_med/<int:id>/', delete_med, name='delete_med'),
    path('logout/', logout, name='logout'),
    path('add/', medi, name='add'),
]