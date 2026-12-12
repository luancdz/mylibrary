from django.db import migrations


def _log(schema_editor, mensagem):
    print(f"[migrate][usuarios.0002] ({schema_editor.connection.alias}) {mensagem}")


def seed_usuarios_livros(apps, schema_editor):
    Usuario = apps.get_model('usuarios', 'Usuario')
    Livro = apps.get_model('livros', 'Livro')
    _log(schema_editor, "iniciando seed de usuarios e livros")

    usuarios = []
    for i in range(1, 21):
        usuarios.append(
            Usuario(
                nome=f'Usuario Seed {i:02d}',
                identificacao=f'990000000{i:02d}',
                contato=f'(11) 9{1000 + i:04d}-{2000 + i:04d}',
            )
        )
    Usuario.objects.bulk_create(usuarios, ignore_conflicts=True)
    _log(schema_editor, f"usuarios inseridos/tentados: {len(usuarios)}")

    livros = []
    for i in range(1, 201):
        livros.append(
            Livro(
                titulo=f'Livro Seed {i:03d}',
                autor=f'Autor Seed {(i % 20) + 1:02d}',
                ano_publicacao=2000 + (i % 24),
                copias_totais=3,
                copias_disponiveis=3,
            )
        )
    Livro.objects.bulk_create(livros)
    _log(schema_editor, f"livros inseridos: {len(livros)}")


def rollback_seed_usuarios_livros(apps, schema_editor):
    Usuario = apps.get_model('usuarios', 'Usuario')
    Livro = apps.get_model('livros', 'Livro')
    _log(schema_editor, "executando rollback da seed")

    Usuario.objects.filter(identificacao__startswith='990000000').delete()
    Livro.objects.filter(titulo__startswith='Livro Seed ').delete()
    _log(schema_editor, "rollback concluido")


class Migration(migrations.Migration):

    dependencies = [
        ('livros', '0001_initial'),
        ('usuarios', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_usuarios_livros, rollback_seed_usuarios_livros),
    ]
