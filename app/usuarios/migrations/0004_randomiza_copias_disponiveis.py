import random

from django.db import migrations


def _log(schema_editor, mensagem):
    print(f"[migrate][usuarios.0004] ({schema_editor.connection.alias}) {mensagem}")


def randomiza_copias_disponiveis(apps, schema_editor):
    Livro = apps.get_model("livros", "Livro")
    rng = random.SystemRandom()
    _log(schema_editor, "iniciando randomizacao de copias")

    livros = list(Livro.objects.all())
    for livro in livros:
        copias_disponiveis = rng.randint(1, 10)
        livro.copias_disponiveis = copias_disponiveis
        if livro.copias_totais < copias_disponiveis:
            livro.copias_totais = copias_disponiveis

    if livros:
        Livro.objects.bulk_update(livros, ["copias_disponiveis", "copias_totais"])
    _log(schema_editor, f"livros processados: {len(livros)}")


class Migration(migrations.Migration):

    dependencies = [
        ("usuarios", "0003_atualiza_seed_com_dados_reais"),
    ]

    operations = [
        migrations.RunPython(randomiza_copias_disponiveis, migrations.RunPython.noop),
    ]
