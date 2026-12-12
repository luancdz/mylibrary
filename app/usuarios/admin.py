from django.contrib import admin

from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'identificacao', 'contato')
    search_fields = ('nome', 'identificacao')
