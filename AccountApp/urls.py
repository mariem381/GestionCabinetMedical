

from django.urls import path
from django.contrib.auth import views as auth_views

from .views import (
    Home,
    ListSpecialties,
    DetailsSpecialty,
    SpecialtyListView,
    SpecialtyCreateView,
    UpdateSpecialtyView,
    DeleteSpecialtyView,
    ListPatient,
    MesRdvs,
    UpdateRdvView,
    DeleteAppointment,
)

urlpatterns = [
    # Home
    path('home/<str:name>/', Home, name='home'),

    # Specialty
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

    path(
        'specialties/<int:pk>/update/',
        UpdateSpecialtyView.as_view(),
        name='updateSpecialty'
    ),

    path(
        'specialties/<int:pk>/delete/',
        DeleteSpecialtyView.as_view(),
        name='deleteSpecialty'
    ),

    # Patients
    path(
        'patients/',
        ListPatient.as_view(),
        name='listepatients'
    ),

    path(
        'patients/<int:user_id>/rendezvous/',
        MesRdvs.as_view(),
        name='listeRendezVousByPatient'
    ),

    # Appointments
    path(
        'patients/<int:pk>/rendezvous/update/',
        UpdateRdvView.as_view(),
        name='updateRDVByPatient'
    ),

    path(
        'patients/<int:pk>/rendezvous/delete/',
        DeleteAppointment.as_view(),
        name='deleteRDVByPatient'
    ),

    # Authentication
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
]
