from django.db import migrations


def _log(schema_editor, mensagem):
    print(f"[migrate][usuarios.0003] ({schema_editor.connection.alias}) {mensagem}")


USUARIOS_FANTASIA = [
    ("Anitta", "(11) 99111-1101"),
    ("Caetano Veloso", "(11) 99111-1102"),
    ("Gilberto Gil", "(11) 99111-1103"),
    ("Marisa Monte", "(11) 99111-1104"),
    ("Ivete Sangalo", "(11) 99111-1105"),
    ("Seu Jorge", "(11) 99111-1106"),
    ("Chico Buarque", "(11) 99111-1107"),
    ("Elis Regina", "(11) 99111-1108"),
    ("Milton Nascimento", "(11) 99111-1109"),
    ("Djavan", "(11) 99111-1110"),
    ("Michael Jackson", "(11) 99111-1111"),
    ("Madonna", "(11) 99111-1112"),
    ("Beyonce", "(11) 99111-1113"),
    ("Taylor Swift", "(11) 99111-1114"),
    ("Ed Sheeran", "(11) 99111-1115"),
    ("Adele", "(11) 99111-1116"),
    ("Elton John", "(11) 99111-1117"),
    ("Freddie Mercury", "(11) 99111-1118"),
    ("Shakira", "(11) 99111-1119"),
    ("Bruno Mars", "(11) 99111-1120"),
]

