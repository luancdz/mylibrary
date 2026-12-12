from django.db import models


class Usuario(models.Model):
    nome = models.CharField(max_length=150)
    identificacao = models.CharField(max_length=50, unique=True)
    contato = models.CharField(max_length=100)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f'{self.nome} ({self.identificacao})'
