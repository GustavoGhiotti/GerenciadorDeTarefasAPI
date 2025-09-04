import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.base import Base
from app.db.session import SessaoLocal  # Importe a SessaoLocal
from app.servicos import servico_autenticacao

# Configuração do banco de dados de teste (SQLite em memória)
URL_BANCO_DE_DADOS_TESTE = "sqlite:///:memory:"
engine = create_engine(URL_BANCO_DE_DADOS_TESTE, connect_args={"check_same_thread": False})
SessaoTeste = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="session", autouse=True)
def criar_banco_de_dados():
    """Cria o banco de dados de teste e remove ao final da sessão."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def obter_sessao_teste():
    """Retorna uma sessão de banco de dados para testes."""
    db = SessaoTeste()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def cliente_teste(obter_sessao_teste):
    """Retorna um cliente de teste configurado para usar o banco de dados de teste."""
    def obter_sessao_override():
        try:
            yield obter_sessao_teste
        finally:
            obter_sessao_teste.close()

    app.dependency_overrides[servico_autenticacao.obter_sessao_db] = obter_sessao_override
    with TestClient(app) as cliente:
        yield cliente
    del app.dependency_overrides[servico_autenticacao.obter_sessao_db]
