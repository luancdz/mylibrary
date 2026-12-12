from django.test import TestCase
from django.urls import reverse

from emprestimos.models import Emprestimo
from livros.models import Livro
from usuarios.models import Usuario


class TestRelatorioDashboard(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Carlos',
            identificacao='52998224725',
            contato='(11) 99999-9999',
        )
        self.livro = Livro.objects.create(
            titulo='Clean Code',
            autor='Robert C. Martin',
            ano_publicacao=2008,
            copias_totais=2,
            copias_disponiveis=2,
        )
        self.emprestimo = Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)

    def test_dashboard_exibe_resumo(self):
        response = self.client.get(reverse('relatorios:index'))

        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(response.context['total_livros'], 1)
        self.assertGreaterEqual(response.context['total_usuarios'], 1)
        self.assertEqual(response.context['emprestimos_abertos'], 1)
        self.assertContains(response, 'Relatorios')

    def test_dashboard_lista_livros_mais_emprestados(self):
        response = self.client.get(reverse('relatorios:index'))

        livros_mais_emprestados = list(response.context['livros_mais_emprestados'])
        self.assertEqual(len(livros_mais_emprestados), 1)
        self.assertEqual(livros_mais_emprestados[0].titulo, 'Clean Code')
