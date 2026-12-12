from django.contrib import admin

from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'ano_publicacao', 'copias_disponiveis', 'copias_totais')
    search_fields = ('titulo', 'autor')
