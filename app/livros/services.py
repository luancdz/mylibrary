from emprestimos.models import Emprestimo

from .models import Livro


def listar_livros():
    return Livro.objects.all()


def livro_possui_emprestimo_aberto(*, livro):
    # Um empréstimo aberto impede a exclusão do livro; os já devolvidos não a impedem.
    return Emprestimo.objects.filter(livro=livro, status=Emprestimo.Status.ABERTO).exists()
