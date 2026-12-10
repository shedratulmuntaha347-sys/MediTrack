from django.urls import path
from . import views

urlpatterns=[
    path('add/',views.add_medicine,name='add_medicine'),
]