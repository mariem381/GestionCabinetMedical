
from django.urls import path

from .views import (
    Home,
    ListSpecialties,
    DetailsSpecialty,
    SpecialtyListView,
    SpecialtyCreateView
)

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),

    path('specialties/', ListSpecialties, name='listSpecialties'),

    path(
        'specialties/<int:id>/',
        DetailsSpecialty,
        name='detailsSpecialty'
    ),

    path(
        'specialties-list/',
        SpecialtyListView.as_view(),
        name='specialtyListView'
    ),

    path(
        'specialties/create/',
        SpecialtyCreateView.as_view(),
        name='specialtyCreate'
    ),
]
