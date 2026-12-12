from django.contrib import messages
from django.db.models.deletion import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import UsuarioForm
from .models import Usuario
from .services import listar_usuarios, usuario_possui_emprestimo_aberto


class UsuarioListView(ListView):
    model = Usuario
    template_name = 'usuarios/lista.html'
    context_object_name = 'usuarios'

    def get_queryset(self):
        return listar_usuarios()


class UsuarioCreateView(CreateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'usuarios/form.html'
    success_url = reverse_lazy('usuarios:lista')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Usuario cadastrado com sucesso.')
        return response


class UsuarioUpdateView(UpdateView):
    model = Usuario
    form_class = UsuarioForm
    template_name = 'usuarios/form.html'
    success_url = reverse_lazy('usuarios:lista')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Usuario atualizado com sucesso.')
        return response


class UsuarioDeleteView(DeleteView):
    model = Usuario
    template_name = 'usuarios/confirmar_exclusao.html'
    success_url = reverse_lazy('usuarios:lista')

    def form_valid(self, form):
        request = self.request
        self.object = self.get_object()
        if usuario_possui_emprestimo_aberto(usuario=self.object):
            messages.error(request, 'Nao e permitido excluir usuario com emprestimo em aberto.')
            return redirect('usuarios:lista')

        try:
            self.object.delete()
        except ProtectedError:
            messages.error(request, 'Nao e permitido excluir usuario com emprestimos vinculados.')
            return redirect('usuarios:lista')

        messages.success(request, 'Usuario excluido com sucesso.')
        return redirect('usuarios:lista')
