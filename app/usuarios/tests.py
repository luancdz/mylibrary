from django.test import TestCase
from django.urls import reverse

from emprestimos.models import Emprestimo
from livros.models import Livro

from .models import Usuario
from .forms import UsuarioForm


class TestUsuarioForm(TestCase):
    def test_aceita_cpf_e_contato_validos(self):
        form = UsuarioForm(
            data={
                'nome': 'Ana',
                'identificacao': '529.982.247-25',
                'contato': '(11) 91234-5678',
            }
        )

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data['identificacao'], '52998224725')

    def test_rejeita_cpf_invalido(self):
        form = UsuarioForm(
            data={
                'nome': 'Ana',
                'identificacao': '111.111.111-11',
                'contato': '(11) 91234-5678',
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn('Informe um CPF valido.', form.errors['identificacao'])

    def test_rejeita_contato_invalido(self):
        form = UsuarioForm(
            data={
                'nome': 'Ana',
                'identificacao': '529.982.247-25',
                'contato': '12345',
            }
        )

        self.assertFalse(form.is_valid())
        self.assertIn('Informe um numero de contato valido com DDD.', form.errors['contato'])


class TestUsuarioDeleteRules(TestCase):
    def setUp(self):
        self.usuario = Usuario.objects.create(
            nome='Maria',
            identificacao='12345678909',
            contato='(11) 99999-9999',
        )
        self.livro = Livro.objects.create(
            titulo='Refactoring',
            autor='Martin Fowler',
            ano_publicacao=1999,
            copias_totais=1,
            copias_disponiveis=1,
        )

    def test_bloqueia_exclusao_com_emprestimo_aberto(self):
        Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)

        response = self.client.post(reverse('usuarios:excluir', args=[self.usuario.id]), follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Usuario.objects.filter(id=self.usuario.id).exists())
        self.assertContains(response, 'Nao e permitido excluir usuario com emprestimo em aberto.')

    def test_bloqueia_exclusao_com_historico_de_emprestimos(self):
        emprestimo = Emprestimo.objects.create(usuario=self.usuario, livro=self.livro)
        emprestimo.registrar_devolucao()

        response = self.client.post(reverse('usuarios:excluir', args=[self.usuario.id]), follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Usuario.objects.filter(id=self.usuario.id).exists())
        self.assertContains(response, 'Nao e permitido excluir usuario com emprestimos vinculados.')
