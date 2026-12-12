from django.db import transaction

from .models import Emprestimo


def listar_emprestimos():
    return Emprestimo.objects.select_related('usuario', 'livro')


@transaction.atomic
def registrar_emprestimo(*, usuario, livro):
    emprestimo = Emprestimo(usuario=usuario, livro=livro)
    # full_clean valida os campos, mas não reserva a cópia. Ao salvar, o modelo
    # só reduz o estoque se ainda houver uma cópia disponível no banco.
    emprestimo.full_clean()
    emprestimo.save()
    return emprestimo


@transaction.atomic
def registrar_devolucao(*, emprestimo):
    # O modelo só encerra empréstimos abertos, evitando repor a mesma cópia duas vezes.
    # Se a reposição exceder o total de cópias, a transação desfaz a mudança de status.
    emprestimo.registrar_devolucao()
    return emprestimo
