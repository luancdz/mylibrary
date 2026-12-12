from django.db import models
from django.core.exceptions import ValidationError


class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    ano_publicacao = models.PositiveIntegerField()
    copias_totais = models.PositiveIntegerField(default=1)
    copias_disponiveis = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['titulo']

    def clean(self):
        emprestimos_abertos = 0
        if self.pk:
            emprestimos_abertos = self.emprestimos.filter(status='ABERTO').count()

        if self.copias_totais < emprestimos_abertos:
            raise ValidationError(
                'Copias totais nao pode ser menor que a quantidade de emprestimos em aberto.'
            )

        max_disponiveis = self.copias_totais - emprestimos_abertos
        if self.copias_disponiveis > max_disponiveis:
            raise ValidationError(
                'Copias disponiveis nao pode ser maior que copias totais menos emprestimos em aberto.'
            )

    def __str__(self):
        return f'{self.titulo} - {self.autor}'
