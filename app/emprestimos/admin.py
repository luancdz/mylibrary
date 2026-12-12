from django.contrib import admin

from .models import Emprestimo


@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'livro', 'status', 'data_emprestimo', 'data_devolucao')
    list_filter = ('status',)
