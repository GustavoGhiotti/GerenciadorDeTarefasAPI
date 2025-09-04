import pytest
from fastapi import status

def test_criar_tarefa(cliente_teste):
    """Testa a criação de uma nova tarefa."""
    # Registra e faz login para obter o token
    resposta_registro = cliente_teste.post(
        "/autenticacao/registro",
        json={"nome_usuario": "testetarefa", "senha": "testesenha"}
    )
    assert resposta_registro.status_code == status.HTTP_200_OK
    resposta_login = cliente_teste.post(
        "/autenticacao/login",
        json={"nome_usuario": "testetarefa", "senha": "testesenha"}
    )
    assert resposta_login.status_code == status.HTTP_200_OK
    token = resposta_login.json()["access_token"]

    # Cria a tarefa
    resposta_criar = cliente_teste.post(
        "/tarefas/",
        json={"titulo": "Tarefa de Teste", "descricao": "Descrição da tarefa de teste"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resposta_criar.status_code == status.HTTP_200_OK
    dados = resposta_criar.json()
    assert dados["titulo"] == "Tarefa de Teste"
    assert dados["descricao"] == "Descrição da tarefa de teste"

def test_listar_tarefas(cliente_teste):
    """Testa a listagem de tarefas."""
    # Registra e faz login para obter o token
    resposta_registro = cliente_teste.post(
        "/autenticacao/registro",
        json={"nome_usuario": "testelistar", "senha": "testesenha"}
    )
    assert resposta_registro.status_code == status.HTTP_200_OK
    resposta_login = cliente_teste.post(
        "/autenticacao/login",
        json={"nome_usuario": "testelistar", "senha": "testesenha"}
    )
    assert resposta_login.status_code == status.HTTP_200_OK
    token = resposta_login.json()["access_token"]

    # Lista as tarefas (deve estar vazia inicialmente)
    resposta_listar = cliente_teste.get(
        "/tarefas/",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert resposta_listar.status_code == status.HTTP_200_OK
    tarefas = resposta_listar.json()
    assert isinstance(tarefas, list)