LIVROS_REAIS = [
    ("Dom Casmurro", "Machado de Assis", 1899),
    ("Memorias Postumas de Bras Cubas", "Machado de Assis", 1881),
    ("Quincas Borba", "Machado de Assis", 1891),
    ("O Alienista", "Machado de Assis", 1882),
    ("Grande Sertao: Veredas", "Joao Guimaraes Rosa", 1956),
    ("Sagarana", "Joao Guimaraes Rosa", 1946),
    ("Vidas Secas", "Graciliano Ramos", 1938),
    ("Sao Bernardo", "Graciliano Ramos", 1934),
    ("Capitaes da Areia", "Jorge Amado", 1937),
    ("Gabriela, Cravo e Canela", "Jorge Amado", 1958),
    ("Dona Flor e Seus Dois Maridos", "Jorge Amado", 1966),
    ("A Hora da Estrela", "Clarice Lispector", 1977),
    ("Perto do Coracao Selvagem", "Clarice Lispector", 1943),
    ("A Paixao Segundo G.H.", "Clarice Lispector", 1964),
    ("Laco de Familia", "Clarice Lispector", 1960),
    ("O Cortico", "Aluisio Azevedo", 1890),
    ("Iracema", "Jose de Alencar", 1865),
    ("Senhora", "Jose de Alencar", 1875),
    ("Luciola", "Jose de Alencar", 1862),
    ("O Guarani", "Jose de Alencar", 1857),
    ("Triste Fim de Policarpo Quaresma", "Lima Barreto", 1915),
    ("Os Sertoes", "Euclides da Cunha", 1902),
    ("Auto da Compadecida", "Ariano Suassuna", 1955),
    ("Romance d'A Pedra do Reino", "Ariano Suassuna", 1971),
    ("Macunaima", "Mario de Andrade", 1928),
    ("Pauliceia Desvairada", "Mario de Andrade", 1922),
    ("Libertinagem", "Manuel Bandeira", 1930),
    ("Claro Enigma", "Carlos Drummond de Andrade", 1951),
    ("A Moreninha", "Joaquim Manuel de Macedo", 1844),
    ("A Escrava Isaura", "Bernardo Guimaraes", 1875),
    ("1984", "George Orwell", 1949),
    ("A Revolucao dos Bichos", "George Orwell", 1945),
    ("Admiravel Mundo Novo", "Aldous Huxley", 1932),
    ("Fahrenheit 451", "Ray Bradbury", 1953),
    ("Duna", "Frank Herbert", 1965),
    ("Neuromancer", "William Gibson", 1984),
    ("Fundacao", "Isaac Asimov", 1951),
    ("Eu, Robo", "Isaac Asimov", 1950),
    ("Solaris", "Stanislaw Lem", 1961),
    ("Frankenstein", "Mary Shelley", 1818),
    ("Dracula", "Bram Stoker", 1897),
    ("O Medico e o Monstro", "Robert Louis Stevenson", 1886),
    ("O Retrato de Dorian Gray", "Oscar Wilde", 1890),
    ("Moby Dick", "Herman Melville", 1851),
    ("A Ilha do Tesouro", "Robert Louis Stevenson", 1883),
    ("As Aventuras de Tom Sawyer", "Mark Twain", 1876),
    ("As Aventuras de Huckleberry Finn", "Mark Twain", 1884),
    ("Orgulho e Preconceito", "Jane Austen", 1813),
    ("Razao e Sensibilidade", "Jane Austen", 1811),
    ("Emma", "Jane Austen", 1815),
    ("Jane Eyre", "Charlotte Bronte", 1847),
    ("O Morro dos Ventos Uivantes", "Emily Bronte", 1847),
    ("Grandes Esperancas", "Charles Dickens", 1861),
    ("Oliver Twist", "Charles Dickens", 1838),
    ("Um Conto de Duas Cidades", "Charles Dickens", 1859),
    ("David Copperfield", "Charles Dickens", 1850),
    ("Crime e Castigo", "Fiodor Dostoievski", 1866),
    ("Os Irmaos Karamazov", "Fiodor Dostoievski", 1880),
    ("O Idiota", "Fiodor Dostoievski", 1869),
    ("Memorias do Subsolo", "Fiodor Dostoievski", 1864),
    ("Guerra e Paz", "Leon Tolstoi", 1869),
    ("Anna Karenina", "Leon Tolstoi", 1878),
    ("A Morte de Ivan Ilitch", "Leon Tolstoi", 1886),
    ("O Mestre e Margarida", "Mikhail Bulgakov", 1967),
    ("A Metamorfose", "Franz Kafka", 1915),
    ("O Processo", "Franz Kafka", 1925),
    ("O Castelo", "Franz Kafka", 1926),
    ("O Estrangeiro", "Albert Camus", 1942),
    ("A Peste", "Albert Camus", 1947),
    ("O Mito de Sisifo", "Albert Camus", 1942),
    ("A Nausea", "Jean-Paul Sartre", 1938),
    ("O Senhor dos Aneis", "J.R.R. Tolkien", 1954),
    ("O Hobbit", "J.R.R. Tolkien", 1937),
    ("Silmarillion", "J.R.R. Tolkien", 1977),
    ("As Cronicas de Narnia", "C.S. Lewis", 1950),
    ("Harry Potter e a Pedra Filosofal", "J.K. Rowling", 1997),
    ("Harry Potter e a Camara Secreta", "J.K. Rowling", 1998),
    ("Harry Potter e o Prisioneiro de Azkaban", "J.K. Rowling", 1999),
    ("O Nome da Rosa", "Umberto Eco", 1980),
    ("Cem Anos de Solidao", "Gabriel Garcia Marquez", 1967),
    ("O Amor nos Tempos do Colera", "Gabriel Garcia Marquez", 1985),
    ("Cronica de uma Morte Anunciada", "Gabriel Garcia Marquez", 1981),
    ("Pedro Paramo", "Juan Rulfo", 1955),
    ("A Casa dos Espiritos", "Isabel Allende", 1982),
    ("Ficciones", "Jorge Luis Borges", 1944),
    ("O Aleph", "Jorge Luis Borges", 1949),
    ("Rayuela", "Julio Cortazar", 1963),
    ("A Cidade e os Cachorros", "Mario Vargas Llosa", 1963),
    ("A Guerra do Fim do Mundo", "Mario Vargas Llosa", 1981),
    ("Ensayo sobre la ceguera", "Jose Saramago", 1995),
    ("O Evangelho Segundo Jesus Cristo", "Jose Saramago", 1991),
    ("Memorial do Convento", "Jose Saramago", 1982),
    ("Ensaio sobre a Lucidez", "Jose Saramago", 2004),
    ("O Pequeno Principe", "Antoine de Saint-Exupery", 1943),
    ("O Conde de Monte Cristo", "Alexandre Dumas", 1844),
    ("Os Tres Mosqueteiros", "Alexandre Dumas", 1844),
    ("A Divina Comedia", "Dante Alighieri", 1320),
    ("Dom Quixote", "Miguel de Cervantes", 1605),
]


