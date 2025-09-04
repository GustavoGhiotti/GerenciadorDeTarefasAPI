from fastapi import status

def test_registrar_usuario(cliente_teste):
    """Testa o registro de um novo usuário."""
    resposta = cliente_teste.post(
        "/autenticacao/registro",
        json={"nome_usuario": "testeusuario", "senha": "testesenha"}
    )
    assert resposta.status_code == status.HTTP_200_OK
    dados = resposta.json()
    assert "id" in dados
    assert dados["nome_usuario"] == "testeusuario"

def test_login_usuario(cliente_teste):
    """Testa o login de um usuário existente."""
    # Primeiro, registra o usuário
    resposta_registro = cliente_teste.post(
        "/autenticacao/registro",
        json={"nome_usuario": "testelogin", "senha": "testesenha"}
    )
    assert resposta_registro.status_code == status.HTTP_200_OK

    # Agora, tenta fazer o login
    resposta_login = cliente_teste.post(
        "/autenticacao/login",
        json={"nome_usuario": "testelogin", "senha": "testesenha"}
    )
    assert resposta_login.status_code == status.HTTP_200_OK
    dados = resposta_login.json()
    assert "access_token" in dados
