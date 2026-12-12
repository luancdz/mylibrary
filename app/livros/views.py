from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import LivroForm
from .models import Livro
from .services import livro_possui_emprestimo_aberto, listar_livros


class LivroListView(ListView):
    model = Livro
    template_name = 'livros/lista.html'
    context_object_name = 'livros'

    def get_queryset(self):
        return listar_livros()


class LivroCreateView(CreateView):
    model = Livro
    form_class = LivroForm
    template_name = 'livros/form.html'
    success_url = reverse_lazy('livros:lista')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Livro cadastrado com sucesso.')
        return response


class LivroUpdateView(UpdateView):
    model = Livro
    form_class = LivroForm
    template_name = 'livros/form.html'
    success_url = reverse_lazy('livros:lista')

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Livro atualizado com sucesso.')
        return response


class LivroDeleteView(DeleteView):
    model = Livro
    template_name = 'livros/confirmar_exclusao.html'
    success_url = reverse_lazy('livros:lista')

    def form_valid(self, form):
        request = self.request
        self.object = self.get_object()
        if livro_possui_emprestimo_aberto(livro=self.object):
            messages.error(request, 'Nao e permitido excluir livro com emprestimo em aberto.')
            return redirect('livros:lista')

        self.object.delete()
        messages.success(request, 'Livro excluido com sucesso.')
        return redirect('livros:lista')
