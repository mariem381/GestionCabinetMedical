
from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment

from django.urls import reverse, reverse_lazy
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.http import HttpResponse, Http404
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Specialty, Patient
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


# Création d'une spécialité
class SpecialtyCreateView(CreateView):
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('listSpecialties')


# Modification d'une spécialité
class UpdateSpecialtyView(UpdateView):
    model = Specialty
    fields = ['name']
    template_name = 'accounts/form.html'
    success_url = reverse_lazy('listSpecialties')


# Suppression d'une spécialité
class DeleteSpecialtyView(DeleteView):
    model = Specialty
    template_name = 'accounts/confirm_delete.html'
    success_url = reverse_lazy('listSpecialties')


# Liste des patients (authentification obligatoire)
class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'accounts/liste_patient.html'
    context_object_name = 'patients'


# Liste des rendez-vous d'un patient
class MesRdvs(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'accounts/RendezVousbyPatient.html'
    context_object_name = 'listerendezvous'

    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient,
            pk=self.kwargs['user_id']
        )

        return Appointment.objects.filter(
            patient=self.patient
        ).select_related('doctor')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


# Modification d'un rendez-vous
class UpdateRdvView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'accounts/rdv_patient_form.html'

    def get_success_url(self):
        return reverse(
            'listeRendezVousByPatient',
            args=[self.object.patient_id]
        )


# Suppression d'un rendez-vous
class DeleteAppointment(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_delete_appointment.html'

    def get_success_url(self):
        return reverse(
            'listeRendezVousByPatient',
            args=[self.object.patient_id]
        )
