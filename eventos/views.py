from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from django.urls import reverse_lazy

from .models import Evento


class HomeView(LoginRequiredMixin, ListView):
    model = Evento
    template_name = 'home.html'
    context_object_name = 'eventos'


class EventoCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Evento
    fields = ['nombre', 'descripcion', 'fecha', 'lugar']
    template_name = 'evento_form.html'
    success_url = reverse_lazy('home')
    permission_required = 'eventos.add_evento'
    def form_valid(self, form):
        form.instance.organizador = self.request.user
        return super().form_valid(form)


class EventoUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Evento
    fields = ['nombre', 'descripcion', 'fecha', 'lugar']
    template_name = 'evento_form.html'
    success_url = reverse_lazy('home')
    permission_required = 'eventos.change_evento'


class EventoDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Evento
    template_name = 'evento_confirm_delete.html'
    success_url = reverse_lazy('home')
    permission_required = 'eventos.delete_evento'
