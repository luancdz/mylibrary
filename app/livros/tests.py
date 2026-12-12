from django.test import TestCase
from django.urls import reverse
from django.core.exceptions import ValidationError

from emprestimos.models import Emprestimo
from usuarios.models import Usuario

from .models import Livro


class TestLivroDeleteRules(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Joao',
            identificacao='52998224725',
            contato='(11) 99999-9999',
        )
        self.livro = Livro.objects.create(
            titulo='Domain-Driven Design',
            autor='Eric Evans',
            ano_publicacao=2003,
            copias_totais=1,
            copias_disponiveis=1,
        )

    def test_bloqueia_exclusao_com_emprestimo_aberto(self):
        Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)

        response = self.client.post(reverse('livros:excluir', args=[self.livro.id]), follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Livro.objects.filter(id=self.livro.id).exists())
        self.assertContains(response, 'Nao e permitido excluir livro com emprestimo em aberto.')

    def test_permite_exclusao_com_historico_de_emprestimos_devolvidos(self):
        emprestimo = Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)
        emprestimo.registrar_devolucao()

        response = self.client.post(reverse('livros:excluir', args=[self.livro.id]), follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Livro.objects.filter(id=self.livro.id).exists())
        emprestimo.refresh_from_db()
        self.assertIsNone(emprestimo.livro)
        self.assertContains(response, 'Livro excluido com sucesso.')


class TestLivroStockConsistency(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Carla',
            identificacao='52998224725',
            contato='(11) 99999-9999',
        )
        self.livro = Livro.objects.create(
            titulo='Clean Architecture',
            autor='Robert C. Martin',
            ano_publicacao=2017,
            copias_totais=3,
            copias_disponiveis=3,
        )

    def test_bloqueia_reducao_total_abaixo_dos_emprestimos_abertos(self):
        Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)
        Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)
        self.livro.refresh_from_db()

        self.livro.copias_totais = 1
        self.livro.copias_disponiveis = 1

        with self.assertRaises(ValidationError):
            self.livro.full_clean()
