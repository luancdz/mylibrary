from django.test import TestCase
from django.urls import reverse
from django.core.exceptions import ValidationError

from livros.models import Livro
from usuarios.models import Usuario

from .models import Emprestimo


class TestEmprestimoFlow(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Maria',
            identificacao='U001',
            contato='maria@example.com',
        )
        self.livro = Livro.objects.create(
            titulo='Django para Iniciantes',
            autor='Autor Teste',
            ano_publicacao=2024,
            copias_totais=1,
            copias_disponiveis=1,
        )

    def test_registra_emprestimo(self):
        response = self.client.post(
            reverse('emprestimos:lista'),
            data={'usuario': self.usuario.id, 'livro': self.livro.id},
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Emprestimo.objects.count(), 1)

        emprestimo = Emprestimo.objects.get()
        self.assertEqual(emprestimo.status, Emprestimo.Status.ABERTO)
        self.livro.refresh_from_db()
        self.assertEqual(self.livro.copias_disponiveis, 0)

    def test_registra_devolucao(self):
        emprestimo = Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)

        response = self.client.post(
            reverse('emprestimos:devolver'),
            data={'emprestimo_id': emprestimo.id},
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        emprestimo.refresh_from_db()
        self.assertEqual(emprestimo.status, Emprestimo.Status.DEVOLVIDO)
        self.assertIsNotNone(emprestimo.data_devolucao)
        self.livro.refresh_from_db()
        self.assertEqual(self.livro.copias_disponiveis, 1)

    def test_bloqueia_emprestimo_sem_copias(self):
        self.livro.copias_disponiveis = 0
        self.livro.save(update_fields=['copias_disponiveis'])

        response = self.client.post(
            reverse('emprestimos:lista'),
            data={'usuario': self.usuario.id, 'livro': self.livro.id},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Emprestimo.objects.count(), 0)
        self.assertContains(response, 'Livro indisponivel para emprestimo.')

    def test_bloqueia_devolucao_com_estoque_inconsistente(self):
        emprestimo = Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)
        self.livro.refresh_from_db()
        self.livro.copias_totais = 0
        self.livro.copias_disponiveis = 0
        self.livro.save(update_fields=['copias_totais', 'copias_disponiveis'])

        with self.assertRaises(ValidationError):
            emprestimo.registrar_devolucao()

    def test_segundo_emprestimo_falha_sem_estoque(self):
        Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)

        with self.assertRaises(ValidationError):
            Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)

        self.livro.refresh_from_db()
        self.assertEqual(self.livro.copias_disponiveis, 0)

    def test_segunda_devolucao_nao_incrementa_estoque(self):
        emprestimo = Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)
        emprestimo.registrar_devolucao()

        with self.assertRaises(ValidationError):
            emprestimo.registrar_devolucao()

        self.livro.refresh_from_db()
        self.assertEqual(self.livro.copias_disponiveis, 1)
