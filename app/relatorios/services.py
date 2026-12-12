from django.db.models import Count, Q, Sum

from emprestimos.models import Emprestimo
from livros.models import Livro
from usuarios.models import Usuario


def obter_resumo_relatorios():
    livros = Livro.objects.aggregate(
        total_livros=Count('id'),
        total_copias=Sum('copias_totais'),
        copias_disponiveis=Sum('copias_disponiveis'),
    )
    emprestimos = Emprestimo.objects.aggregate(
        total_emprestimos=Count('id'),
        emprestimos_abertos=Count('id', filter=Q(status=Emprestimo.Status.ABERTO)),
        emprestimos_devolvidos=Count('id', filter=Q(status=Emprestimo.Status.DEVOLVIDO)),
    )

    total_copias = livros['total_copias'] or 0
    copias_disponiveis = livros['copias_disponiveis'] or 0

    return {
        'total_livros': livros['total_livros'] or 0,
        'total_usuarios': Usuario.objects.count(),
        'total_copias': total_copias,
        'copias_disponiveis': copias_disponiveis,
        'copias_emprestadas': total_copias - copias_disponiveis,
        'total_emprestimos': emprestimos['total_emprestimos'] or 0,
        'emprestimos_abertos': emprestimos['emprestimos_abertos'] or 0,
        'emprestimos_devolvidos': emprestimos['emprestimos_devolvidos'] or 0,
    }


def listar_livros_mais_emprestados(limit=5):
    return (
        Livro.objects.annotate(total_emprestimos=Count('emprestimos'))
        .filter(total_emprestimos__gt=0)
        .order_by('-total_emprestimos', 'titulo')[:limit]
    )


def listar_emprestimos_abertos(limit=10):
    return (
        Emprestimo.objects.select_related('usuario', 'livro')
        .filter(status=Emprestimo.Status.ABERTO)
        .order_by('-data_emprestimo')[:limit]
    )
