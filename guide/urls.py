from django.urls import path
from .views import CSV, View

app_name = 'guide'

urlpatterns = [
    path('view/<int:pk>/', View, name='vieww'),
    path('csv/', CSV, name='csv'),
]
