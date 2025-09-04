# GerenciadorDeTarefasAPI

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)]()

## Visão Geral

GerenciadorDeTarefasAPI é uma API RESTful construída com FastAPI para gerenciar tarefas de forma eficiente. Ele permite o registro, login e gerenciamento de tarefas com segurança via JWT.

## Características

*   Autenticação com JWT
*   CRUD de tarefas
*   Validação com Pydantic
*   Banco de dados PostgreSQL (ou SQLite para desenvolvimento)
*   Documentação interativa com Swagger UI e ReDoc
*   Testes automatizados com pytest

## Tecnologias

*   FastAPI
*   SQLAlchemy
*   Pydantic
*   Passlib
*   python-jose
*   PostgreSQL
*   pytest
*   Docker / Docker Compose

## Pré-requisitos

*   Python 3.10+
*   Docker e Docker Compose (opcional)
*   pip

## Instalação

1.  Clone o repositório:

    ```bash
    git clone <URL do repositório>
    cd GerenciadorDeTarefasAPI
    ```

2.  Crie e ative o ambiente virtual:

    ```bash
    python -m venv venv
    # Linux/macOS:
    source venv/bin/activate
    # Windows:
    venv\Scripts\activate
    ```

3.  Instale as dependências:

    ```bash
    pip install -r requirements.txt
    ```

## Configuração

Crie um arquivo `.env` na raiz com o conteúdo:


## Execução

*   **Localmente:**

    ```bash
    uvicorn app.main:app --reload
    ```

*   **Com Docker Compose:**

    ```bash
    docker-compose up --build
    ```

Acesse:

*   API: [http://127.0.0.1:8000](http://127.0.0.1:8000)
*   Documentação: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Testes

Execute os testes com:

```bash
pytest


