
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from django.http import HttpResponse, Http404
from django.shortcuts import render

from .models import Specialty
from .forms import SpecialtyForm


# Home View
def Home(request, name):
    return HttpResponse(f'Hello, {name}!')


# Liste des spécialités avec Function-Based View
def ListSpecialties(request):
    specialties = Specialty.objects.all()

    return render(
        request,
        'accounts/list_specialty.html',
        {'specialties': specialties}
    )


# Détails d'une spécialité
def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')

    return render(
        request,
        'accounts/details_specialty.html',
        {'specialty': specialty}
    )


# Liste des spécialités avec Generic View
class SpecialtyListView(ListView):
    model = Specialty
    template_name = 'accounts/list_specialty.html'
    context_object_name = 'specialties'


# Création d'une spécialité avec CreateView
class SpecialtyCreateView(CreateView):
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('listSpecialties')

