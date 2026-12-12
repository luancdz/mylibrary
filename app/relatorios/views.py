from django.views.generic import TemplateView

from .services import (
    listar_emprestimos_abertos,
    listar_livros_mais_emprestados,
    obter_resumo_relatorios,
)


class RelatorioDashboardView(TemplateView):
    template_name = 'relatorios/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(obter_resumo_relatorios())
        context['livros_mais_emprestados'] = listar_livros_mais_emprestados()
        context['emprestimos_abertos_lista'] = listar_emprestimos_abertos()
        return context