def atualizar_seed_usuarios_livros(apps, schema_editor):
    Usuario = apps.get_model("usuarios", "Usuario")
    Livro = apps.get_model("livros", "Livro")
    _log(schema_editor, "iniciando atualizacao de usuarios e livros")

    usuarios_seed = list(
        Usuario.objects.filter(identificacao__startswith="990000000").order_by("id")
    )
    for i, usuario in enumerate(usuarios_seed):
        if i >= len(USUARIOS_FANTASIA):
            break
        usuario.nome = USUARIOS_FANTASIA[i][0]
        usuario.contato = USUARIOS_FANTASIA[i][1]
    if usuarios_seed:
        Usuario.objects.bulk_update(usuarios_seed, ["nome", "contato"])
    _log(schema_editor, f"usuarios atualizados: {len(usuarios_seed)}")

    livros_seed = list(Livro.objects.filter(titulo__startswith="Livro Seed ").order_by("id"))
    total_base = len(LIVROS_REAIS)
    for i, livro in enumerate(livros_seed):
        base_titulo, base_autor, base_ano = LIVROS_REAIS[i % total_base]
        repeticao = i // total_base
        livro.titulo = base_titulo if repeticao == 0 else f"{base_titulo} (Edicao {repeticao + 1})"
        livro.autor = base_autor
        livro.ano_publicacao = base_ano
    if livros_seed:
        Livro.objects.bulk_update(livros_seed, ["titulo", "autor", "ano_publicacao"])
    _log(schema_editor, f"livros atualizados: {len(livros_seed)}")


def rollback_atualizar_seed_usuarios_livros(apps, schema_editor):
    Usuario = apps.get_model("usuarios", "Usuario")
    Livro = apps.get_model("livros", "Livro")
    _log(schema_editor, "iniciando rollback")

    usuarios_seed = list(
        Usuario.objects.filter(identificacao__startswith="990000000").order_by("id")
    )
    for i, usuario in enumerate(usuarios_seed, start=1):
        usuario.nome = f"Usuario Seed {i:02d}"
        usuario.contato = f"(11) 9{1000 + i:04d}-{2000 + i:04d}"
    if usuarios_seed:
        Usuario.objects.bulk_update(usuarios_seed, ["nome", "contato"])
    _log(schema_editor, f"usuarios revertidos: {len(usuarios_seed)}")

    livros_seed = list(Livro.objects.filter(titulo__contains="Livro Seed ").order_by("id"))
    if not livros_seed:
        livros_seed = list(
            Livro.objects.filter(autor__in=[autor for _, autor, _ in LIVROS_REAIS]).order_by("id")
        )
    for i, livro in enumerate(livros_seed, start=1):
        livro.titulo = f"Livro Seed {i:03d}"
        livro.autor = f"Autor Seed {(i % 20) + 1:02d}"
        livro.ano_publicacao = 2000 + (i % 24)
    if livros_seed:
        Livro.objects.bulk_update(livros_seed, ["titulo", "autor", "ano_publicacao"])
    _log(schema_editor, f"livros revertidos: {len(livros_seed)}")


class Migration(migrations.Migration):

    dependencies = [
        ("usuarios", "0002_seed_usuarios_livros"),
    ]

    operations = [
        migrations.RunPython(
            atualizar_seed_usuarios_livros,
            rollback_atualizar_seed_usuarios_livros,
        ),
    ]
