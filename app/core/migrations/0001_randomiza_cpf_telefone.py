import random

from django.db import migrations


def _log(schema_editor, mensagem):
    print(f"[migrate][core.0001] ({schema_editor.connection.alias}) {mensagem}")


def _gerar_cpf_valido(rng, usados):
    while True:
        base = [rng.randint(0, 9) for _ in range(9)]
        if len(set(base)) == 1:
            continue

        soma_1 = sum(digito * peso for digito, peso in zip(base, range(10, 1, -1)))
        digito_1 = (soma_1 * 10) % 11
        if digito_1 == 10:
            digito_1 = 0

        base_com_primeiro = base + [digito_1]
        soma_2 = sum(digito * peso for digito, peso in zip(base_com_primeiro, range(11, 1, -1)))
        digito_2 = (soma_2 * 10) % 11
        if digito_2 == 10:
            digito_2 = 0

        cpf = "".join(str(d) for d in (base + [digito_1, digito_2]))
        if cpf not in usados:
            usados.add(cpf)
            return cpf


def _gerar_telefone_valido(rng):
    ddd = rng.randint(11, 99)
    prefixo = rng.randint(90000, 99999)
    sufixo = rng.randint(0, 9999)
    return f"({ddd:02d}) {prefixo:05d}-{sufixo:04d}"


def randomiza_cpf_telefone_usuarios(apps, schema_editor):
    Usuario = apps.get_model("usuarios", "Usuario")
    rng = random.SystemRandom()
    _log(schema_editor, "iniciando randomizacao de CPF e telefone")

    usuarios = list(Usuario.objects.all().order_by("id"))
    cpfs_usados = set()

    for usuario in usuarios:
        usuario.identificacao = _gerar_cpf_valido(rng, cpfs_usados)
        usuario.contato = _gerar_telefone_valido(rng)

    if usuarios:
        Usuario.objects.bulk_update(usuarios, ["identificacao", "contato"])
    _log(schema_editor, f"usuarios processados: {len(usuarios)}")


class Migration(migrations.Migration):

    dependencies = [
        ("usuarios", "0004_randomiza_copias_disponiveis"),
    ]

    operations = [
        migrations.RunPython(randomiza_cpf_telefone_usuarios, migrations.RunPython.noop),
    ]
