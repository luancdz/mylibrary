# Biblioteca Django

Sistema de gerenciamento de biblioteca desenvolvido em Django.

## Padrão de projeto adotado

O projeto segue o **MTV (Model-Template-View)** do Django com **Service Layer** para regras de negócio:

- **Model** (`models.py`): entidades e regras de domínio/persistência.
- **Template** (`app\templates`): interface HTML.
- **View** (`views.py`): recebe request, chama services/forms e retorna resposta.
- **Service Layer** (`services.py`): casos de uso da aplicação (ex.: registrar empréstimo e devolução), evitando regra de negócio espalhada nas views.
- **Forms/Validators** (`forms.py`): validação de entrada e regras de formulário.

### Modelo com entidades (dominio)

As regras de negócio são centradas em entidades do domínio:

- **Usuario**: representa a pessoa que pode realizar empréstimos.
- **Livro**: representa o acervo e controle de cópias disponíveis.
- **Emprestimo**: entidade de processo que relaciona Usuario + Livro, com status e datas.

Relacoes principais:

- `Emprestimo.usuario -> Usuario` (N:1)
- `Emprestimo.livro -> Livro` (N:1)

## Estrutura do codigo

```text
BibliotecaDjango/
├── app/
│   ├── manage.py
│   ├── config/                  # settings, urls, wsgi, asgi
│   ├── templates/               # base.html e telas por modulo
│   ├── core/
│   │   └── migrations/          # migrations de dados centralizadas (seed/ajustes)
│   ├── livros/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── services.py
│   │   ├── forms.py
│   │   └── urls.py
│   ├── usuarios/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── services.py
│   │   ├── forms.py
│   │   └── urls.py
│   ├── emprestimos/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── services.py
│   │   ├── forms.py
│   │   ├── tests.py
│   │   └── urls.py
│   └── relatorios/
│       ├── views.py
│       ├── services.py
│       ├── tests.py
│       └── urls.py
├── pyproject.toml
└── poetry.lock
```

## Requisitos

- Python `>=3.14,<4.0`
- [Poetry](https://python-poetry.org/) `>=2.5`

Dependências principais do projeto:

- Django `6.1.4`
- asgiref `3.13.0`
- sqlparse `0.6.1`
- tzdata `2026.6` (Windows)

## Como rodar localmente

No diretório raiz do projeto:

1. Instale as dependências:

```bash
poetry install
```

2. Aplique as migrations:

```bash
poetry run python app\manage.py migrate
```

3. Inicie o servidor local:

```bash
poetry run python app\manage.py runserver
```

4. Acesse no navegador:

```text
http://127.0.0.1:8000/
```

## Comandos úteis

Rodar os testes:

```bash
poetry run python app\manage.py test
```
