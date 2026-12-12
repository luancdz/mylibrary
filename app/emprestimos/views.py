from django.contrib import messages
from django.core.exceptions import ValidationError
from django.shortcuts import redirect
from django.views import View
from django.views.generic import ListView

from .forms import EmprestimoCreateForm, EmprestimoDevolucaoForm
from .models import Emprestimo
from .services import listar_emprestimos, registrar_devolucao, registrar_emprestimo


class EmprestimoListView(ListView):
    model = Emprestimo
    template_name = 'emprestimos/lista.html'
    context_object_name = 'emprestimos'

    def get_queryset(self):
        return listar_emprestimos()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.setdefault('form', EmprestimoCreateForm())
        return context

    def post(self, request, *args, **kwargs):
        form = EmprestimoCreateForm(request.POST)
        if form.is_valid():
            try:
                registrar_emprestimo(
                    usuario=form.cleaned_data['usuario'],
                    livro=form.cleaned_data['livro'],
                )
            except ValidationError as exc:
                form.add_error(None, exc.messages[0])
            else:
                messages.success(request, 'Emprestimo registrado com sucesso.')
                return redirect('emprestimos:lista')

        self.object_list = self.get_queryset()
        context = self.get_context_data()
        context['form'] = form
        return self.render_to_response(context)


class EmprestimoDevolucaoView(View):
    def post(self, request, *args, **kwargs):
        form = EmprestimoDevolucaoForm(request.POST)
        if not form.is_valid():
            messages.error(request, form.errors.get('emprestimo_id', ['Nao foi possivel registrar a devolucao.'])[0])
            return redirect('emprestimos:lista')

        try:
            registrar_devolucao(emprestimo=form.emprestimo)
        except ValidationError as exc:
            messages.error(request, exc.messages[0])
        else:
            messages.success(request, 'Devolucao registrada com sucesso.')
        return redirect('emprestimos:lista')
