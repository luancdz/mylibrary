from emprestimos.models import Emprestimo

from .models import Usuario


def listar_usuarios():
    return Usuario.objects.all()


def usuario_possui_emprestimo_aberto(*, usuario):
    # Esta consulta identifica devoluções pendentes. Mesmo sem pendências, a chave
    # estrangeira protegida impede excluir um usuário com histórico de empréstimos.
    return Emprestimo.objects.filter(usuario=usuario, status=Emprestimo.Status.ABERTO).exists()
