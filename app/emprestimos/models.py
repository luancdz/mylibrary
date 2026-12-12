from django.db import models
from django.db import transaction
from django.db.models import F
from django.core.exceptions import ValidationError
from django.utils import timezone


class Emprestimo(models.Model):
    class Status(models.TextChoices):
        ABERTO = 'ABERTO', 'Aberto'
        DEVOLVIDO = 'DEVOLVIDO', 'Devolvido'

    usuario = models.ForeignKey('usuarios.Usuario', on_delete=models.PROTECT, related_name='emprestimos')
    livro = models.ForeignKey(
        'livros.Livro',
        on_delete=models.SET_NULL,
        related_name='emprestimos',
        null=True,
        blank=True,
    )
    data_emprestimo = models.DateTimeField(auto_now_add=True)
    data_devolucao = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.ABERTO)

    class Meta:
        ordering = ['-data_emprestimo']

    def save(self, *args, **kwargs):
        if self._state.adding:
            with transaction.atomic():
                atualizado = self.livro.__class__.objects.filter(
                    pk=self.livro_id,
                    copias_disponiveis__gte=1,
                ).update(copias_disponiveis=F('copias_disponiveis') - 1)
                if atualizado == 0:
                    raise ValidationError('Livro indisponivel para emprestimo.')
                super().save(*args, **kwargs)
            self.livro.refresh_from_db(fields=['copias_disponiveis', 'copias_totais'])
            return
        super().save(*args, **kwargs)

    def registrar_devolucao(self):
        with transaction.atomic():
            atualizado = self.__class__.objects.filter(
                pk=self.pk,
                status=self.Status.ABERTO,
            ).update(
                status=self.Status.DEVOLVIDO,
                data_devolucao=timezone.now(),
            )
            if atualizado == 0:
                raise ValidationError('Emprestimo ja devolvido.')

            estoque_atualizado = self.livro.__class__.objects.filter(
                pk=self.livro_id,
                copias_disponiveis__lt=F('copias_totais'),
            ).update(copias_disponiveis=F('copias_disponiveis') + 1)
            if estoque_atualizado == 0:
                raise ValidationError(
                    'Nao foi possivel registrar devolucao: estoque do livro esta inconsistente.'
                )

        self.refresh_from_db(fields=['status', 'data_devolucao'])
        self.livro.refresh_from_db(fields=['copias_disponiveis', 'copias_totais'])

    def __str__(self):
        titulo_livro = self.livro.titulo if self.livro else 'Livro removido'
        return f'{self.usuario.nome} -> {titulo_livro} ({self.status})'
